"""Short-term 'active' rules on daily data, with costs. python3 active.py"""
import numpy as np, pandas as pd, sim
px = sim.px
def st(r, label):
    r = r.dropna(); eq = (1 + r).cumprod(); y = (r.index[-1] - r.index[0]).days / 365.25
    ann = (1 + r).groupby(r.index.year).prod() - 1
    print(f"{label:58s} {r.index[0].year}-{r.index[-1].year}  {100*(eq.iloc[-1]**(1/y)-1):6.1f}%/yr  worst fall {100*(eq/eq.cummax()-1).min():6.1f}%  losing yrs {(ann<0).sum()}/{len(ann)}")
def rsi2_rule(sym, cost=0.0008, start="1995"):
    p = px[sym].dropna(); d = p.diff()
    up = d.clip(lower=0).ewm(alpha=0.5, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=0.5, adjust=False).mean()
    rsi = 100 * up / (up + dn)
    pos = pd.Series(0.0, index=p.index); h = 0
    s200, s5 = p.rolling(200).mean(), p.rolling(5).mean()
    for i in range(200, len(p)):
        if h == 0 and rsi.iloc[i] < 10 and p.iloc[i] > s200.iloc[i]: h = 1
        elif h == 1 and p.iloc[i] > s5.iloc[i]: h = 0
        pos.iloc[i] = h
    r = pos.shift(1) * p.pct_change() - pos.diff().abs().shift(1).fillna(0) * cost
    return r[start:], pos[start:]
def breakout(sym, n=20, m=10, cost=0.0025):
    p = px[sym].dropna(); hi = p.rolling(n).max().shift(1); lo = p.rolling(m).min().shift(1)
    pos = pd.Series(np.nan, index=p.index); pos[p > hi] = 1; pos[p < lo] = 0; pos = pos.ffill().fillna(0)
    return pos.shift(1) * p.pct_change() - pos.diff().abs().shift(1).fillna(0) * cost, pos
for sym in ["SPY", "EFA", "EEM", "VAS.AX"]:
    r, pos = rsi2_rule(sym); st(r, f"Buy-the-dip (RSI-2) on {sym}, in market {100*pos.mean():.0f}% of days")
    st(px[sym].dropna().pct_change()[r.dropna().index[0]:], f"   just holding {sym}")
r, _ = rsi2_rule("SPY"); st(r["2013":], "Buy-the-dip on SPY, last 14 years only"); 
for sym in ["BTC-USD", "ETH-USD", "SPY", "GLD", "AUDUSD=X", "EURUSD=X"]:
    r, pos = breakout(sym, cost=0.0025 if "USD" in sym and "=" not in sym else 0.0008); st(r["2018":], f"20-day breakout on {sym} since 2018")
# leverage is not edge: trend rule at 1x, 2x, 3x (borrowing at bills + 1.5%)
W = sim.w_trend(); s, _, _ = sim.run_weights(W, 50_000); c = sim.cash_m.reindex(s.index)
for L in (1, 2, 3):
    rl = L * s - (L - 1) * (c + 0.015 / 12); eq = (1 + rl).cumprod()
    print(f"Trend rule at {L}x borrowed: {100*(eq.iloc[-1]**(12/len(rl))-1):.1f}%/yr, worst fall {100*(eq/eq.cummax()-1).min():.0f}%")
print("5%/month for 20 years on $50k:", f"${50_000*1.05**240:,.0f}")
