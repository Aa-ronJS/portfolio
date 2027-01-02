"""Income engine: surplus income buys cashflow, cashflow buys more. python3 engine.py
Assumptions are at the top; nothing here is a measured result."""
MULT = 2.5        # price paid as a multiple of stated yearly profit
REAL = 0.80       # share of stated profit that turns out real after checking and running costs
DEAL = 40_000     # size of each purchase
IDLE = 0.045      # yearly interest on cash waiting for a deal
def run(surplus, start, drift, years=5, fail_every=0):
    cash, assets, log, n = start, [], [], 0
    for m in range(1, years * 12 + 1):
        inc = sum(assets) / 12
        cash = cash * (1 + IDLE / 12) + surplus + inc
        if cash >= DEAL:
            n += 1
            assets.append(0.0 if fail_every and n % fail_every == 0 else DEAL / MULT * REAL); cash -= DEAL
        if m % 12 == 0:
            assets = [a * (1 + drift) for a in assets]
            log.append((m // 12, round(sum(assets)), len(assets), round(cash)))
    return log
def index_only(surplus, start, r=0.07, years=5):
    v = start
    for m in range(years * 12): v = v * (1 + r / 12) + surplus
    return round(v), round(v * 0.04)
for surplus in (1000, 2000, 4000):
    print(f"\nSurplus ${surplus}/month, starting float $20,000")
    v, inc = index_only(surplus, 20_000); print(f"  index fund only: ${v:,} after 5 years, about ${inc:,}/yr of income at a 4% draw")
    for lab, d, f in (("left alone, profit fades 15%/yr, 1 in 4 fails", -0.15, 4), ("kept flat, 1 in 4 fails", 0.0, 4), ("kept flat, none fail", 0.0, 0), ("grown 15%/yr, 1 in 4 fails", 0.15, 4)):
        L = run(surplus, 20_000, d, fail_every=f)
        print(f"  {lab:46s}", " | ".join(f"y{y}: ${a:,}/yr from {k} buys" for y, a, k, c in L if y in (1, 3, 5)))
