"""Collect every ASX announcement whose headline mentions a share purchase plan.
python3 spp_fetch.py 2025-07-01 2026-12-31  -> data/spp_announcements.csv"""
import sys, time, os, requests, pandas as pd
B = "https://asx.api.markitdigital.com/asx-research/1.0/markets/announcements"
UA = {"User-Agent": "Mozilla/5.0"}
KEYS = ("share purchase plan", "spp", "security purchase plan", "securities purchase plan", "unit purchase plan")
def day(d):
    out, page = [], 0
    while True:
        for attempt in range(4):
            try:
                r = requests.get(B, params={"itemsPerPage": 100, "page": page, "dateStart": d, "dateEnd": d}, headers=UA, timeout=40)
                items = r.json()["data"]["items"]; break
            except Exception:
                time.sleep(2 + 3 * attempt); items = None
        if not items: break
        out += items
        if len(items) < 100: break
        page += 1
    return out
if __name__ == "__main__":
    a, b = sys.argv[1], sys.argv[2]
    rows, n = [], 0
    for d in pd.bdate_range(a, b):
        its = day(str(d.date())); n += len(its)
        for x in its:
            h = x["headline"].lower()
            if any(k in h.replace("-", " ").split() or k in h for k in KEYS):
                rows.append((x["date"], x["symbol"], x["headline"], x["documentKey"], x.get("isPriceSensitive")))
        if d.day <= 1 or d.dayofweek == 0: print(d.date(), n, len(rows), flush=True)
    df = pd.DataFrame(rows, columns=["date", "symbol", "headline", "key", "sensitive"]).drop_duplicates("key")
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "spp_announcements.csv")
    df.to_csv(p, index=False); print("saved", len(df), "of", n)
