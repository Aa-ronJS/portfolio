"""Download the price history the simulations use. Public endpoints, no keys.
Run: python3 fetch.py   (writes CSVs into data/)"""
import json, time, sys, os
import requests, pandas as pd

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
UA = {"User-Agent": "Mozilla/5.0"}
YAHOO = ["SPY", "EFA", "EEM", "IEF", "TLT", "GLD", "DBC", "VNQ", "AGG", "SHY", "BIL",
         "MTUM", "VAS.AX", "VGS.AX", "^PUT", "^SP500TR", "^IRX",
         "AUDUSD=X", "EURUSD=X", "GBPUSD=X", "USDJPY=X", "USDCAD=X", "USDCHF=X",
         "NZDUSD=X", "BTC-USD", "ETH-USD"]

def yahoo(sym):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{requests.utils.quote(sym)}"
    r = requests.get(u, params={"period1": 0, "period2": int(time.time()), "interval": "1d",
                             "events": "div,split"},
                     headers=UA, timeout=60)
    r.raise_for_status()
    res = r.json()["chart"]["result"][0]
    idx = pd.to_datetime(res["timestamp"], unit="s").normalize()
    q = res["indicators"]
    adj = q.get("adjclose", [{}])[0].get("adjclose") or q["quote"][0]["close"]
    s = pd.Series(adj, index=idx, name=sym).dropna()
    return s[~s.index.duplicated(keep="last")]

def deribit_funding(inst="BTC-PERPETUAL", start="2019-05-01"):
    out, t0 = [], int(pd.Timestamp(start).timestamp() * 1000)
    end = int(time.time() * 1000)
    step = 30 * 24 * 3600 * 1000
    while t0 < end:
        r = requests.get("https://www.deribit.com/api/v2/public/get_funding_rate_history",
                         params={"instrument_name": inst, "start_timestamp": t0,
                                 "end_timestamp": min(t0 + step, end)}, headers=UA, timeout=60)
        rows = r.json().get("result", [])
        out += [(x["timestamp"], x["interest_1h"], x["index_price"]) for x in rows]
        t0 += step
        time.sleep(0.15)
    df = pd.DataFrame(out, columns=["ts", "interest_1h", "index"]).drop_duplicates("ts")
    df["ts"] = pd.to_datetime(df["ts"], unit="ms")
    return df.set_index("ts").sort_index()

if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    cols = {}
    for s in YAHOO:
        try:
            cols[s] = yahoo(s); print(s, cols[s].index[0].date(), cols[s].index[-1].date(), len(cols[s]))
        except Exception as e:
            print("FAIL", s, e, file=sys.stderr)
        time.sleep(0.3)
    pd.DataFrame(cols).to_csv(os.path.join(D, "prices.csv"))
    for inst in ["BTC-PERPETUAL", "ETH-PERPETUAL"]:
        f = deribit_funding(inst); print(inst, f.index[0], f.index[-1], len(f))
        f.to_csv(os.path.join(D, f"funding_{inst}.csv"))
