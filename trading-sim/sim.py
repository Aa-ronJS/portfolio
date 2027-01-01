"""Backtest rule-based strategies on real history, with costs, at three float sizes,
then bootstrap forward outcomes. Run fetch.py first.  python3 sim.py"""
import os, json
import numpy as np, pandas as pd

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FLOATS = [5_000, 20_000, 50_000]
FEE_MIN, FEE_BPS, SLIP_BPS = 3.0, 3.0, 5.0     # per ETF trade: $3 minimum or 0.03%, plus 0.05% slippage
CRYPTO_COST = 0.0025                            # per switch, fee plus spread
FX_COST = 0.0003                                # per unit of turnover
rng = np.random.default_rng(7)

px = pd.read_csv(os.path.join(D, "prices.csv"), index_col=0, parse_dates=True).sort_index()
me = px.ffill(limit=5).resample("ME").last()
me = me[me.index <= "2026-12-31"]
mret = me.pct_change()
cash_m = (me["^IRX"].shift(1) / 100 / 12).fillna(0)          # T-bill return earned over each month

def stats(r, cash=None):
    r = r.dropna()
    eq = (1 + r).cumprod()
    yrs = len(r) / 12
    cagr = eq.iloc[-1] ** (1 / yrs) - 1
    dd = (eq / eq.cummax() - 1).min()
    ex = r - (cash.reindex(r.index) if cash is not None else 0)
    ann = (1 + r).groupby(r.index.year).prod() - 1
    return dict(start=str(r.index[0].date())[:7], years=round(yrs, 1), cagr=round(cagr * 100, 1),
                vol=round(r.std() * np.sqrt(12) * 100, 1), maxdd=round(dd * 100, 1),
                sharpe=round(ex.mean() / r.std() * np.sqrt(12), 2),
                worst_year=round(ann.min() * 100, 1), losing_years=int((ann < 0).sum()),
                n_years=int(len(ann)))

def run_weights(W, float0, band=0.05):
    """W: month-end target weights (rest in cash). Dollar simulation with fixed + % costs."""
    assets = list(W.columns)
    hold = dict.fromkeys(assets, 0.0); cash = float(float0)
    out, ntr, cost_tot = [], 0, 0.0
    idx = W.index
    for i in range(len(idx) - 1):
        t, t1 = idx[i], idx[i + 1]
        eq = cash + sum(hold.values())
        for a in assets:
            tgt = W.at[t, a] * eq
            diff = tgt - hold[a]
            if abs(diff) > band * eq or (W.at[t, a] == 0 and hold[a] > 0):
                c = max(FEE_MIN, abs(diff) * FEE_BPS / 1e4) + abs(diff) * SLIP_BPS / 1e4
                hold[a] += diff; cash -= diff + c; ntr += 1; cost_tot += c
        eq0 = eq
        for a in assets:
            r = mret.at[t1, a]
            hold[a] *= 1 + (0 if np.isnan(r) else r)
        cash *= 1 + cash_m.at[t1]
        out.append((t1, (cash + sum(hold.values())) / eq0 - 1))
    s = pd.Series(dict(out))
    return s, ntr / (len(s) / 12), cost_tot / (len(s) / 12)

# ---- strategy definitions (signals use only data up to the decision month-end)
def w_hold(sym):
    return pd.DataFrame({sym: 1.0}, index=me.index[me[sym].notna()])

def w_6040():
    i = me.index[me[["SPY", "IEF"]].notna().all(axis=1)]
    return pd.DataFrame({"SPY": 0.6, "IEF": 0.4}, index=i)

def w_trend(assets=("SPY", "EFA", "IEF", "VNQ", "DBC"), n=10):
    p = me[list(assets)]
    sig = (p > p.rolling(n).mean()).astype(float)
    ok = p.rolling(n).mean().notna().all(axis=1)
    return (sig / len(assets))[ok]

def w_dualmom(look=12):
    p = me[["SPY", "EFA", "AGG"]]
    r = p.pct_change(look)
    bills = (1 + cash_m).rolling(look).apply(np.prod, raw=True) - 1
    W = pd.DataFrame(0.0, index=p.index, columns=["SPY", "EFA", "AGG"])
    for t in p.index:
        if r.loc[t].isna().any(): continue
        best = "SPY" if r.at[t, "SPY"] >= r.at[t, "EFA"] else "EFA"
        W.at[t, best if r.at[t, best] > bills.at[t] else "AGG"] = 1.0
    return W[r.notna().all(axis=1)]

