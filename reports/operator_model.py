"""Buy a business on seller terms, work in it or not, pay it off, hand it to a manager.

Worked on the advertised figures of one listed freight business. Every input is an
estimate; change them at the top. Months count from handover.
"""

PRICE = 800_000          # price a working owner could offer
DEPOSIT = 0.10
RATE = 0.07              # interest on the seller's loan
TERM = 84                # months the seller's loan is written for
PROFIT = 270_000         # advertised profit a year, before any owner or manager wage
CAPEX = 30_000           # replacing equipment, a year
MANAGER = 110_000        # manager plus backfill, a year, with super
SELLER_WAGE = 8_000      # a month while the seller stays on
TAX = 0.25
DIP = 0.90               # sales dip in the first six months


def run(work_in_it, wage, gains, outside, label):
    """wage: owner's yearly wage incl. super while working in it.
    gains: yearly profit added by the improvements once complete (month 12).
    outside: yearly cash from other income put toward the loan."""
    bal = PRICE * (1 - DEPOSIT)
    r = RATE / 12
    need = bal * r / (1 - (1 + r) ** -TERM)
    mgr_from = 10 if work_in_it else 4
    seller_months = 3 if work_in_it else 6
    short = 0.0
    at12 = None
    m = 0
    while bal > 0 and m < 240:
        m += 1
        base = PROFIT / 12 * (DIP if m <= 6 else 1)
        g = gains / 12 * min(max((m - 2) / 10, 0), 1)
        cost = CAPEX / 12
        if m >= mgr_from:
            cost += MANAGER / 12
        if m <= seller_months:
            cost += SELLER_WAGE
        if work_in_it and m <= 12:
            cost += wage / 12
        op = base + g - cost
        interest = bal * r
        tax = max(op - interest, 0) * TAX
        free = op - interest - tax + outside / 12
        if free < need - interest:
            short += (need - interest) - free
            free = need - interest
        bal -= free
        if m == 12:
            at12 = bal
    after = (PROFIT + gains - MANAGER - CAPEX) * (1 - TAX)
    yrs = m / 12
    print(f"{label:58s} owed at 12m ${at12:>9,.0f} | paid off {yrs:4.1f} yrs | "
          f"then ${after:>8,.0f}/yr | top-ups ${short:>8,.0f}")


print(f"Price ${PRICE:,}, deposit ${PRICE*DEPOSIT:,.0f}, seller loan ${PRICE*(1-DEPOSIT):,.0f}\n")
print("You work in it for 12 months, then a manager")
for wage in (110_000, 60_000, 0):
    for gains in (0, 55_000, 110_000):
        for outside in (0, 60_000):
            run(True, wage, gains, outside,
                f" wage ${wage/1000:.0f}k, gains ${gains/1000:.0f}k, outside ${outside/1000:.0f}k")
print("\nYou keep your job; manager from month 4")
for gains in (0, 55_000, 110_000):
    for outside in (0, 60_000, 120_000):
        run(False, 0, gains, outside,
            f" gains ${gains/1000:.0f}k, outside ${outside/1000:.0f}k")
