---
description: Morning scan - find things worth buying today and say exactly what to bid or offer
---

Find Aaron's buys for today without him searching anything. He reads the
result on his phone; it must be a short list he can act on by tapping.
Read `buy-check/AUTOMATION.md` once if you have not this session.

1. `git pull` so the market data and ledger are current. Run
   `python3 buy-check/verdict.py bolo` (the buy list with top prices)
   and `python3 buy-check/verdict.py week` (is stock over the cap? if
   so, say so first and list nothing but price drops).
2. **eBay.** Read `buy-check/market/deals.json` if it is from today:
   `buy_now` are listings at or under top price right now; `bid` are
   auctions closing within a day, each with the most to bid. Never list
   an auction with days left as a deal.
3. **Auctions.** For each entry in `buy-check/sources.json`, read the
   page with `node buy-check/page_text.js <url>` and follow its links to
   current lots anywhere in Australia. Skip sources marked
   `pickup_only`. Keep lots that are a buy-list item, or plainly a $150
   to $500 postable second-hand item in a watched category, closing
   within 7 days, that the seller will deliver. Note the delivery charge.
4. **Gumtree and Marketplace (optional).** Follow `mail_alerts` in
   sources.json if alert emails exist; posted items only.
5. **Price each find.** On the buy list: use its top price. Otherwise
   `python3 buy-check/market.py numbers "<search>"`; if it prints
   arguments, run `verdict.py check` with them (add `--premium` for an
   auction, `--ship-in` for the delivery charge, `--ask` for a fixed
   price). Anything that cannot be posted is left out. If it says NOT WATCHED, append the search to
   `buy-check/watch.txt` and leave the find off today's list. Never
   price from memory, and never fetch eBay, Gumtree or Facebook pages.
6. **Reply** with at most ten, best margin first, one line each:
   `Bid to $85 - Makita DHP481 kit - Grays, closes Thu 7pm - <link>`
   or `Buy now $70 + $12 post - ... - eBay - <link>`. Then one line:
   how many buys this makes against the week's 14.
7. Commit and push `buy-check/watch.txt` and `buy-check/ledger.csv` if
   they changed.

Do not bid, buy, or message a seller yourself. Aaron places every bid.
