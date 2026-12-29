# Reselling: the $1,000 a week model

Buy second-hand goods that have already proven they sell, at a third of
what they sell for, and turn them inside six weeks. `/buy-check` decides
every purchase; the weekly scorecard keeps the numbers honest.

## The machine

| | Each week |
|---|---|
| Buy | 14 items, about $45 each, $630 total |
| Sell | 12 at about $150; the other 2 are duds cleared at half cost |
| Takings | about $1,845 |
| Costs per sale | $15 (GST after credits $9.55, eBay fees about $2, packing and fuel about $3.50) |
| Profit | 12 x $90 = $1,080, less $45 lost on duds = **$1,035** |
| Float | $5,000 cap; about $3,800 in use at steady state |
| Stock on hand | about 85 items |
| Time | about 7 hours, all of it hands-on (see below) |

Why $150: listings priced $100 to $250 sell fastest (a third gone inside
30 days in one 2026 study of 36,000 eBay listings, against under 10% for
items under $15). Below $100 the handling time eats the profit; above
$250 the float and the wait both grow.

## What to buy

Only things `/buy-check` passes. Look where $100 to $250 second-hand
prices are normal and the item can be tested on the spot:

- Cordless tools and batteries (Makita, Milwaukee, DeWalt)
- Hi-fi: amplifiers, turntables, speakers
- Cameras and lenses
- Lego sets, complete or near it
- Bench appliances: KitchenAid, Thermomix, espresso machines, Dyson
- Consoles and handhelds
- Camping and outdoor: fridges, quality eskies, Webers
- Named or mid-century furniture (pickup only, so it needs strong demand)

**The buy list is the engine.** Every item that passes a check goes on
the list for 45 days with its top price ("what's on the buy list").
Anything on it is bought on sight with no second check. The list builds
itself: `watch.txt` holds the searches, the hourly job collects their
sales, and every Sunday each search is re-scored.

## Where the 14 a week come from

| Source | Found by | Buys a week |
|---|---|---|
| Adelaide auction houses and Grays | `/source` reads the catalogues every morning | 6 |
| Gumtree and Marketplace | Saved-search alert emails, read by `/source` | 6 |
| eBay listings under their top price | `market.py deals`, daily | 2 |

At auction the buyer's premium is already taken off the bid `/source`
gives. Adelaide councils collect hard rubbish by booking, so there are
no suburb-wide piles to work.

## Selling

1. Hold every item 10 days from purchase (the South Australian dealer
   rule, below). Use the time to clean, test and photograph.
2. On day 10 list on eBay, Marketplace and Gumtree together at the price
   the check used. Postable goods lead on eBay; bulky goods sell locally.
3. Price drops by age from purchase: 21 days, drop 15%. 42 days, drop
   30%. 60 days, clear it that week at any price. Nothing is kept past
   60 days. This rule is what holds the float at $5,000.

## The week

Finding, checking and pricing are automatic (`AUTOMATION.md`). What is
left needs hands:

- **Each morning, 5 minutes.** Read the `/source` list. Place the bids
  and send the offers it wrote.
- **Two pickup runs, 3 hours.** Auction collections and private sales,
  batched by suburb.
- **One bench session, 2 hours.** Test, clean, photograph. The photo
  lists it on all three sites.
- **Postage and handovers, 1.5 hours.** One post office drop; pickups
  from one fixed evening window.
- **Sunday, 10 minutes.** "How was the week", apply the price drops.

Garage sales and op shops are no longer in the plan: they are the
slowest hours per buy. The 14 a week come from auctions (6), Gumtree
and Marketplace alerts (6) and eBay listings under their top price (2).

## The scorecard

`python3 buy-check/verdict.py week` reports three lines, and each has
one fix:

- **Profit under $1,000.** Look at the next two lines; it is always one
  of them.
- **Bought under 14.** Sales in four weeks come from buys this week. Add
  a source or widen the buy list; do not loosen the rules.
- **Stock over $5,000.** Stop buying, apply the price drops, resume when
  under the cap.

After ten finished buys, "how are the buys going" shows what sold under
its predicted price and what sat. Adjust `rules.json` from that, one
number at a time.

## Ramp

| Weeks | Do | Cash out |
|---|---|---|
| 1 to 2 | Paperwork below and the setup in `AUTOMATION.md`. The market watch needs 14 days before it prices anything; buy only on screenshot checks until then. | up to $300 |
| 3 to 6 | 7 buys a week. First sales land from week 4. | $315 a week |
| 7 on | 14 buys a week, funded mostly by sales. | $630 a week |

Cash in the business peaks near $4,000 around week 8. The $1,000 week
arrives between weeks 10 and 12 and holds while 14 buys a week go in.

## Paperwork, once

- **ABN** as a sole trader, and a separate bank account.
- **SA Police second-hand dealer notification** (form PD173), a month
  before trading. The Act requires goods to be held 10 days before sale,
  or 3 days with the buyer's full details recorded, and records kept of
  every purchase. When filing, confirm which goods the hold covers; the
  summary this is taken from is old.
- **A purchase record for every buy**: date, price, what it was, and the
  seller's name and address. Police and the tax office both want it.
  Keep it in a notebook or a private file, never in this public repo.
- **GST.** Takings of $1,845 a week are $96,000 a year, over the $75,000
  line, so register when monthly takings pass $6,000. Registered dealers
  claim a credit of one-eleventh of what they paid for second-hand stock
  even from private sellers, so GST costs about a tenth of the margin,
  not a tenth of the sale. That is the $9.55 in the table. Purchases
  over $300 go through the tax office's global accounting method.
- **eBay** is fee-free to $25,000 of sales a year, then 13.4%. With
  bulky and local sales going through Marketplace and Gumtree, eBay
  carries about 40% of takings and the fee averages $2 a sale.

## Sources

- 30-day sale rates by price: https://flowlister.com/ebay-sell-through-report-october-2026/
- SA dealer rules: https://lawhandbook.sa.gov.au/ch10s04s07s04.php and https://www.police.sa.gov.au/__data/assets/pdf_file/0014/4235/secondhand_dealers_legislation_overview.pdf
- GST on second-hand goods: https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/in-detail/rules-for-specific-transactions/gst-and-second-hand-goods
- eBay fees: https://www.ebay.com.au/sellercentre/news-offers/new-chapter-for-ebayau
- Auction premiums: https://scammellauctions.com.au/buyers-guide/auction-terms-and-conditions/
- Hard rubbish by booking: https://www.cityofadelaide.com.au/resident/recycling-waste/
