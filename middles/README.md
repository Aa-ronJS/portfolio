# middles

Finds and prices middle bets. Separate from everything else in this repo.

A middle is two opposite bets at two bookmakers whose lines overlap. Most of the
time one wins and one loses for a small loss; when the result lands between the
lines both win. It is only worth taking when the real hit rate beats the
break-even rate. This folder works out both.

- `model.py`: prices one AFL spread middle from nine seasons of results.
  `python3 model.py -9.5 1.90 15.5 1.90` (home handicap, home odds, away handicap, away odds,
  and optionally your own fair home margin).
- `scan.py`: lists every middle in an odds feed, best first.
  `python3 scan.py saved_odds.json`, or `ODDS_API_KEY=... python3 scan.py --live aussierules_afl`.
- `fetch_afl.py`: refreshes `data/afl_residuals.csv` from the public Squiggle API.
- `python3 -m unittest tests/test_middles.py`

## What the model does and doesn't know

- Hit rates are AFL spreads only. Totals and other sports show break-even only.
- The fair line defaults to the midpoint of the two lines. If one bookmaker is
  simply wrong, the true line sits nearer the other and the hit rate is lower
  than shown. Pass the sharp line (the exchange price) as the fair margin when you have it.
- The history uses Squiggle's aggregate model prediction in place of the
  bookmakers' closing line. The spread of misses is about 33 points; against
  real closing lines it is likely a little different.
- 2020 is excluded (shortened quarters).
- Feeds lag. Confirm both prices on the bookmakers' apps before staking.
- Never commit a betting ledger or an API key here: the repository is public.
