#!/usr/bin/env python3
"""Automatic eBay sold and for-sale numbers, through eBay's official API.

eBay forbids robots on its website but gives every developer account the
Browse API. That API only shows live listings, so this builds sold data
by watching: an auction with bids is followed until its end time passes
and counted as a sale at the last price seen, and a fixed-price listing
that disappears overnight is counted as sold at its asking price. A
GitHub Action runs `collect` on an hourly schedule
(.github/workflows/market.yml), which GitHub in practice runs every few
hours, and commits what it saw.

Needs EBAY_CLIENT_ID and EBAY_CLIENT_SECRET (a free eBay developer
"production keyset"). In GitHub they are repository secrets.

  market.py selftest           # are the keys working? one token, two searches
  market.py collect            # hourly: record sales for every watched search
  market.py numbers "<query>"  # the --sold/--active-count args for verdict.py
  market.py buylist            # run every watched search through the rules
  market.py deals              # buy-now listings under top price, auctions to bid
  market.py supply             # how many buys a week the market really offers
  market.py backtest           # the same answer today, from eBay's sold history
"""
import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

import verdict

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "market")
WATCH = os.path.join(HERE, "watch.txt")
API = "https://api.ebay.com"
NEAR_MIN = 120           # last look this close to the end: price is near final
KEEP_DAYS = 90
MIN_DAYS = 14            # days of watching before the numbers are trusted
JUNK = re.compile(r"\b(parts|faulty|broken|spares|repair|not working|"
                  r"box only|manual only|case only|empty box)\b", re.I)


def now():
    return dt.datetime.now(dt.timezone.utc)


def slug(q):
    return re.sub(r"[^a-z0-9]+", "-", q.lower()).strip("-")


def watched(path=WATCH):
    out = []
    try:
        with open(path) as f:
            for line in f:
                line = line.split("#")[0].strip()
                if line and line.lower() not in (x.lower() for x in out):
                    out.append(line)
    except OSError:
        pass
    return out


def relevant(query, title):
    """Every word of the search is in the title, and it is not a wreck."""
    t = title.lower()
    return all(w in t for w in query.lower().split()) and not JUNK.search(t)


# ---- eBay API -----------------------------------------------------------

def http(method, url, headers, body=None):
    req = urllib.request.Request(url, data=body, headers=headers,
                                 method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        # eBay explains refusals in the body; keep it for the job log.
        detail = e.read().decode("utf-8", "replace")[:400]
        raise urllib.error.URLError("HTTP %s from eBay: %s" % (
            e.code, " ".join(detail.split())))


def get_token(fetch=http):
    cid = os.environ.get("EBAY_CLIENT_ID")
    secret = os.environ.get("EBAY_CLIENT_SECRET")
    if not cid or not secret:
        sys.exit("Set EBAY_CLIENT_ID and EBAY_CLIENT_SECRET (see "
                 "buy-check/AUTOMATION.md).")
    basic = base64.b64encode(("%s:%s" % (cid, secret)).encode()).decode()
    body = urllib.parse.urlencode({
        "grant_type": "client_credentials",
        "scope": "https://api.ebay.com/oauth/api_scope"}).encode()
    r = fetch("POST", API + "/identity/v1/oauth2/token", {
        "Authorization": "Basic " + basic,
        "Content-Type": "application/x-www-form-urlencoded"}, body)
    return r["access_token"]


def search(token, query, option, sort=None, limit=200, fetch=http):
    params = {
        "q": query, "limit": str(limit),
        "filter": "buyingOptions:{%s},itemLocationCountry:AU,"
                  "deliveryCountry:AU,conditions:{USED}" % option,
    }
    if sort:
        params["sort"] = sort
    url = API + "/buy/browse/v1/item_summary/search?" + \
        urllib.parse.urlencode(params)
    r = fetch("GET", url, {"Authorization": "Bearer " + token,
                           "X-EBAY-C-MARKETPLACE-ID": "EBAY_AU"})
    items = [i for i in r.get("itemSummaries", [])
             if relevant(query, i.get("title", ""))]
    return items, int(r.get("total", len(items)))


def postage_of(item):
    """Cheapest postage to the buyer, or None if it is pickup only."""
    costs = []
    for o in item.get("shippingOptions") or []:
        c = o.get("shippingCost") or {}
        try:
            costs.append(float(c.get("value")))
        except (TypeError, ValueError):
            pass
    return min(costs) if costs else None


def price_of(item):
    for key in ("currentBidPrice", "price"):
        p = item.get(key) or {}
        if p.get("currency", "AUD") == "AUD" and p.get("value"):
            try:
                return float(p["value"])
            except ValueError:
                pass
    return None


# ---- storage ------------------------------------------------------------

def load(name, default):
    try:
        with open(os.path.join(DATA, name)) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def save(name, obj):
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, name)
    with open(path + ".tmp", "w") as f:
        json.dump(obj, f, indent=0, sort_keys=True)
    os.replace(path + ".tmp", path)


