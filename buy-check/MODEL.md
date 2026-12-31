# Reselling: the $1,000 a week model

Buy proven sellers from anywhere in Australia, delivered to the door,
for half of what they sell for after fees. Once a week: photograph the
lot, list the lot, pack what sold, courier collects. Finding and pricing
are automatic (`AUTOMATION.md`).

## Status: a design, not a result

Nothing below has been run with real money. The fastest check is
`/backtest`: Aaron pastes eBay's own 90-day sold history for the watched
searches and the supply ceiling comes out the same day. The slower one
needs none of his time: turn on the market watch
(`AUTOMATION.md` setup steps 1 to 3), wait three weeks, then
`python3 buy-check/market.py supply`. It counts how many buys a week the
market actually offered at these rules' prices, split by price band.
That number replaces the 14 in this plan, and the float and profit
scale with it.

Tested and sourced: the verdict arithmetic, eBay's fee and free
allowance, the GST credit on second-hand stock, Sendle door pickup, and
reading the auction sites. Assumed, in order of how much rides on them:

1. **Supply.** That 14 strong sellers a week can be bought delivered at
   half their after-fee price. No evidence yet. On eBay itself, auctions
   with bids usually close near market price, so expect most finds to be
   mispriced Buy It Now listings and bundles. The 9 and 5 in the sourcing
   table are placeholders.
2. **Sale price and speed.** That 12 of 14 sell at the median within
   about four weeks. A 5-business-day handling time will slow that by an
   unknown amount, and price drops will pull the average below median.
3. **Duds.** 2 in 14, for used goods bought unseen by post.
4. **The sold data.** Built from last-hour auction prices and vanished
   listings; an estimate, not eBay's own sold figures, and the collector
   has not yet run against the real API.
5. **Time.** 2.5 hours leaves out buyer messages, returns and BAS.
   Allow 4.
6. **The 3-day police hold** is a reading of an old summary of the Act.

Profit figures are before income tax.

## The machine

| | Each week |
|---|---|
| Buy | 14 items delivered, about $108 each landed, about $1,500 |
| Sell | 12 at about $250; the other 2 are duds cleared at half cost |
| Per sale | $250, less eBay fee $33.50, cost $108, GST after credits $10, packing $3.50 = **$95** |
| Profit | 12 x $95 = $1,140, less $108 lost on duds = **$1,032** |
| Float | $10,000 cap; about $8,300 in use at steady state |
| Stock on hand | about 75 items, all postable |
| Aaron's time | about 2.5 hours |

Only postable goods. Nothing is collected and nothing is handed over.
Every item must show strong demand (sell-through 50% or better), which
is what makes a 50% cost share safe: `rules.json` allows half of the
after-fee price for strong sellers and a third for moderate ones, with
a $60 profit floor. Fees are counted at 13.4% on every sale because at
this volume eBay's free allowance is gone in two months.

## Where the 14 a week come from

| Source | Found by | Buys a week |
|---|---|---|
| eBay, Australia-wide: auctions ending low, underpriced Buy It Now, bundles | `market.py deals`, daily, postage counted | 9 |
| Grays, Allbids, Lloyds: lots with delivery | `/source` reads catalogues each morning | 5 |

Bundles are the best margin: a job lot of lenses, tool skins or Lego
bought as one parcel and sold as separate listings.

## Aaron's week

- **Each morning, 5 minutes.** `/source` sends up to ten lines, each
  with the most to pay and a link. Tap, bid or buy, done. Claude never
  buys.
- **Batch day, about 2 hours, once a week.**
  1. Open the week's parcels and test each item (55 minutes for 14).
  2. Photograph them all and send the photos with `/batch`. Claude
     matches each to its purchase, prices it and lists it.
  3. `/batch` also prints the pack list: what sold this week and where
     it goes. Pack them (50 minutes for 12), reusing inbound boxes.
  4. Book the courier from the eBay labels page. Sendle collects from
     the door at no extra cost; no post office.

Weekly dispatch means every listing carries a handling time of 5
business days. Check that option exists in the eBay account's shipping
settings; if the longest offered is shorter, add a second 20-minute
pack-and-collect midweek.

## Selling rules

- List at the price the check used. Buyer pays postage.
- Price drops by age from purchase: 21 days, 15%. 42 days, 30%. 60
  days, clear at any price. `/batch` applies these each week.
- Faults found on batch day: list as faulty at half price the same day.
  That is the dud allowance; do not hold them.

## The scorecard

"How was the week" gives three lines, each with one fix:

- **Profit under $1,000.** It is always one of the next two.
- **Bought under 14.** Widen `watch.txt` (more searches means more
  deals found); do not loosen the rules.
- **Stock over $10,000.** Stop buying, apply the drops, resume under
  the cap.

After ten finished buys, "how are the buys going" shows what sold under
its predicted price and what sat. Change `rules.json` from that, one
number at a time.

## Ramp

| Weeks | Do | Cash out |
|---|---|---|
| 1 to 2 | Paperwork and the setup in `AUTOMATION.md`. The market watch needs 14 days before it prices anything. | nil |
| 3 to 5 | 7 buys a week. First sales land in week 5. | $750 a week |
| 6 on | 14 buys a week, funded mostly by sales. | $1,500 a week |

Cash in the business peaks near $8,000 around week 8. The $1,000 week
arrives between weeks 10 and 12.

## Paperwork, once

- **ABN** as a sole trader, a separate bank account, and **GST
  registration from the start**: takings run near $160,000 a year.
  Registered dealers claim one-eleventh of what they pay for
  second-hand stock, even from private sellers, so GST costs about $10
  a sale, not $23. Purchases over $300 use the tax office's global
  accounting method.
- **SA Police second-hand dealer notification** (form PD173), a month
  before trading. The Act's summary says goods are held 10 days before
  sale, or 3 days when the buyer's full details are recorded. eBay
  records every buyer's name and address, so `rules.json` uses 3 days.
  Confirm that reading with SA Police when filing.
- **Purchase records.** eBay and the auction houses keep the seller,
  date and price of every buy, which is the record police and the tax
  office want. Nothing personal goes in this public repo.

## Sources

- eBay fees and free-selling cap: https://www.ebay.com.au/sellercentre/news-offers/new-chapter-for-ebayau
- Sendle pickup through eBay labels: https://ebay.com.au/sellercentre/sendle
- Sale speed by price band: https://flowlister.com/ebay-sell-through-report-october-2026/
- SA dealer rules: https://lawhandbook.sa.gov.au/ch10s04s07s04.php
- GST on second-hand goods: https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/in-detail/rules-for-specific-transactions/gst-and-second-hand-goods
