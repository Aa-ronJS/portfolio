# buy-check

Stops Aaron buying stock that will not sell. `/buy-check` with a photo
of an item gives BUY, OFFER or SKIP and a top price, from what the item
actually sold for on eBay, not what people are asking.

## How it runs

1. Photo of the item. Claude names it and returns two eBay links: sold
   listings and listings still for sale.
2. Screenshot both, send them. Claude reads the numbers and
   `verdict.py` does the arithmetic and logs the check in `ledger.csv`.
3. Later: "bought 12 for 20", "12 sold for 105", "how are the buys
   going". The ledger is how the rules get corrected.

The screenshots are the only route to sold data. eBay blocks automated
requests to its site (tested from here: 403), and its sold-items API is
for approved partners only. Do not try to get around either.

`MODEL.md` is the business this tool serves: 14 delivered buys a week
for $1,000 a week profit on a $10,000 float, one batch session a week
(`/batch`). `verdict.py bolo` prints the buy list
(items already cleared, with top prices) and `verdict.py week` scores
the last seven days against the targets at the bottom of `rules.json`.

## The rules (`rules.json`)

| Setting | Now | Meaning |
|---|---|---|
| `min_sold` | 5 | Fewer sold than this in 90 days: skip, the price means nothing |
| `min_sell_through` | 20 | Sold divided by still-for-sale, percent. Under this: skip |
| `strong_sell_through` | 50 | At or over this is strong demand: price off the median. Under it, off the cheapest quarter |
| `min_profit` | 60 | Dollars it must clear |
| `strong_cost_share` | 0.5 | Strong sellers: pay up to half the after-fee price, delivered |
| `max_cost_share` | 0.34 | Moderate sellers: a third |
| `fee_rate` | 0.134 | eBay's fee once past the $25,000 free allowance |
| `hold_days` | 3 | Days from purchase before listing (SA dealer rule) |
| `bulky_needs_strong` | true | Pickup-only items need strong demand |

The top price is the lower of (after-fee price minus `min_profit`) and
(after-fee price times the cost share), less postage to get it here. An
auction premium comes off the bid.

These thresholds are reseller rules of thumb, not measured on Aaron's
own sales. `python3 buy-check/verdict.py review` shows what sold short
of its predicted price, what has sat for 60 days and what was bought
against the verdict. Do not change a threshold until review has ten
finished buys behind it.

## Tests

`python3 -m unittest buy-check/test_verdict.py`