def record_query(state, query, auctions, fixed, fixed_total, when):
    """Fold one look at eBay into the stored state for a search."""
    today = when.date().isoformat()
    state.setdefault("first_seen", today)
    sold = state.setdefault("sold", {})

    # GitHub runs the "hourly" job only every few hours, so an auction is
    # followed from look to look and settled once its end time has passed.
    # The price kept is the last one seen: a floor on the final price.
    pending = state.setdefault("pending", {})
    for it in auctions:
        end, price = it.get("itemEndDate"), price_of(it)
        if not end or price is None or int(it.get("bidCount") or 0) < 1:
            continue
        try:
            ends = dt.datetime.fromisoformat(end.replace("Z", "+00:00"))
        except ValueError:
            continue
        if ends >= when:
            pending[it["itemId"]] = {"p": price, "e": ends.isoformat(),
                                     "t": when.isoformat(),
                                     "s": postage_of(it)}
    for item_id, a in list(pending.items()):
        ends = dt.datetime.fromisoformat(a["e"])
        if ends < when:
            seen = dt.datetime.fromisoformat(a["t"])
            sold[item_id] = {"p": a["p"], "d": ends.date().isoformat(),
                             "k": "auction", "s": a.get("s"),
                             "g": int((ends - seen).total_seconds() / 60)}
            del pending[item_id]

    if fixed is not None:
        seen = {i["itemId"]: price_of(i) for i in fixed
                if price_of(i) is not None}
        snap = state.get("fixed") or {}
        # Only trust "it vanished" when every listing fitted on one page
        # both days; otherwise a listing can drop off by ranking alone.
        if (snap.get("date") and snap["date"] != today
                and snap.get("complete") and fixed_total <= len(fixed) + 5):
            for item_id, p in snap.get("items", {}).items():
                if item_id not in seen and item_id not in sold:
                    sold[item_id] = {"p": p, "d": today, "k": "gone"}
        # Remember every buy-now listing and its delivered price the first
        # day it is seen, so `supply` can count bargains looking back.
        offers = state.setdefault("offers", {})
        for i in fixed:
            p, post = price_of(i), postage_of(i)
            if p is not None and post is not None:
                o = offers.setdefault(i["itemId"], {"d": today, "c": p + post})
                o["c"] = min(o["c"], p + post)  # a later price cut counts
        if snap.get("date") != today:
            state["fixed"] = {"date": today, "items": seen,
                              "complete": fixed_total <= len(fixed) + 5}
        state["active"] = fixed_total + len(auctions)

    cutoff = (when.date() - dt.timedelta(days=KEEP_DAYS)).isoformat()
    for book in (sold, state.get("offers", {})):
        for item_id in [k for k, v in book.items() if v["d"] < cutoff]:
            del book[item_id]
    return state


def numbers(state, today):
    """What verdict.decide needs, scaled to a 90-day window."""
    sold = list((state or {}).get("sold", {}).values())
    first = (state or {}).get("first_seen")
    days = verdict.days_between(first, today) if first else None
    if days is None or days < MIN_DAYS:
        return None, days or 0
    span = min(days, KEEP_DAYS)
    return {
        "prices": [s["p"] for s in sold],
        "sold_count": int(round(len(sold) * KEEP_DAYS / float(span))),
        "active_count": int(state.get("active", 0)),
    }, days


# ---- commands -----------------------------------------------------------

