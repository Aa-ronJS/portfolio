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
   eBay listings already at or under their top price.
3. **Auctions.** For each entry in `buy-check/sources.json`, read the
   page with `node buy-check/page_text.js <url>` and follow its links to
   current South Australian lots. For Grays, search each buy-list item.
   Keep lots that are a buy-list item, or plainly a $100 to $400
   second-hand item in a watched category, closing within 7 days, that
   Aaron can collect in Adelaide.
4. **Gumtree and Marketplace.** Follow `mail_alerts` in sources.json:
   read the last 24 hours of alert emails in Outlook (read only).
5. **Price each find.** On the buy list: use its top price. Otherwise
   `python3 buy-check/market.py numbers "<search>"`; if it prints
   arguments, run `verdict.py check` with them (add `--premium` for an
   auction, `--bulky` if it cannot be posted, `--ask` for a fixed
   price). If it says NOT WATCHED, append the search to
   `buy-check/watch.txt` and leave the find off today's list. Never
   price from memory, and never fetch eBay, Gumtree or Facebook pages.
6. **Reply** with at most ten, best margin first, one line each:
   `Bid to $85 - Makita DHP481 kit - Evans Clarke, closes Thu 7pm - <link>`
   or `Offer $40 (asking $60) - ... - Gumtree - <link>` with a
   ready-to-send message under any private-sale line. Then one line:
   how many buys this makes against the week's 14.
7. Commit and push `buy-check/watch.txt` and `buy-check/ledger.csv` if
   they changed.

Do not bid, buy, or message a seller yourself. Aaron places every bid.
