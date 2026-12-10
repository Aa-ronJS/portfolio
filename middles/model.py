"""Price a middle: how often it hits, and what it is worth.

A spread middle is two bets on the same game:
  bet 1: home team at handicap h1 (wins if home margin + h1 > 0), odds o1
  bet 2: away team at handicap h2 (wins if home margin - h2 < 0), odds o2
Both win when -h1 < home margin < h2. A margin landing exactly on a line pushes
(stake back) on that leg.

Hit rate comes from history: take every past AFL game's miss (actual margin minus
predicted margin), add it to today's fair line, and count how many land in the window.
2020 is left out because quarters were shortened that year.
"""
import csv
from pathlib import Path

DATA = Path(__file__).parent / "data" / "afl_residuals.csv"


def load_residuals(path=DATA, skip_years=(2020,)):
    with open(path) as f:
        return [float(r["actual_home_margin"]) - float(r["predicted_home_margin"])
                for r in csv.DictReader(f) if int(r["year"]) not in skip_years]


def equal_stakes(o1, o2, total=100.0):
    """Split `total` so both legs return the same amount when they win alone."""
    s1 = total * o2 / (o1 + o2)
    return s1, total - s1


def _leg(margin_edge, stake, odds):
    """Profit on one leg. margin_edge > 0 wins, == 0 pushes, < 0 loses."""
    if margin_edge > 0:
        return stake * (odds - 1)
    if margin_edge == 0:
        return 0.0
    return -stake


def breakeven(o1, o2):
    """Hit rate a middle needs to break even with equalised stakes, ignoring pushes."""
    s1, s2 = equal_stakes(o1, o2, 1.0)
    miss = s1 * o1 - 1.0          # profit when exactly one leg wins (usually negative)
    hit = s1 * o1 + s2 * o2 - 1.0  # profit when both win
    if miss >= 0:
        return 0.0
    return -miss / (hit - miss)


def price_spread_middle(h1, o1, h2, o2, fair_home_margin=None, residuals=None, total=100.0):
    """Return hit rate, break-even rate and expected profit per `total` staked.

    fair_home_margin: your best estimate of the true expected home margin. Defaults
    to the midpoint of the two lines, which is the neutral assumption.
    """
    lo, hi = -h1, h2
    if hi <= lo:
        raise ValueError("not a middle: the lines do not overlap")
    if fair_home_margin is None:
        fair_home_margin = (lo + hi) / 2.0
    if residuals is None:
        residuals = load_residuals()
    s1, s2 = equal_stakes(o1, o2, total)
    hits = pushes = 0
    ev = 0.0
    for r in residuals:
        m = round(fair_home_margin + r)
        p = _leg(m - lo, s1, o1) + _leg(hi - m, s2, o2)
        ev += p
        if lo < m < hi:
            hits += 1
        elif m == lo or m == hi:
            pushes += 1
    n = len(residuals)
    return {
        "window": (lo, hi),
        "fair_home_margin": fair_home_margin,
        "stakes": (round(s1, 2), round(s2, 2)),
        "hit_rate": hits / n,
        "push_rate": pushes / n,
        "breakeven": breakeven(o1, o2),
        "ev": ev / n,
        "ev_pct": ev / n / total * 100,
        "profit_if_hit": s1 * (o1 - 1) + s2 * (o2 - 1),
        "profit_if_miss": min(s1 * o1, s2 * o2) - total,
        "sample": n,
    }


if __name__ == "__main__":
    import sys
    a = [float(x) for x in sys.argv[1:]]
    if len(a) < 4:
        sys.exit("usage: python3 model.py HOME_HANDICAP HOME_ODDS AWAY_HANDICAP AWAY_ODDS [FAIR_HOME_MARGIN]\n"
                 "e.g.   python3 model.py -9.5 1.90 15.5 1.90")
    r = price_spread_middle(a[0], a[1], a[2], a[3], a[4] if len(a) > 4 else None)
    print(f"Window: home wins by more than {r['window'][0]:g} and less than {r['window'][1]:g}")
    print(f"Stakes per $100: ${r['stakes'][0]} home, ${r['stakes'][1]} away")
    print(f"Hit: +${r['profit_if_hit']:.2f}   Miss: ${r['profit_if_miss']:.2f}")
    print(f"Needs to hit {r['breakeven']*100:.1f}% of the time; history says {r['hit_rate']*100:.1f}% "
          f"(plus {r['push_rate']*100:.1f}% landing on a line), from {r['sample']} games")
    print(f"Expected profit: ${r['ev']:.2f} per $100 staked ({r['ev_pct']:+.1f}%)")
