#!/usr/bin/env python3
"""Buy-check: turn eBay sold data into BUY / OFFER / SKIP with a top price.

The numbers come from the person's own eBay screenshots (eBay refuses
automated requests, so nothing here fetches anything). This file only
does the arithmetic, so the same inputs always give the same verdict,
and keeps the ledger that shows whether the rules are any good.

  verdict.py check  --item "Makita DHP481 drill, skin only" \
                    --sold 95,110,89,120,105 --sold-count 41 \
                    --active-count 30 --ask 25
  verdict.py bought 12 20        # paid $20 for check 12
  verdict.py sold   12 105       # it sold for $105
  verdict.py review              # how the rules are doing
  verdict.py bolo                # buy list: cleared items and top prices
  verdict.py week                # last 7 days against the targets
  verdict.py stock               # batch sheet: list price and hold per item
  verdict.py listed 12 13        # mark items as listed
"""
import argparse
import csv
import datetime as dt
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RULES_PATH = os.environ.get("BUYCHECK_RULES") or os.path.join(
    HERE, "rules.json")
LEDGER_PATH = os.path.join(HERE, "ledger.csv")

FIELDS = [
    "id", "date", "item", "query", "sold_count", "active_count", "days",
    "sell_through", "price_used", "median", "ask", "max_buy", "verdict",
    "reason", "bought_price", "bought_date", "sold_price", "sold_date",
    "listed_date",
]

DEFAULT_RULES = {
    "min_sold": 5,
    "strong_sell_through": 50,
    "min_sell_through": 20,
    "min_profit": 60,
    "max_cost_share": 0.34,
    "strong_cost_share": 0.5,
    "fee_rate": 0.134,
    "guess_low_share": 0.8,
    "bulky_needs_strong": True,
    "target_weekly_profit": 1000,
    "target_weekly_buys": 14,
    "target_weekly_spend": 1500,
    "float_cap": 10000,
    "overhead_per_sale": 13.5,
    "hold_days": 10,
    "markdown_days": [21, 42, 60],
    "bolo_days": 45,
}


def load_rules(path=None):
    path = path or RULES_PATH
    rules = dict(DEFAULT_RULES)
    try:
        with open(path) as f:
            loaded = json.load(f)
        for key in DEFAULT_RULES:
            if key in loaded:
                rules[key] = loaded[key]
    except (OSError, ValueError):
        pass  # a missing or broken rules file falls back to the defaults
    return rules


def money(x):
    return "$%d" % int(x)  # round down: a top price should never round up


def low_quartile(prices):
    s = sorted(prices)
    if len(s) < 4:
        return s[0]
    return statistics.quantiles(s, n=4, method="inclusive")[0]


def decide(rules, prices=None, sold_count=None, active_count=None,
           sell_through=None, typical=None, ask=None, premium=0.0,
           bulky=False, post_cost=0.0, ship_in=0.0):
    """Return a dict: verdict, max_buy, line, reason and the working."""
    prices = [p for p in (prices or []) if p > 0]
    if sold_count is None:
        sold_count = len(prices)
    sold_count = max(sold_count, len(prices))

    out = {"verdict": "SKIP", "max_buy": 0, "sell_through": None,
           "median": None, "price_used": None, "sold_count": sold_count}

    def done(verdict, line, reason):
        out.update(verdict=verdict, line=line, reason=reason)
        return out

    if not prices and typical is None:
        return done("SKIP", "SKIP. No sold prices to go on.", "no prices")
    if sold_count < rules["min_sold"]:
        return done(
            "SKIP",
            "SKIP. Only %d sold; need %d before the price means anything."
            % (sold_count, rules["min_sold"]), "too few sold")

    # Demand: sold divided by still for sale, as a percentage.
    if sell_through is None:
        if active_count is None:
            return done("SKIP", "SKIP. Need the number still for sale.",
                        "no active count")
        sell_through = 999.0 if active_count <= 0 else (
            100.0 * sold_count / active_count)
    out["sell_through"] = round(min(sell_through, 999.0))

    if prices:
        median = statistics.median(prices)
        low = low_quartile(prices)
    else:
        median = typical
        low = typical * rules["guess_low_share"]
    out["median"] = round(median, 2)

    demand = "%d sold, %d%% sell-through, median %s" % (
        sold_count, out["sell_through"], money(median))

    if sell_through < rules["min_sell_through"]:
        return done("SKIP", "SKIP. Too many sitting unsold. " + demand + ".",
                    "low sell-through")
    strong = sell_through >= rules["strong_sell_through"]
    if bulky and rules["bulky_needs_strong"] and not strong:
        return done("SKIP", "SKIP. Bulky and only moderate demand. "
                    + demand + ".", "bulky, moderate demand")

    # Strong demand: price off the median. Moderate: off the cheap end,
    # because it may have to be priced to move.
    price = median if strong else low
    out["price_used"] = round(price, 2)
    net = price * (1 - rules["fee_rate"]) - post_cost
    # Proven fast sellers can carry a thinner margin than slow ones.
    share = rules["strong_cost_share"] if strong else rules["max_cost_share"]
    top = min(net - rules["min_profit"], net * share)
    top = top - ship_in        # postage to get it here is part of the cost
    top = top / (1 + premium)  # an auction premium comes off the bid
    if top < 1:
        return done("SKIP", "SKIP. Sells, but not for enough to clear %s "
                    "profit. %s." % (money(rules["min_profit"]), demand),
                    "no margin")
    out["max_buy"] = int(top)
    what = "bid" if premium else "pay"
    tail = " " + demand + "."
    if not strong:
        tail += " Moderate demand, so priced off the cheap end (%s)." % (
            money(price))
    if bulky:
        tail += " Bulky: pickup buyers only."
    if ship_in:
        tail += " Allows %s postage to you." % money(ship_in)
    if ask is None:
        return done("BUY", "BUY under %s.%s" % (money(top), tail), "ok")
    if ask <= top:
        return done("BUY", "BUY at %s (top price to %s: %s).%s" % (
            money(ask), what, money(top), tail), "ok")
    return done("OFFER", "OFFER %s, walk away above it. Asking %s is too "
                "much.%s" % (money(top), money(ask), tail), "ask too high")