def crypto_trend(sym, n=200):
    p = px[sym].dropna()
    sig = (p > p.rolling(n).mean()).astype(float)[p.rolling(n).mean().notna()]
    pos = sig.shift(1).dropna()
    cash_d = (px["^IRX"].ffill().reindex(pos.index).ffill() / 100 / 365).fillna(0)
    r = pos * p.pct_change().reindex(pos.index) + (1 - pos) * cash_d - pos.diff().abs().fillna(0) * CRYPTO_COST
    m = (1 + r).resample("ME").prod() - 1
    hold = (1 + p.pct_change().reindex(pos.index)).resample("ME").prod() - 1
    return m[m.index <= "2026-12-31"], hold[hold.index <= "2026-12-31"], pos.diff().abs().sum() / (len(pos) / 365), pos.mean()

def fx_trend(look=12):
    pairs = [c for c in me.columns if c.endswith("=X")]
    p = me[pairs].dropna()
    sig = np.sign(p.pct_change(look)).dropna()
    pos = sig / len(pairs)
    r = (pos.shift(1) * p.pct_change()).sum(axis=1) - pos.diff().abs().sum(axis=1).shift(1).fillna(0) * FX_COST
    r = r.reindex(sig.index[1:])
    return r + cash_m.reindex(r.index), r

def funding(inst):
    f = pd.read_csv(os.path.join(D, f"funding_{inst}.csv"), index_col=0, parse_dates=True)["interest_1h"]
    f = f[f.index < "2027-01-01"]
    return f.groupby(f.index.year).sum() * 100, (f.resample("ME").sum())

def bootstrap(r, float0, years, n=5000, block=12, haircut=0.0, cash=None):
    """Stationary block bootstrap of monthly returns. haircut shrinks return above cash."""
    r = r.dropna()
    x = r.values.copy()
    if haircut and cash is not None:
        c = cash.reindex(r.index).values
        x = x - haircut * (x - c).mean()
    T, N = years * 12, len(x)
    ends, dds = np.empty(n), np.empty(n)
    for k in range(n):
        path, j = np.empty(T), rng.integers(N)
        for t in range(T):
            if rng.random() < 1 / block: j = rng.integers(N)
            path[t] = x[j % N]; j += 1
        eq = np.cumprod(1 + path)
        ends[k] = eq[-1] * float0
        dds[k] = (eq / np.maximum.accumulate(eq) - 1).min()
    q = np.percentile(ends, [10, 50, 90])
    return dict(p10=round(q[0]), p50=round(q[1]), p90=round(q[2]),
                p_loss=round((ends < float0).mean() * 100, 1), med_dd=round(np.median(dds) * 100, 1))