def cmd_selftest(a, fetch=http):
    """First thing to run with new keys: one token, two searches, and a
    plain statement of what came back."""
    queries = watched(a.watch)
    q = queries[0] if queries else "makita dhp481"
    try:
        token = get_token(fetch)
    except (urllib.error.URLError, KeyError, ValueError) as e:
        sys.exit("Keys refused. %s\nCheck the keyset is Production and its "
                 "account-deletion exemption is active." % e)
    print("Keys accepted.")
    ok = True
    for option, sort in (("FIXED_PRICE", None), ("AUCTION", "endingSoonest")):
        try:
            items, total = search(token, q, option, sort, 50, fetch)
        except (urllib.error.URLError, KeyError, ValueError) as e:
            print("%s search failed: %s" % (option, e))
            ok = False
            continue
        priced = [i for i in items if price_of(i) is not None]
        posted = [i for i in items if postage_of(i) is not None]
        dated = [i for i in items if i.get("itemEndDate")]
        print("%s '%s': %d results, %d relevant, %d with a price, %d with "
              "postage, %d with an end date." % (
                  option, q, total, len(items), len(priced), len(posted),
                  len(dated)))
        if items:
            print("  e.g. %s" % items[0].get("title"))
        if items and not priced:
            ok = False
            print("  Prices are missing: the response shape is not what "
                  "market.py expects. Keys seen: %s" % sorted(items[0])[:20])
    if not ok:
        sys.exit(1)
    print("Self-test passed.")


def cmd_collect(a, fetch=http, when=None):
    when = when or now()
    queries = watched(a.watch)
    if not queries:
        sys.exit("Nothing in watch.txt to collect.")
    token = get_token(fetch)
    failed = 0
    for q in queries:
        name = slug(q) + ".json"
        state = load(name, {})
        try:
            auctions, _ = search(token, q, "AUCTION", "endingSoonest", 50,
                                 fetch)
            fixed = total = None
            if (state.get("fixed") or {}).get("date") != \
                    when.date().isoformat():
                fixed, total = search(token, q, "FIXED_PRICE", None, 200,
                                      fetch)
        except (urllib.error.URLError, KeyError, ValueError) as e:
            failed += 1  # one bad search must not lose the rest of the run
            print("skipped %s: %s" % (q, e), file=sys.stderr)
            continue
        state["query"] = q
        save(name, record_query(state, q, auctions, fixed, total or 0, when))
    print("Collected %d searches, %d failed." % (len(queries) - failed,
                                                 failed))
    if failed == len(queries):
        sys.exit(1)


def cmd_numbers(a):
    today = a.date or dt.date.today().isoformat()
    state = load(slug(a.query) + ".json", None)
    if state is None:
        print("NOT WATCHED. Add this line to buy-check/watch.txt: %s"
              % a.query)
        return
    n, days = numbers(state, today)
    if n is None:
        print("LEARNING. %d of %d days watched; use screenshots until then."
              % (days, MIN_DAYS))
        return
    print("--sold %s --sold-count %d --active-count %d" % (
        ",".join("%g" % p for p in n["prices"]) or "0", n["sold_count"],
        n["active_count"]))


def cmd_buylist(a):
    """Log a check for every watched search that has enough history."""
    today = a.date or dt.date.today().isoformat()
    rules = verdict.load_rules()
    rows = verdict.read_ledger(a.ledger)
    done = waiting = 0
    for q in watched(a.watch):
        n, _ = numbers(load(slug(q) + ".json", None), today)
        if n is None:
            waiting += 1
            continue
        r = verdict.decide(rules, prices=n["prices"],
                           sold_count=n["sold_count"],
                           active_count=n["active_count"])
        rows.append({
            "id": verdict.next_id(rows), "date": today, "item": q,
            "query": q, "sold_count": r["sold_count"],
            "active_count": n["active_count"], "days": KEEP_DAYS,
            "sell_through": "" if r["sell_through"] is None
            else r["sell_through"],
            "price_used": r["price_used"] or "", "median": r["median"] or "",
            "ask": "", "max_buy": r["max_buy"], "verdict": r["verdict"],
            "reason": "auto: " + r["reason"]})
        done += 1
    verdict.write_ledger(rows, a.ledger)
    print("Re-scored %d searches; %d still learning." % (done, waiting))


def tops_by_query(ledger, today):
    """Current top price for each search that is a live BUY."""
    out = {}
    for r in verdict.read_ledger(ledger):
        if r.get("query"):
            out[r["query"].lower()] = r
    live = {}
    for q, r in out.items():
        top = verdict.num(r.get("max_buy"))
        age = verdict.days_between(r.get("date"), today)
        if top and r.get("verdict") in ("BUY", "OFFER") \
                and age is not None and age <= 45:
            live[q] = top
    return live