# ---- ledger -------------------------------------------------------------

def read_ledger(path=LEDGER_PATH):
    try:
        with open(path, newline="") as f:
            return [r for r in csv.DictReader(f) if r.get("id")]
    except OSError:
        return []


def write_ledger(rows, path=LEDGER_PATH):
    tmp = path + ".tmp"
    with open(tmp, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDS})
    os.replace(tmp, path)  # never leave a half-written ledger


def next_id(rows):
    ids = [int(r["id"]) for r in rows if str(r.get("id", "")).isdigit()]
    return max(ids) + 1 if ids else 1


def num(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def parse_prices(text):
    out = []
    for part in (text or "").replace("$", "").split(","):
        v = num(part.strip())
        if v is not None:
            out.append(v)
    return out


def cmd_check(a):
    rules = load_rules()
    r = decide(rules, prices=parse_prices(a.sold), sold_count=a.sold_count,
               active_count=a.active_count, sell_through=a.sell_through,
               typical=a.typical, ask=a.ask, premium=a.premium / 100.0,
               bulky=a.bulky, post_cost=a.post_cost, ship_in=a.ship_in)
    rows = read_ledger(a.ledger)
    rid = next_id(rows)
    rows.append({
        "id": rid, "date": a.date or dt.date.today().isoformat(),
        "item": a.item, "query": a.query or "",
        "sold_count": r["sold_count"],
        "active_count": "" if a.active_count is None else a.active_count,
        "days": a.days,
        "sell_through": "" if r["sell_through"] is None else r["sell_through"],
        "price_used": "" if r["price_used"] is None else r["price_used"],
        "median": "" if r["median"] is None else r["median"],
        "ask": "" if a.ask is None else a.ask,
        "max_buy": r["max_buy"], "verdict": r["verdict"],
        "reason": r["reason"],
    })
    write_ledger(rows, a.ledger)
    print(r["line"])
    print("Check #%d logged." % rid)


def find(rows, rid):
    for r in rows:
        if r["id"] == str(rid):
            return r
    sys.exit("No check #%s in the ledger." % rid)


def cmd_bought(a):
    rows = read_ledger(a.ledger)
    r = find(rows, a.id)
    r["bought_price"] = a.price
    r["bought_date"] = a.date or dt.date.today().isoformat()
    write_ledger(rows, a.ledger)
    over = num(r.get("max_buy")) is not None and a.price > num(r["max_buy"])
    print("Logged: paid %s for #%s (%s).%s" % (
        money(a.price), r["id"], r["item"],
        " That is over the top price of %s." % money(num(r["max_buy"]))
        if over else ""))


def cmd_sold(a):
    rows = read_ledger(a.ledger)
    r = find(rows, a.id)
    r["sold_price"] = a.price
    r["sold_date"] = a.date or dt.date.today().isoformat()
    write_ledger(rows, a.ledger)
    paid = num(r.get("bought_price"))
    msg = "Logged: #%s (%s) sold for %s." % (r["id"], r["item"],
                                              money(a.price))
    if paid is not None:
        msg += " Profit %s." % money(a.price - paid)
    print(msg)


def days_between(a, b):
    try:
        return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days
    except (TypeError, ValueError):
        return None


def cmd_review(a):
    rows = read_ledger(a.ledger)
    today = (a.date or dt.date.today().isoformat())
    bought = [r for r in rows if num(r.get("bought_price")) is not None]
    sold = [r for r in bought if num(r.get("sold_price")) is not None]
    unsold = [r for r in bought if num(r.get("sold_price")) is None]
    print("%d checks, %d bought, %d sold, %d still in stock." % (
        len(rows), len(bought), len(sold), len(unsold)))
    if sold:
        profit = sum(num(r["sold_price"]) - num(r["bought_price"])
                     for r in sold)
        waits = [d for d in (days_between(r["bought_date"], r["sold_date"])
                             for r in sold) if d is not None]
        print("Profit on sold items: %s, average %s each." % (
            money(profit), money(profit / len(sold))))
        if waits:
            print("Typical wait to sell: %d days." % statistics.median(waits))
        short = [r for r in sold if num(r.get("price_used"))
                 and num(r["sold_price"]) < 0.8 * num(r["price_used"])]
        if short:
            print("%d of %d sold for well under the predicted price:"
                  % (len(short), len(sold)))
            for r in short:
                print("  #%s %s: predicted %s, got %s" % (
                    r["id"], r["item"], money(num(r["price_used"])),
                    money(num(r["sold_price"]))))
    stuck = []
    for r in unsold:
        d = days_between(r.get("bought_date"), today)
        if d is not None and d > 60:
            stuck.append((d, r))
    if stuck:
        print("Sitting more than 60 days (the rules got these wrong):")
        for d, r in sorted(stuck, key=lambda x: -x[0]):
            print("  #%s %s: %d days, sell-through was %s%%" % (
                r["id"], r["item"], d, r.get("sell_through") or "?"))
    off_rule = [r for r in bought if r.get("verdict") == "SKIP"
                or (num(r.get("max_buy")) is not None
                    and num(r["bought_price"]) > num(r["max_buy"]))]
    if off_rule:
        print("%d bought against the verdict or over the top price." %
              len(off_rule))
    if len(sold) + len(stuck) < 10:
        print("Too few finished buys to change the rules yet (need 10).")

def cmd_listed(a):
    rows = read_ledger(a.ledger)
    today = a.date or dt.date.today().isoformat()
    for rid in a.ids:
        find(rows, rid)["listed_date"] = today
    write_ledger(rows, a.ledger)
    print("Marked %d listed." % len(a.ids))


def cmd_stock(a):
    """The weekly batch sheet: what is here, its price, what to do."""
    rules = load_rules()
    today = a.date or dt.date.today().isoformat()
    stock = [r for r in read_ledger(a.ledger)
             if num(r.get("bought_price")) is not None
             and num(r.get("sold_price")) is None]
    if not stock:
        print("No stock on hand.")
        return
    d1, d2, d3 = rules["markdown_days"]
    for r in stock:
        age = days_between(r.get("bought_date"), today) or 0
        price = num(r.get("price_used")) or num(r.get("median")) or 0
        if age >= d3:
            price, note = price * 0.5, "clear now"
        elif age >= d2:
            price, note = price * 0.7, "30% drop"
        elif age >= d1:
            price, note = price * 0.85, "15% drop"
        else:
            note = ""
        if r.get("listed_date"):
            state = "listed"
        elif age >= rules["hold_days"]:
            state = "LIST NOW"
        else:
            state = "hold %d more days" % (rules["hold_days"] - age)
        print("#%s  %s  paid %s  list at %s  %s%s" % (
            r["id"], r["item"], money(num(r["bought_price"])), money(price),
            state, ("  (" + note + ")") if note else ""))


def cmd_bolo(a):
    """The buy list: things already cleared, with the most to pay."""
    rules = load_rules()
    today = a.date or dt.date.today().isoformat()
    latest = {}
    for r in read_ledger(a.ledger):
        key = (r.get("query") or r.get("item") or "").strip().lower()
        if key:
            latest[key] = r  # later rows replace earlier ones
    keep = []
    for r in latest.values():
        age = days_between(r.get("date"), today)
        top = num(r.get("max_buy"))
        if (r.get("verdict") in ("BUY", "OFFER") and top and age is not None
                and 0 <= age <= rules["bolo_days"]):
            keep.append((top, r))
    if not keep:
        print("Buy list is empty. Every item that passes a check lands here "
              "for %d days." % rules["bolo_days"])
        return
    print("Buy on sight, up to the price shown (checked in the last %d "
          "days):" % rules["bolo_days"])
    for top, r in sorted(keep, key=lambda x: -x[0]):
        print("  %-6s %s  (sells about %s)" % (
            money(top), r["item"], money(num(r.get("price_used")) or 0)))


def cmd_week(a):
    """Scorecard: the last 7 days against the targets in rules.json."""
    rules = load_rules()
    today = a.date or dt.date.today().isoformat()
    rows = read_ledger(a.ledger)

    def this_week(date_text):
        d = days_between(date_text, today)
        return d is not None and 0 <= d < 7

    buys = [r for r in rows if num(r.get("bought_price")) is not None]
    wk_buys = [r for r in buys if this_week(r.get("bought_date"))]
    wk_sold = [r for r in buys if num(r.get("sold_price")) is not None
               and this_week(r.get("sold_date"))]
    stock = [r for r in buys if num(r.get("sold_price")) is None]
    spend = sum(num(r["bought_price"]) for r in wk_buys)
    takings = sum(num(r["sold_price"]) for r in wk_sold)
    gross = sum(num(r["sold_price"]) * (1 - rules["fee_rate"])
                - num(r["bought_price"]) for r in wk_sold)
    net = gross - rules["overhead_per_sale"] * len(wk_sold)
    tied_up = sum(num(r["bought_price"]) for r in stock)

    def mark(ok):
        return "ok " if ok else "LOW"

    print("Week to %s" % today)
    print("  %s Profit   %s of %s  (%d sold for %s, after eBay fees, GST "
          "and packing)" % (mark(net >= rules["target_weekly_profit"]),
                            money(net), money(rules["target_weekly_profit"]),
                            len(wk_sold), money(takings)))
    print("  %s Bought   %d of %d, spent %s of %s" % (
        mark(len(wk_buys) >= rules["target_weekly_buys"]), len(wk_buys),
        rules["target_weekly_buys"], money(spend),
        money(rules["target_weekly_spend"])))
    over = tied_up > rules["float_cap"]
    print("  %s Stock    %d items, %s tied up (cap %s)" % (
        "HIGH" if over else "ok ", len(stock), money(tied_up),
        money(rules["float_cap"])))
    if over:
        print("       Stop buying until stock is back under the cap.")

    d1, d2, d3 = rules["markdown_days"]
    due = []
    for r in stock:
        age = days_between(r.get("bought_date"), today)
        if age is None or age < d1:
            continue
        act = ("clear it this week at any price" if age >= d3 else
               "drop 30%" if age >= d2 else "drop 15%")
        due.append((age, r, act))
    if due:
        print("  Price drops due:")
        for age, r, act in sorted(due, key=lambda x: -x[0]):
            print("    #%s %s, %d days: %s" % (r["id"], r["item"], age, act))
    if len(wk_buys) < rules["target_weekly_buys"]:
        print("  Buying is the shortfall: next week's sales come from this "
              "week's buys.")


def main(argv=None):
    p = argparse.ArgumentParser(description="Buy-check verdict and ledger")
    p.add_argument("--ledger", default=LEDGER_PATH)
    p.add_argument("--date", help="override today's date (YYYY-MM-DD)")
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("check", help="verdict for one item")
    c.add_argument("--item", required=True)
    c.add_argument("--query", help="the eBay search used")
    c.add_argument("--sold", help="sold prices read off the screenshot, "
                   "comma separated, item price plus postage")
    c.add_argument("--sold-count", type=int,
                   help="total sold results eBay reports")
    c.add_argument("--active-count", type=int,
                   help="total results still for sale")
    c.add_argument("--sell-through", type=float,
                   help="percent, if read straight off Product Research")
    c.add_argument("--typical", type=float,
                   help="average sold price, when no price list is visible")
    c.add_argument("--days", type=int, default=90)
    c.add_argument("--ask", type=float, help="what the seller wants")
    c.add_argument("--premium", type=float, default=0.0,
                   help="auction buyer's premium, percent")
    c.add_argument("--post-cost", type=float, default=0.0,
                   help="postage you would pay out of the sale price")
    c.add_argument("--ship-in", type=float, default=0.0,
                   help="postage the seller charges to send it to you")
    c.add_argument("--bulky", action="store_true",
                   help="too big to post: pickup buyers only")
    c.set_defaults(fn=cmd_check)

    for name, fn in (("bought", cmd_bought), ("sold", cmd_sold)):
        s = sub.add_parser(name)
        s.add_argument("id", type=int)
        s.add_argument("price", type=float)
        s.set_defaults(fn=fn)

    sub.add_parser("review").set_defaults(fn=cmd_review)
    sub.add_parser("bolo", help="buy list").set_defaults(fn=cmd_bolo)
    sub.add_parser("stock", help="batch sheet").set_defaults(fn=cmd_stock)
    li = sub.add_parser("listed", help="mark checks as listed")
    li.add_argument("ids", type=int, nargs="+")
    li.set_defaults(fn=cmd_listed)
    sub.add_parser("week", help="weekly scorecard").set_defaults(fn=cmd_week)

    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