if __name__ == "__main__":
    R = {"costs": dict(fee_min=FEE_MIN, fee_bps=FEE_BPS, slip_bps=SLIP_BPS, crypto=CRYPTO_COST, fx=FX_COST)}
    series = {}
    etf = {"Hold US shares (SPY)": w_hold("SPY"), "Hold 60/40 (SPY/IEF)": w_6040(),
           "Trend, 5 asset classes, 10-month average": w_trend(),
           "Dual momentum (US / intl shares / bonds)": w_dualmom(),
           "Hold Australian shares (VAS.AX)": w_hold("VAS.AX"),
           "Hold global shares in AUD (VGS.AX)": w_hold("VGS.AX")}
    R["etf"] = {}
    for name, W in etf.items():
        R["etf"][name] = {}
        for f in FLOATS:
            s, tr, cost = run_weights(W, f)
            R["etf"][name][f] = dict(stats(s, cash_m), trades_yr=round(tr, 1), cost_yr=round(cost))
            series[(name, f)] = s
    # common window for a fair comparison
    common = series[("Trend, 5 asset classes, 10-month average", 20_000)].index
    R["common"] = {n: stats(series[(n, 20_000)].reindex(common), cash_m) for n in list(etf)[:4]}
    R["common_2008"] = {n: round(((1 + series[(n, 20_000)]["2008"]).prod() - 1) * 100, 1) for n in list(etf)[:4]}
    R["common_2022"] = {n: round(((1 + series[(n, 20_000)]["2022"]).prod() - 1) * 100, 1) for n in list(etf)[:4]}
    # decade split
    R["split"] = {}
    for n in list(etf)[:4]:
        s = series[(n, 20_000)].reindex(common)
        R["split"][n] = {k: stats(s[a:b], cash_m)["cagr"] for k, (a, b) in
                         {"2007-2012": ("2007", "2012"), "2013-2019": ("2013", "2019"), "2020-2026": ("2020", "2026")}.items()}
    # put writing index vs S&P 500 total return
    pw = mret[["^PUT", "^SP500TR"]].dropna()
    R["putwrite"] = {c: stats(pw[c], cash_m) for c in pw}
    R["putwrite_2012on"] = {c: stats(pw[c]["2012":], cash_m) for c in pw}
    # crypto
    R["crypto"] = {}
    for sym in ["BTC-USD", "ETH-USD"]:
        m, h, sw, inmkt = crypto_trend(sym)
        R["crypto"][sym] = dict(trend=stats(m, cash_m), hold=stats(h, cash_m), switches_yr=round(sw, 1), in_market=round(inmkt * 100))
        R["crypto"][sym]["trend_2021on"] = stats(m["2021":], cash_m); R["crypto"][sym]["hold_2021on"] = stats(h["2021":], cash_m)
        series[(sym + " trend", 0)] = m; series[(sym + " hold", 0)] = h
    # mixed: 80% trend ETFs + 20% BTC trend
    a = series[("Trend, 5 asset classes, 10-month average", 20_000)]; b = series[("BTC-USD trend", 0)]
    mix = (0.8 * a + 0.2 * b).dropna()["2018":]; R["mix_80_20"] = stats(mix, cash_m); series[("mix", 0)] = mix
    # funding carry
    R["funding"] = {}
    for inst in ["BTC-PERPETUAL", "ETH-PERPETUAL"]:
        y, m = funding(inst)
        R["funding"][inst] = {int(k): round(v, 1) for k, v in y.items()}
        R["funding"][inst]["neg_months_pct"] = round((m < 0).mean() * 100)
        series[(inst, 0)] = m
    bills_y = ((1 + cash_m["2019":]).groupby(cash_m["2019":].index.year).prod() - 1) * 100
    R["bills_by_year"] = {int(k): round(v, 1) for k, v in bills_y.items()}
    # fx
    fx, fx_ex = fx_trend()
    R["fx_trend"] = dict(stats(fx, cash_m), excess_cagr=round(((1 + fx_ex).prod() ** (12 / len(fx_ex)) - 1) * 100, 1))
    # what a discretionary short-term trader needs: 500 trades a year, 1% of float risked per trade,
    # win and loss the same size, costs (spread, commission, slippage) 7% of the amount risked
    R["active"] = {}
    for wr in (0.50, 0.52, 0.535, 0.55, 0.60):
        n, risk, cost = 500, 0.01, 0.07
        wins = rng.random((5000, n)) < wr
        eq = np.cumprod(1 + np.where(wins, risk, -risk) - risk * cost, axis=1)
        end = eq[:, -1]
        R["active"][wr] = dict(median_pct=round((np.median(end) - 1) * 100, 1), p_loss=round((end < 1).mean() * 100, 1),
                               med_dd=round(np.median((eq / np.maximum.accumulate(eq, axis=1) - 1).min(axis=1)) * 100, 1))
    # forward bootstrap
    R["forward"] = {}
    picks = {"Hold US shares (SPY)": lambda f: series[("Hold US shares (SPY)", f)],
             "Trend, 5 asset classes, 10-month average": lambda f: series[("Trend, 5 asset classes, 10-month average", f)],
             "Dual momentum (US / intl shares / bonds)": lambda f: series[("Dual momentum (US / intl shares / bonds)", f)],
             "80% trend ETFs + 20% BTC trend": lambda f: series[("mix", 0)],
             "BTC trend alone": lambda f: series[("BTC-USD trend", 0)]["2018":]}
    for n, g in picks.items():
        R["forward"][n] = {}
        for f in FLOATS:
            R["forward"][n][f] = {f"{y}y_{tag}": bootstrap(g(f), f, y, haircut=h, cash=cash_m)
                                  for y in (1, 5, 10) for tag, h in (("hist", 0.0), ("half", 0.5))}
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), "w"), indent=1, default=str)
    print(json.dumps(R, indent=1, default=str))
