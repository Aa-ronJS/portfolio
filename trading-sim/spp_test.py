"""What did ASX share purchase plans pay? Uses data/spp_announcements.csv (spp_fetch.py).
python3 spp_test.py  -> spp_results.csv and a printed summary"""
import os, re, time, subprocess, collections, json
import requests, pandas as pd, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "data"); P = os.path.join(D, "spp_pdf")
UA = {"User-Agent": "Mozilla/5.0"}
os.makedirs(P, exist_ok=True)
OFFER = r"booklet|offer|document|opens|open\b|prospectus|invitation|launch|letter|terms"
RESULT = r"result|completion|complet|closes|closed|close early|oversubscri|outcome|issue of|allot"
BAD = r"sppha|withdraw|interest payment"

def text(key):
    f = os.path.join(P, key + ".txt")
    if not os.path.exists(f):
        try:
            r = requests.get(f"https://cdn-api.markitdigital.com/apiman-gateway/ASX/asx-research/1.0/file/{key}", headers=UA, timeout=60)
            open(f[:-4] + ".pdf", "wb").write(r.content)
            subprocess.run(["pdftotext", "-layout", f[:-4] + ".pdf", f], timeout=60, capture_output=True)
            os.remove(f[:-4] + ".pdf")
        except Exception:
            pass
        if not os.path.exists(f): open(f, "w").write("")
        time.sleep(0.2)
    return open(f, errors="ignore").read()

def prices(sym):
    f = os.path.join(P, sym + ".px.csv")
    if not os.path.exists(f):
        s = pd.Series(dtype=float)
        try:
            r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}.AX",
                             params={"period1": 1735689600 - 86400 * 200, "period2": int(time.time()), "interval": "1d"}, headers=UA, timeout=40)
            res = r.json()["chart"]["result"][0]
            s = pd.Series(res["indicators"]["quote"][0]["close"], index=pd.to_datetime(res["timestamp"], unit="s").normalize()).dropna()
        except Exception:
            pass
        s.to_csv(f); time.sleep(0.25)
    s = pd.read_csv(f, index_col=0, parse_dates=True)
    return s.iloc[:, 0] if len(s.columns) else pd.Series(dtype=float)

def offer_price(t, ref):
    """Most-mentioned dollar price tied to 'per share' / 'issue price', sanity-checked against market."""
    c = collections.Counter()
    for m in re.finditer(r"(?:A?\$|AUD\s?)\s?(\d{1,3}\.\d{2,5})\s*(?:\(.{0,30}?\)\s*)?(?:per|for each|each)\s+(?:new\s+|spp\s+)?(?:fully paid\s+)?(?:ordinary\s+)?(?:share|security|unit|cdi|stapled)", t, re.I):
        c[float(m.group(1))] += 1
    for m in re.finditer(r"(?:issue|offer|spp|purchase)\s+price\s+(?:is|of|will be|per\s+\w+\s+(?:is|of))?\s*(?:A?\$|AUD\s?)\s?(\d{1,3}\.\d{2,5})", t, re.I):
        c[float(m.group(1))] += 2
    for v, _ in c.most_common():
        if ref and 0.45 * ref <= v <= 1.15 * ref: return v
    return None

def money(t, pat):
    m = re.search(pat, t, re.I | re.S)
    if not m: return None
    v = float(m.group(1).replace(",", ""))
    u = (m.group(2) or "").lower()
    return v * (1e6 if u.startswith("m") else 1e3 if u.startswith(("k", "t")) else 1)

if __name__ == "__main__":
    a = pd.read_csv(os.path.join(D, "spp_announcements.csv"), parse_dates=["date"])
    a = a[~a.headline.str.contains(BAD, case=False)].sort_values("date")
    a["d"] = a.date.dt.tz_localize(None).dt.normalize()
    rows = []
    for sym, g in a.groupby("symbol"):
        g = g.copy(); g["ev"] = (g.d.diff().dt.days > 120).cumsum()
        for _, e in g.groupby("ev"):
            res = e[e.headline.str.contains(RESULT, case=False)]
            off = e[e.headline.str.contains(OFFER, case=False) & ~e.headline.str.contains(RESULT, case=False)]
            if res.empty: continue
            px = prices(sym)
            if len(px) < 30: continue
            first, rdate = e.d.iloc[0], res.d.iloc[-1]
            pre = px[px.index < first]
            if pre.empty: continue
            ref = pre.iloc[-1]
            price = None
            for k in list(off.key) + list(e.key):
                price = offer_price(text(k), ref)
                if price: break
            if not price: continue
            rt = " ".join(text(k) for k in res.key)
            after = px[px.index >= rdate]
            if len(after) < 6: continue
            raised = money(rt, r"rais(?:ed|ing)\s+(?:a total of\s+|approximately\s+|gross proceeds of\s+)?(?:A?\$)\s?([\d,\.]+)\s*(million|m\b|k\b|thousand)?")
            applied = money(rt, r"applications?\s+(?:totall?ing|for|of|worth)?\s*(?:a total of\s+|approximately\s+|in excess of\s+|over\s+)?(?:A?\$)\s?([\d,\.]+)\s*(million|m\b|k\b|thousand)?")
            rows.append(dict(symbol=sym, first=first.date(), result=rdate.date(), offer=price, pre=round(ref, 4),
                             discount=round(1 - price / ref, 4), at_result=round(after.iloc[0] / price - 1, 4),
                             plus5=round(after.iloc[5] / price - 1, 4), plus20=round(after.iloc[min(20, len(after) - 1)] / price - 1, 4),
                             scaled=bool(re.search(r"scale[d\s-]*back|scaling back|pro[\s-]?rata basis", rt, re.I)) and not bool(re.search(r"no scale[\s-]*back|not (?:be )?scaled?", rt, re.I)),
                             oversub=bool(re.search(r"oversubscri|over-subscri|exceed", rt, re.I)),
                             shortfall=bool(re.search(r"shortfall", rt, re.I)), raised=raised, applied=applied, small=ref < 0.20))
    r = pd.DataFrame(rows); r.to_csv(os.path.join(H, "spp_results.csv"), index=False)
    def summ(x, lab):
        if len(x) == 0: return
        print(f"{lab:38s} n={len(x):3d}  discount {100*x.discount.median():5.1f}%  gain at allotment(+5d): mean {100*x.plus5.mean():5.1f}% median {100*x.plus5.median():5.1f}%  in profit {100*(x.plus5>0).mean():3.0f}%  worst {100*x.plus5.min():5.1f}%  best {100*x.plus5.max():5.1f}%  +20d mean {100*x.plus20.mean():5.1f}%")
    print("events with a results notice, price and offer price:", len(r))
    summ(r, "All offers"); summ(r[r.scaled | r.oversub], "Oversubscribed / scaled back"); summ(r[~(r.scaled | r.oversub)], "Not oversubscribed")
    summ(r[r.small], "Share price under 20c"); summ(r[~r.small], "Share price 20c or more")
    summ(r[r.discount >= 0.10], "Discount 10% or more"); summ(r[r.discount < 0.10], "Discount under 10%")
    summ(r[r["first"].astype(str) < "2026-01-01"], "Launched 2025 H2"); summ(r[r["first"].astype(str) >= "2026-01-01"], "Launched 2026")
    print("per month:", round(len(r) / 18, 1))
