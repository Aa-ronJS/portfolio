# Discounted share offers pay only if you wait and only if you already hold

Applying to every ASX share purchase plan made nothing: across 170 offers that completed between July 2025 and December 2026, the average gain on the day the new shares arrived was 0.0% and only 42% were in profit. Applying only when the share price was at least 10% above the offer price near the close made a median 17% on the money allotted, with 85% in profit. The catch is that you must already be a shareholder before the offer is announced, and the good offers are heavily scaled back, so on a $50,000 float this is worth roughly $1,000–$3,000 a year (arithmetic below, not a measured result).

Method and code: `trading-sim/spp_fetch.py` collects every ASX announcement with a share purchase plan headline (844 of 216,168 announcements); `trading-sim/spp_test.py` reads the offer price from each offer document and compares it with the share price five trading days after the results notice. Per-offer figures are in `trading-sim/spp_results.csv`. General information, not personal financial advice.

## What every offer paid

| Group | Offers | Median discount at launch | Median gain at allotment | In profit | Worst |
|---|---|---|---|---|---|
| All offers | 170 | 7.8% | −1.6% | 42% | −54% |
| Oversubscribed or scaled back | 67 | 12.5% | +3.6% | 57% | −54% |
| Not oversubscribed | 103 | 5.0% | −4.2% | 32% | −52% |
| Share price under 20c | 83 | 8.0% | −4.4% | 30% | −54% |
| Share price 20c or more | 87 | 7.4% | +1.1% | 53% | −33% |
| Launched July–December 2025 | 77 | 7.7% | +5.0% | 61% | −54% |
| Launched 2026 | 93 | 7.9% | −6.2% | 26% | −53% |

The advertised discount disappears because the share price falls about 9% between the announcement and the day the new shares arrive.

## Waiting until the close changes the result

An offer stays open about four weeks, and nobody has to apply until the end. Deciding a few days before the close, using the share price at that time:

| Apply only if the share price is… | Offers in 18 months | Median gain | Mean gain | In profit | Worst |
|---|---|---|---|---|---|
| any level (apply to all) | 170 | −1.6% | 0.0% | 42% | −54% |
| at or above the offer price | 95 | +4.9% | +11.2% | 66% | −32% |
| 5% or more above | 54 | +12.6% | +17.9% | 83% | −14% |
| 10% or more above | 41 | +16.7% | +21.1% | 85% | −14% |
| 15% or more above | 30 | +18.9% | +26.1% | 87% | −14% |

The result holds when the decision is made 8 or 12 trading days before the results notice instead of 4 (median +16.7% and +18.2%). Leaving out the three best offers, the mean at the 10% rule is +15.1%.

Of the 41 offers passing the 10% rule, 30 launched in the second half of 2025, when small shares were rising, and 11 in 2026. The 2026 group made a median 7.7%.

## What limits the money

- **You must already hold.** Only shareholders on the register before the announcement can apply. 158 companies ran an offer in 18 months, out of roughly 2,000 listed, and only 12 ran two.
- **Good offers are scaled back.** 83% of offers passing the 10% rule were oversubscribed or scaled back. One took $18 million of applications for $3 million of shares. Several scaled by the size of the existing holding, which leaves a small holder with $1,000–$2,500. A few accepted everything. The scale-back was not measurable across all offers.
- **Good offers close early.** At least six of the 41 closed ahead of schedule, so waiting for the last day can miss them.
- **Money is tied up for about a month** and refunds of scaled-back money pay no interest.

## What it would yield (arithmetic, not a result)

Assumptions: 27 qualifying offers a year across the market; 40% of each application allotted; 15% gain on what is allotted; a $500 starting parcel in each company held.

| Float | Parcels held | Qualifying offers reached a year | Applied per offer | Gain a year |
|---|---|---|---|---|
| $5,000 | 5 ($2,500) | about 0.1–0.2 | $2,500 | under $50 |
| $20,000 | 20 ($10,000) | about 0.3–0.8 | $10,000 | $200–$500 |
| $50,000 | 40 ($20,000) | about 0.6–1.6 | $30,000 | $1,000–$3,000 |

The range runs from holding companies at random to picking likely raisers twice as well as chance. The parcels themselves rise and fall with small shares. The return grows with the number of companies held, which is why the people known for this hold small parcels in hundreds of companies.

## Limits

- 18 months of data, with two very different halves.
- The offer price was read from documents by pattern matching and checked against the market price; offers where it could not be read were dropped.
- The allotment day is approximated as five trading days after the results notice.
- Brokerage on selling and tax are not included.
