"""Laundromat buy-and-grow model. Change the inputs at the top and rerun:
    python3 laundromat_growth_model.py
All dollar inputs are assumptions unless marked LISTING."""

RENT = 669 * 52            # LISTING: $669/week incl. outgoings and water
UTIL_SHARE = 0.18          # gas + power as share of takings (water is in the rent)
CARD_SHARE = 0.02
CLEANER = 12_500
REPAIRS = 9_000
INSURANCE = 3_000
ATTENDANT = 4_000          # local on-call person
OTHER = 3_000              # software, cameras, phone, accounting
RESERVE = 10_000           # set aside for machine replacement, not spendable
TAX = 0.25
RATE, YEARS = 0.085, 7     # business loan
BUY_COSTS = 25_000         # legal, checks, working capital per purchase

def profit(takings):
    costs = RENT + takings*(UTIL_SHARE+CARD_SHARE) + CLEANER + REPAIRS + INSURANCE + ATTENDANT + OTHER
    return takings - costs          # before reserve, interest, tax

def run(takings, price, debt_share, horizon=12, label="", contribution=0):
    p = profit(takings)
    pay = lambda L: L*RATE/(1-(1+RATE)**-YEARS)
    loans = []                      # [balance, payment, years_left]
    shops, cash, wages_total = 0, 0.0, 0.0
    start_cash = price*(1-debt_share) + BUY_COSTS
    def buy():
        nonlocal shops
        L = price*debt_share
        if L: loans.append([L, pay(L), YEARS])
        shops += 1
    buy()
    rows = []
    for y in range(1, horizon+1):
        interest = sum(l[0]*RATE for l in loans)
        repay = sum(l[1] for l in loans)
        tax = max(0, shops*p - interest) * TAX
        free = shops*(p-RESERVE) - repay - tax
        for l in loans:
            l[0] -= l[1] - l[0]*RATE; l[2] -= 1
        loans[:] = [l for l in loans if l[2] > 0]
        wage = 0.0
        if shops >= 2 and free > 0:
            wage = free*0.5; free -= wage
        cash += free + contribution; wages_total += wage
        need = price*(1-debt_share) + BUY_COSTS
        while cash >= need:
            cash -= need; buy()
        rows.append((y, shops, round(wage), round(cash)))
    print(f"\n{label}: takings ${takings:,}, price ${price:,}, debt {int(debt_share*100)}%")
    print(f"  shop profit before reserve ${p:,.0f}; after reserve ${p-RESERVE:,.0f}; price = {price/(p-RESERVE):.1f}x")
    print(f"  your cash in at start ${start_cash:,.0f}; added from outside income each year ${contribution:,}")
    print("  year shops wage cash_toward_next")
    for r in rows: print("  %4d %5d %7s %9s" % (r[0], r[1], f"{r[2]:,}", f"{r[3]:,}"))
    print(f"  total wages over {horizon} years ${wages_total:,.0f}")

if __name__ == "__main__":
    for t in (150_000, 200_000, 250_000):
        run(t, 350_000, 0.7, label="Asking price, 70% loan")
    run(200_000, 295_000, 0.7, label="Negotiated to comparable sale, 70% loan")
    run(200_000, 295_000, 0.0, label="Negotiated, no loan")
    run(200_000, 295_000, 0.85, label="Negotiated, 70% loan + 15% seller finance (same terms)")
    # Outside income added each year toward the next purchase
    for c in (40_000, 60_000, 80_000, 100_000):
        run(200_000, 295_000, 0.7, label="Negotiated, 70% loan, outside income", contribution=c)
    run(150_000, 295_000, 0.7, label="Weak shop, outside income", contribution=80_000)
    run(250_000, 350_000, 0.7, label="Strong shop, outside income", contribution=80_000)
