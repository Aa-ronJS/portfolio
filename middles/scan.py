"""Find middles in an odds feed.

Reads The Odds API v4 "odds" JSON (markets spreads and totals, decimal odds) from a
file, or fetches it live when ODDS_API_KEY is set. Lists every pair of bookmakers
whose lines overlap, best expected value first. AFL spreads get a modelled hit rate;
everything else shows the break-even rate only.

  python3 scan.py saved_odds.json
  ODDS_API_KEY=... python3 scan.py --live aussierules_afl
"""
import json, os, sys, urllib.request
from model import breakeven, equal_stakes, load_residuals, price_spread_middle

FEED = "https://api.the-odds-api.com/v4/sports/{sport}/odds?regions=au&markets=spreads,totals&oddsFormat=decimal&apiKey={key}"


def fetch(sport):
    key = os.environ.get("ODDS_API_KEY")
    if not key:
        sys.exit("Set ODDS_API_KEY to fetch live odds, or pass a saved JSON file.")
    with urllib.request.urlopen(FEED.format(sport=sport, key=key), timeout=60) as r:
        return json.load(r)


def _quotes(event, market_key):
    """Yield (bookmaker, outcome name, point, price) for one market of one event."""
    for b in event.get("bookmakers", []):
        for m in b.get("markets", []):
            if m.get("key") != market_key:
                continue
            for o in m.get("outcomes", []):
                try:
                    yield b["title"], o["name"], float(o["point"]), float(o["price"])
                except (KeyError, TypeError, ValueError):
                    continue  # a broken quote is skipped, never guessed at


def find_middles(events, residuals=None, min_window=0.5):
    out = []
    for ev in events:
        home, away = ev.get("home_team"), ev.get("away_team")
        is_afl = ev.get("sport_key") == "aussierules_afl"
        base = {"game": f"{home} v {away}", "start": ev.get("commence_time")}

        sq = list(_quotes(ev, "spreads"))
        for b1, n1, h1, o1 in sq:
            if n1 != home:
                continue
            for b2, n2, h2, o2 in sq:
                if n2 != away or b1 == b2 or h2 - (-h1) < min_window:
                    continue
                row = dict(base, market="spread", width=h2 + h1,
                           leg1=f"{home} {h1:+g} @ {o1} ({b1})", leg2=f"{away} {h2:+g} @ {o2} ({b2})",
                           odds=(o1, o2), breakeven=breakeven(o1, o2), hit_rate=None, ev_pct=None)
                if is_afl:
                    if residuals is None:
                        residuals = load_residuals()
                    p = price_spread_middle(h1, o1, h2, o2, residuals=residuals)
                    row.update(hit_rate=p["hit_rate"], ev_pct=p["ev_pct"])
                out.append(row)

        tq = list(_quotes(ev, "totals"))
        for b1, n1, p1, o1 in tq:
            if n1 != "Over":
                continue
            for b2, n2, p2, o2 in tq:
                if n2 != "Under" or b1 == b2 or p2 - p1 < min_window:
                    continue
                out.append(dict(base, market="total", width=p2 - p1,
                                leg1=f"Over {p1:g} @ {o1} ({b1})", leg2=f"Under {p2:g} @ {o2} ({b2})",
                                odds=(o1, o2), breakeven=breakeven(o1, o2), hit_rate=None, ev_pct=None))
    out.sort(key=lambda r: (r["ev_pct"] is None, -(r["ev_pct"] or 0), r["breakeven"]))
    return out


def show(rows):
    if not rows:
        print("No middles in this feed.")
    for r in rows:
        print(f"{r['game']}  [{r['market']}, {r['width']:g} wide]  {r['start'] or ''}")
        print(f"  {r['leg1']}\n  {r['leg2']}")
        s1, s2 = equal_stakes(*r['odds'])
        line = f"  stakes per $100: ${s1:.2f} / ${s2:.2f}   needs {r['breakeven']*100:.1f}%"
        if r["hit_rate"] is not None:
            line += f"   history {r['hit_rate']*100:.1f}%   expected {r['ev_pct']:+.1f}%"
        else:
            line += "   (no hit-rate model for this market yet)"
        print(line)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    events = fetch(a[1]) if a[0] == "--live" else json.load(open(a[0]))
    show(find_middles(events))
