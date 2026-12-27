"""No-money-down buyouts: the seller is paid a share of profit for a set term,
the senior employee becomes manager and earns a stake, and the buyer keeps the rest.
Months count from January 2027. Run: python3 buyout_model.py"""
TAX = 0.25
TARGET = 200_000          # passive profit a year, after company tax and repayments
CASH_PER_DEAL = 25_000    # legal costs and working capital

# Passive income from the rest of the plan, as a yearly run-rate at mid-year
# (after company tax and loan repayments; income needing the owner's hours left out).
PLAN = {"none": {2027: 0, 2028: 0, 2029: 0, 2030: 0, 2031: 0},
        "low": {2027: 0, 2028: 5_000, 2029: 60_000, 2030: 165_000, 2031: 250_000},
        "middle": {2027: 0, 2028: 45_000, 2029: 170_000, 2030: 310_000, 2031: 400_000}}

def plan_rate(case, m):
    y = 2027 + (m - 6) / 12            # month 6 is mid 2027
    lo = int(y // 1); hi = lo + 1; f = y - lo
    p = PLAN[case]; a = p.get(lo, 0 if lo < 2027 else p[2031]); b = p.get(hi, p[2031])
    return a + (b - a) * f

def deal_rate(age, profit, seller, partner, term=48, dip=0.8, dip_months=6):
    if age < 0: return 0
    p = profit * (dip if age < dip_months else 1)
    s = seller if age < term else 0
    return p * (1 - s) * (1 - partner) * (1 - TAX)

def run(profit=150_000, seller=0.40, partner=0.25, first=6, gap=5, deals=4, fail_every=0, case="middle", term=48):
    closes = [first + i * gap for i in range(deals)]
    good = [c for i, c in enumerate(closes) if not (fail_every and (i + 1) % fail_every == 0)]
    hit = None; rows = {}
    for m in range(0, 61):
        r = sum(deal_rate(m - c, profit, seller, partner, term) for c in good) + plan_rate(case, m)
        if hit is None and r >= TARGET: hit = m
        if m in (12, 18, 24, 30, 36, 48): rows[m] = r
    return hit, rows, len(closes) * CASH_PER_DEAL

def when(m): return "not by 2032" if m is None else f"{['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][m%12]} {2027+m//12}"

if __name__ == "__main__":
    print("Run-rate reached (passive, after company tax and repayments), target $200,000\n")
    scenarios = [
        ("Base: 4 deals, $150k profit each, seller 40%, partner 25%", dict()),
        ("Smaller businesses: $100k profit each, 6 deals", dict(profit=100_000, deals=6)),
        ("Larger businesses: $200k profit each, 3 deals", dict(profit=200_000, deals=3)),
        ("Seller wants 50%", dict(seller=0.50, deals=5)),
        ("Every third deal fails, 6 attempted", dict(fail_every=3, deals=6)),
        ("Deals take twice as long to find (every 10 months)", dict(gap=10)),
        ("First deal slips to January 2028", dict(first=12)),
        ("Seller wants a fuller price: 60% for five years, 6 deals", dict(seller=0.60, term=60, deals=6)),
        ("Fuller price, larger businesses: $250k profit, 60% for five years, 4 deals", dict(profit=250_000, seller=0.60, term=60, deals=4)),
    ]
    for name, kw in scenarios:
        print(name)
        for case in ("none", "low", "middle"):
            hit, rows, cash = run(case=case, **kw)
            label = {"none": "buyouts alone", "low": "with the plan, low case", "middle": "with the plan, middle case"}[case]
            print(f"  {label:28s} target reached {when(hit):12s} | end 2027 ${rows[12]:>8,.0f}  mid 2028 ${rows[18]:>8,.0f}  end 2028 ${rows[24]:>8,.0f}  end 2029 ${rows[36]:>8,.0f}")
        print(f"  cash needed from the buyer: ${cash:,.0f}\n")
    print("No buyouts at all")
    for case in ("low", "middle"):
        hit, rows, _ = run(deals=0, case=case)
        print(f"  plan {case} case: target reached {when(hit)}")
