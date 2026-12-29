#!/usr/bin/env python3
"""Automatic eBay sold and for-sale numbers, through eBay's official API.

eBay forbids robots on its website but gives every developer account the
Browse API. That API only shows live listings, so this builds sold data
by watching: an auction with bids in its last hour is a sale at about
that price, and a fixed-price listing that disappears overnight is
counted as sold at its asking price. A GitHub Action runs `collect`
every hour (.github/workflows/market.yml) and commits what it saw.

Needs EBAY_CLIENT_ID and EBAY_CLIENT_SECRET (a free eBay developer
"production keyset"). In GitHub they are repository secrets.

  market.py collect            # hourly: record sales for every watched search
  market.py numbers "<query>"  # the --sold/--active-count args for verdict.py
  market.py buylist            # run every watched search through the rules
  market.py deals              # eBay listings priced under their top price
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
WINDOW_MIN = 70          # an auction this close to ending counts as final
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
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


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

    for it in auctions:
        end, price = it.get("itemEndDate"), price_of(it)
        if not end or price is None or int(it.get("bidCount") or 0) < 1:
            continue
        try:
            ends = dt.datetime.fromisoformat(end.replace("Z", "+00:00"))
        except ValueError:
            continue
        mins = (ends - when).total_seconds() / 60
        if 0 <= mins <= WINDOW_MIN:
            sold[it["itemId"]] = {"p": price, "d": ends.date().isoformat(),
                                  "k": "auction"}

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
        if snap.get("date") != today:
            state["fixed"] = {"date": today, "items": seen,
                              "complete": fixed_total <= len(fixed) + 5}
        state["active"] = fixed_total + len(auctions)

    cutoff = (when.date() - dt.timedelta(days=KEEP_DAYS)).isoformat()
    for item_id in [k for k, v in sold.items() if v["d"] < cutoff]:
        del sold[item_id]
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


def cmd_deals(a, fetch=http):
    """Live eBay listings priced at or under the buy list's top price."""
    today = a.date or dt.date.today().isoformat()
    tops = {}
    for r in verdict.read_ledger(a.ledger):
        if r.get("query"):
            tops[r["query"].lower()] = r
    token = get_token(fetch)
    found = []
    for q in watched(a.watch):
        r = tops.get(q.lower())
        top = verdict.num((r or {}).get("max_buy"))
        age = verdict.days_between((r or {}).get("date"), today)
        if not top or r.get("verdict") not in ("BUY", "OFFER") \
                or age is None or age > 45:
            continue
        try:
            items, _ = search(token, q, "FIXED_PRICE|AUCTION", "price", 50,
                              fetch)
        except (urllib.error.URLError, KeyError, ValueError):
            continue
        for it in items:
            p, post = price_of(it), postage_of(it)
            if p is not None and post is not None and p + post <= top:
                found.append({"query": q, "price": p, "postage": post,
                              "top": top, "bid_to": int(top - post),
                              "title": it.get("title"),
                              "url": it.get("itemWebUrl"),
                              "ends": it.get("itemEndDate"),
                              "where": (it.get("itemLocation") or {})
                              .get("postalCode")})
    save("deals.json", {"date": today, "deals": found})
    for d in found:
        print("$%d + $%d post (pay up to $%d) %s  %s" % (
            d["price"], d["postage"], d["bid_to"], d["title"], d["url"]))
    print("%d eBay listings at or under their top price." % len(found))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--ledger", default=verdict.LEDGER_PATH)
    p.add_argument("--watch", default=WATCH)
    p.add_argument("--date")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("collect").set_defaults(fn=cmd_collect)
    n = sub.add_parser("numbers")
    n.add_argument("query")
    n.set_defaults(fn=cmd_numbers)
    sub.add_parser("buylist").set_defaults(fn=cmd_buylist)
    sub.add_parser("deals").set_defaults(fn=cmd_deals)
    a = p.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main()