def cmd_deals(a, fetch=http):
    """Buy It Now listings at or under top price, and auctions closing
    in the next day with the most to bid. A low bid on an auction that
    still has days to run is not a deal, so those are left out."""
    today = a.date or dt.date.today().isoformat()
    when = now()
    tops = tops_by_query(a.ledger, today)
    token = get_token(fetch)
    found, bids = [], []
    log = load("deals_log.json", {})
    for q in watched(a.watch):
        top = tops.get(q.lower())
        if not top:
            continue
        try:
            fixed, _ = search(token, q, "FIXED_PRICE", "price", 50, fetch)
            auctions, _ = search(token, q, "AUCTION", "endingSoonest", 50,
                                 fetch)
        except (urllib.error.URLError, KeyError, ValueError):
            continue
        for it in fixed:
            p, post = price_of(it), postage_of(it)
            if p is None or post is None or p + post > top:
                continue
            found.append({"query": q, "price": p, "postage": post,
                          "top": top, "title": it.get("title"),
                          "url": it.get("itemWebUrl")})
            log.setdefault(it["itemId"], {"d": today, "q": q,
                                          "cost": p + post, "top": top})
        for it in auctions:
            p, post, end = price_of(it), postage_of(it), it.get("itemEndDate")
            if p is None or post is None or not end or p + post > top:
                continue
            try:
                ends = dt.datetime.fromisoformat(end.replace("Z", "+00:00"))
            except ValueError:
                continue
            if 0 <= (ends - when).total_seconds() <= 86400:
                bids.append({"query": q, "bid_to": int(top - post),
                             "now": p, "postage": post, "ends": end,
                             "title": it.get("title"),
                             "url": it.get("itemWebUrl")})
    save("deals_log.json", log)
    save("deals.json", {"date": today, "buy_now": found, "bid": bids})
    for d in found:
        print("Buy now $%d + $%d post (top $%d) %s  %s" % (
            d["price"], d["postage"], d["top"], d["title"], d["url"]))
    for d in bids:
        print("Bid to $%d (now $%d) ends %s  %s  %s" % (
            d["bid_to"], d["now"], d["ends"], d["title"], d["url"]))
    print("%d to buy now, %d auctions to bid on." % (len(found), len(bids)))


def cmd_supply(a):
    """The test the whole plan rests on: how many buys a week does the
    market really offer at the rules' prices? Counts, over the last 28
    days, Buy It Now listings seen at or under top price and auctions
    that closed at or under it (ones a top-price bid would have won)."""
    today = a.date or dt.date.today().isoformat()
    tops = tops_by_query(a.ledger, today)
    if not tops:
        print("No searches priced yet. The watch needs %d days, then "
              "`market.py buylist`." % MIN_DAYS)
        return

    def recent(d):
        age = verdict.days_between(d, today)
        return age is not None and 0 <= age < 28

    bands = {}
    unseen = 0

    def add(top, kind):
        band = "under $150 a buy" if top < 150 else "$150 and over a buy"
        bands.setdefault(band, {"buy_now": 0, "auction": 0})[kind] += 1

    first = today
    for q in watched(a.watch):
        top = tops.get(q.lower())
        state = load(slug(q) + ".json", None)
        if not top or not state:
            continue
        first = min(first, state.get("first_seen", today))
        for o in state.get("offers", {}).values():
            if recent(o["d"]) and o["c"] <= top:
                add(top, "buy_now")
        for srec in state.get("sold", {}).values():
            if srec.get("k") != "auction" or not recent(srec["d"]):
                continue
            if srec.get("g", 0) > NEAR_MIN:
                unseen += 1   # last look too early to know the final price
            elif srec.get("s") is not None and srec["p"] + srec["s"] <= top:
                add(top, "auction")
    weeks = max(1.0, min(28, verdict.days_between(first, today) or 0) / 7.0)
    total = 0
    for band in sorted(bands):
        b = bands[band]
        n = b["buy_now"] + b["auction"]
        total += n
        print("%-20s %.1f a week (%d buy-now, %d winnable auctions)" % (
            band, n / weeks, b["buy_now"], b["auction"]))
    target = verdict.load_rules()["target_weekly_buys"]
    per_week = total / weeks
    print("Supply: %.1f buys a week on offer at rule prices, over %.0f "
          "weeks, %d searches priced. Plan needs %d." % (
              per_week, weeks, len(tops), target))
    if unseen:
        print("%d auctions closed more than %d minutes after the last "
              "look, so their final prices are unknown and they are not "
              "counted." % (unseen, NEAR_MIN))
    if per_week < target:
        print("Short. Add searches to watch.txt before putting money in; "
              "do not raise the cost share to close the gap.")


