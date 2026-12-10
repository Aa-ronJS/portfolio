"""Download AFL results and pre-game predicted margins from the public Squiggle API
and write data/afl_residuals.csv (actual home margin minus predicted home margin).

The predicted margin is Squiggle's "Aggregate" of public models. It stands in for
the bookmakers' closing line, which it tracks closely but is not identical to.
"""
import csv, json, sys, time, urllib.request
from pathlib import Path

API = "https://api.squiggle.com.au/"
UA = "margin-model-script"
OUT = Path(__file__).parent / "data" / "afl_residuals.csv"


def get(query):
    req = urllib.request.Request(API + "?q=" + query, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main(first, last):
    rows = []
    for year in range(first, last + 1):
        games = {g["id"]: g for g in get(f"games;year={year}")["games"] if g.get("complete") == 100}
        tips = get(f"tips;year={year};source=8")["tips"]
        n = 0
        for t in tips:
            g = games.get(t["gameid"])
            if not g or t.get("hmargin") in (None, ""):
                continue
            actual = g["hscore"] - g["ascore"]
            pred = float(t["hmargin"])
            rows.append((year, g["id"], g["hteam"], g["ateam"], pred, actual, g["hscore"] + g["ascore"]))
            n += 1
        print(year, n, "games", file=sys.stderr)
        time.sleep(1)
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "game_id", "home", "away", "predicted_home_margin", "actual_home_margin", "total_points"])
        w.writerows(rows)
    print("wrote", len(rows), "rows to", OUT, file=sys.stderr)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[0]) if a else 2018, int(a[1]) if len(a) > 1 else 2026)
