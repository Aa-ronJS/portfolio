"""Snowball: buy a shop with a loan, throw outside income plus every shop's spare
cash at the loan, and buy the next shop once the loan is cleared and the deposit
is saved. Run: python3 laundromat_snowball_model.py"""
RENT = 669*52
TAX, RATE = 0.25, 0.085
RESERVE, BUY_COSTS, DEPOSIT = 10_000, 25_000, 0.30

def profit(t): return t-(RENT+t*0.20+12_500+9_000+3_000+4_000+3_000)

def run(takings, price, add, target=5, pay_off_first=True):
    p = profit(takings); r = RATE/12
    shops, bal, cash, m, log = 1, price*(1-DEPOSIT), 0.0, 0, [(0,1)]
    need = price*DEPOSIT + BUY_COSTS
    cleared = None
    while m < 360:
        m += 1
        interest = bal*r
        tax = max(0, shops*p/12 - interest)*TAX
        cash += shops*(p-RESERVE)/12 - tax + add/12 - interest
        if bal > 0:
            pay = min(bal, max(0, cash)); bal -= pay; cash -= pay
        if shops < target and cash >= need and (bal <= 0 or not pay_off_first):
            cash -= need; bal += price*(1-DEPOSIT); shops += 1; log.append((m, shops))
        if shops == target and bal <= 0:
            cleared = m; break
    income = shops*((p-RESERVE) - p*TAX)
    return log, cleared, income

if __name__ == "__main__":
    for t, price in ((200_000, 295_000), (150_000, 200_000), (250_000, 350_000)):
        for add in (60_000, 80_000, 100_000):
            for pof in (True, False):
                log, cleared, inc = run(t, price, add, pay_off_first=pof)
                buys = ", ".join(f"#{s} at {mo/12:.1f}y" for mo, s in log[1:])
                print(f"takings {t:,} price {price:,} add {add:,} {'pay off first' if pof else 'buy as soon as deposit saved'}: {buys}; "
                      f"all five debt-free at {cleared/12:.1f}y; then ${inc:,.0f}/yr after tax and reserves")
