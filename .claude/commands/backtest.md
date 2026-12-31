---
description: Sold history pasted from eBay Product Research -> how many buys a week really existed, today
---

Aaron has pasted text or screenshots from eBay Seller Hub Product
Research (links in `buy-check/research-links.md`), one page per search.
Turn them into the supply answer without waiting for the market watch.

1. For each pasted page, append to `buy-check/history.txt`:
   `== <search> | sold <total sold> | sell-through <percent>` then one
   line per sold listing shown, `<avg sold price> + <avg postage>`.
   Skip rows that are plainly a different item, parts only or a bundle.
   Copy numbers exactly; never fill a gap from memory. If a page has no
   sell-through figure, leave that part off and say which search.
2. `python3 buy-check/market.py backtest`
3. Report the ceiling line and the two win-rate lines, the five best
   searches, and how many searches never went cheap enough. Say plainly
   that the ceiling counts sales someone else won.
4. Commit and push `buy-check/history.txt`.
