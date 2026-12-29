---
description: Photo of an item you might buy to resell -> BUY / OFFER / SKIP with a top price
---

Aaron is standing in front of something he might buy to resell. Tell him
whether to buy it and the most to pay. He is on his phone and wants one
line, fast. Read `buy-check/README.md` once if you have not this session.

Input: $ARGUMENTS plus any attached photos. A photo is either **the
item** or **an eBay screenshot**. An asking price may be typed ("$20").

**Automatic numbers first.** Once the item is identified, run
`python3 buy-check/market.py numbers "<query>"`. If it prints arguments,
go straight to the `verdict.py check` call in step 2 with them: no links,
no screenshots. If it says NOT WATCHED, append the query to
`buy-check/watch.txt` (commit and push) and carry on with step 1.

**Step 1: item photo -> two links.** Identify brand, model, variant and
condition as exactly as the photo allows. If the model cannot be read,
ask for one more photo of the label or underside; do not guess a model.
Build the tightest eBay search that would find this exact thing, then
reply with only:

- what you think it is, in one line
- Sold: `https://www.ebay.com.au/sch/i.html?_nkw=<query>&LH_Sold=1&LH_Complete=1`
- For sale: `https://www.ebay.com.au/sch/i.html?_nkw=<query>`
- "Screenshot the top of each and send both."

URL-encode the query. Add `&LH_ItemCondition=3000` to both for a used
item. Do not fetch eBay yourself: it refuses automated requests, and a
web search is not sold data. Never give a verdict from memory or from
asking prices.

**Step 2: screenshots -> verdict.** Read off the sold screenshot the
total results count and each visible sold price (item plus postage).
Drop listings that are plainly a different thing: parts only, a bundle,
a different model, a different condition. Read the results count off the
for-sale screenshot. A Seller Hub Product Research screenshot works too:
take its sold count, average sold price and sell-through. Then run:

```
python3 buy-check/verdict.py check --item "<what it is>" --query "<query>" \
  --sold <p1,p2,...> --sold-count <N> --active-count <M> [--ask <price>] \
  [--bulky] [--premium <auction %>] [--post-cost <$>]
```

(`--typical <avg> --sell-through <pct>` in place of `--sold` and
`--active-count` for Product Research.) Use `--bulky` for anything that
cannot go in the post. Reply with the script's verdict line and the
check number, nothing more unless a comp looked doubtful, in which case
say which and why in one sentence. Do not soften a SKIP and do not
second-guess the number; if the rules are wrong, that is what `review`
is for.

**Buy list first.** Before step 1, run `python3 buy-check/verdict.py
bolo`. If the item is on it, reply with its top price and stop: no
screenshots needed. "What's on the buy list" prints the list.

**Afterwards.** "How was the week" -> `verdict.py week`; give him the
three lines and the price drops, and the one fix from
`buy-check/MODEL.md` for any line that is off. "Bought 12 for 20" -> `verdict.py bought 12 20`. "12
sold for 105" -> `verdict.py sold 12 105`. "How are the buys going" ->
`verdict.py review`, and only suggest changing `buy-check/rules.json`
when review says there are enough finished buys.

After any command that writes the ledger, commit `buy-check/ledger.csv`
and push, or the record is lost when the session ends.
