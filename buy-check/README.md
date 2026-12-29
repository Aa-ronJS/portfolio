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

`MODEL.md` is the business this tool serves: 14 buys a week for $1,000
a week profit on a $5,000 float. `verdict.py bolo` prints the buy list
(items already cleared, with top prices) and `verdict.py week` scores
the last seven days against the targets at the bottom of `rules.json`.

## The rules (`rules.json`)

| Setting | Now | Meaning |
|---|---|---|
| `min_sold` | 5 | Fewer sold than this in 90 days: skip, the price means nothing |
| `min_sell_through` | 20 | Sold divided by still-for-sale, percent. Under this: skip |
| `strong_sell_through` | 50 | At or over this, price off the median sold price. Under it, off the cheapest quarter |
| `min_profit` | 30 | Dollars it must clear, or it is not worth the hour |
| `max_cost_share` | 0.34 | Never pay more than about a third of what it will sell for |
| `fee_rate` | 0.0 | eBay is free for private sellers up to $25,000 a year. Set 0.134 if that changes |
| `bulky_needs_strong` | true | Pickup-only items need strong demand |

The top price is the lower of (sale price minus `min_profit`) and (sale
price times `max_cost_share`). An auction premium comes off the bid.

These thresholds are reseller rules of thumb, not measured on Aaron's
own sales. `python3 buy-check/verdict.py review` shows what sold short
of its predicted price, what has sat for 60 days and what was bought
against the verdict. Do not change a threshold until review has ten
finished buys behind it.

## Tests

`python3 -m unittest buy-check/test_verdict.py`