def parse_history(text):
    """Read buy-check/history.txt: eBay's own sold history, copied out
    of Seller Hub Product Research by Aaron and written down by Claude.

      == makita dhp481 | sold 212 | sell-through 64
      95 + 12.50
      110 + 0
    """
    out, cur = [], None
    for raw in text.splitlines():
        line = raw.split("#")[0].strip()
        if not line:
            continue
        if line.startswith("=="):
            parts = [x.strip() for x in line[2:].split("|")]
            cur = {"query": parts[0], "total": None, "st": None, "rows": []}
            for part in parts[1:]:
                m = re.match(r"(sold|sell-through)\s+([\d.]+)", part, re.I)
                if m and m.group(1).lower() == "sold":
                    cur["total"] = int(float(m.group(2)))
                elif m:
                    cur["st"] = float(m.group(2))
            out.append(cur)
        elif cur is not None:
            m = re.match(r"\$?([\d.]+)\s*(?:\+\s*\$?([\d.]+))?", line)
            if m:
                cur["rows"].append((float(m.group(1)),
                                    float(m.group(2) or 0)))
    return out


def backtest(searches, rules):
    """Pure arithmetic on 90 days of real sales: what the rules would
    pay for each search, and how many of the real sales went for that
    or less, delivered. Those are the buys that existed."""
    results = []
    for q in searches:
        rows = q["rows"]
        prices = [p for p, _ in rows]
        total = q["total"] or len(rows)
        r = verdict.decide(rules, prices=prices, sold_count=total,
                           sell_through=q["st"])
        res = {"query": q["query"], "verdict": r["verdict"],
               "top": r["max_buy"], "median": r["median"],
               "reason": r["reason"], "per_week": 0.0, "profit": 0.0}
        if r["verdict"] == "BUY" and rows:
            under = [p + s for p, s in rows if p + s <= r["max_buy"]]
            scale = total / float(len(rows))   # the page shows a sample
            res["per_week"] = len(under) * scale / (KEEP_DAYS / 7.0)
            net = r["price_used"] * (1 - rules["fee_rate"]) \
                - rules["overhead_per_sale"]
            if under:
                res["profit"] = net - sum(under) / len(under)
        results.append(res)
    return results


def cmd_backtest(a):
    try:
        with open(a.file) as f:
            searches = parse_history(f.read())
    except OSError:
        sys.exit("No history file at %s." % a.file)
    if not searches:
        sys.exit("No searches in %s." % a.file)
    rules = verdict.load_rules()
    results = backtest(searches, rules)
    buys = sorted((r for r in results if r["per_week"] > 0),
                  key=lambda r: -r["per_week"] * r["profit"])
    for r in buys:
        print("%-34s top $%-4d %.1f a week  about $%d profit each" % (
            r["query"][:34], r["top"], r["per_week"], r["profit"]))
    skipped = [r for r in results if r["verdict"] != "BUY"]
    none = [r for r in results if r["verdict"] == "BUY"
            and r["per_week"] == 0]
    per_week = sum(r["per_week"] for r in buys)
    weekly = sum(r["per_week"] * r["profit"] for r in buys)
    print("%d searches: %d with buys, %d sell well but never went cheap "
          "enough, %d fail the demand rules." % (
              len(results), len(buys), len(none), len(skipped)))
    print("Ceiling: %.1f buys a week existed at rule prices, worth about "
          "$%d a week if every one were won and sold at the predicted "
          "price." % (per_week, weekly))
    for share in (0.5, 0.25):
        print("  Winning %d%% of them: %.1f buys, about $%d a week." % (
            share * 100, per_week * share, weekly * share))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--ledger", default=verdict.LEDGER_PATH)
    p.add_argument("--watch", default=WATCH)
    p.add_argument("--date")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("collect").set_defaults(fn=cmd_collect)
    sub.add_parser("selftest").set_defaults(fn=cmd_selftest)
    n = sub.add_parser("numbers")
    n.add_argument("query")
    n.set_defaults(fn=cmd_numbers)
    sub.add_parser("buylist").set_defaults(fn=cmd_buylist)
    sub.add_parser("deals").set_defaults(fn=cmd_deals)
    sub.add_parser("supply").set_defaults(fn=cmd_supply)
    b = sub.add_parser("backtest")
    b.add_argument("file", nargs="?",
                   default=os.path.join(HERE, "history.txt"))
    b.set_defaults(fn=cmd_backtest)
    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
