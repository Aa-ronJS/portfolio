# Income engine: buy proven cashflow cheap, run it cheaply, recycle every dollar

The system is to use surplus income to buy small businesses that already make money, at about 2.5 times their yearly profit, run them with software instead of staff, and put every dollar they earn into the next purchase. On a $2,000-a-month surplus and a $20,000 start, the model below reaches $38,000–$77,000 a year of business income in five years if the businesses are kept running, against about $7,000 a year from putting the same money in an index fund. The model is built on stated assumptions and is not a result; the first purchase is the test.

General information, not personal financial advice. Figures are before tax.

## Why this is where income turns into income

A dollar of yearly profit costs very different amounts depending on where you buy it.

| What you buy | Price per $1 of yearly profit | Why it is priced there |
|---|---|---|
| Listed shares | about $15–$20 | Anyone can buy in seconds, no work |
| Small online business, $10,000–$100,000 | $1.68 median; online shops averaged $1.55 and software $2.47 in the first half of 2026 ([Flippa](https://flippa.com/blog/digital-business-valuation-multiples/), [Flippa H1 2026](https://flippa.com/blog/digital-ma-insights-h1-2026/)) | It is a job, banks will not lend against it, few buyers |
| Mortgage broker's trail book | about $2.40 (`reports/Trail book playbook.md`) | Only accredited brokers in the same aggregator can buy |
| Small companies bought by owner-operators | Returned 33.9% a year to their backers across four decades ([Stanford](https://gsb.stanford.edu/insights/search-funds-keep-offering-proven-path-ownership); gross and self-reported per [Yale](https://som.yale.edu/sites/default/files/2025-10/How%20are%20Search%20Fund%20Investors%20Really%20Faring.pdf)) | Needs someone to run it |

The low price is payment for work and risk. The edge is doing that work for less than the seller did: a small software or online-shop business that needed a part-time person can now be run mostly by software, with a few hours a week of decisions.

## The three engines

**Engine 1, the deal fund.** Surplus income and all business profit go into one separate high-interest account. It only ever buys deals.

**Engine 2, small purchases ($20,000–$60,000 each).** Online software with subscribers, online shops with repeat customers, and local machine businesses (laundromat, vending route). Maximum three at once; after that, sell the weakest or trade up to one larger business.

**Engine 3, trail books (from about month 24).** Once accredited and eligible to borrow against trail, buy books at or below 2.4 times yearly trail. The playbook puts that at about 17% a year before debt and before re-writing clients. This is the engine that takes borrowed money, so it is the one that scales.

## Buy rules

A deal that breaks any one of these is skipped.

1. Price is at most 2.5 times the last 12 months of profit, and the profit is read from bank or payment-processor statements, never the seller's spreadsheet.
2. At least 24 months old, and the last 12 months are not lower than the 12 before.
3. No single customer, supplier or traffic source is more than 40% of sales. No sites that live on search-engine traffic and advertising: sales of those fell 39% in the first half of 2026.
4. The seller's weekly tasks are written down and total five hours or less, and none depends on the seller's face, name or personal skill.
5. Repeat or subscription customers make up most of sales.
6. Paid through escrow, with 10–20% held back for 60 days and 30 days of handover from the seller.
7. The first purchase is $40,000 or less and uses no borrowed money.

How each rule is checked, and how fakes are screened out, is in `reports/Finding businesses that are real.md`.

## Running rules

- Every dollar of profit goes back to the deal fund until the engine's income passes the target.
- Each business gets a one-page task list in week one and a monthly one-line result: profit, hours spent.
- If profit runs below half the purchase-time rate for three months, it gets one 30-day fix list, then it is sold.
- Three small businesses is the ceiling. Past that, trade up in size instead of adding more.

## What the model says

Assumptions: price 2.5 times stated profit; 80% of stated profit proves real; $40,000 per purchase; cash waiting earns 4.5%; $20,000 to start. The code is `trading-sim/engine.py`.

| Surplus a month | Outcome | Business income, year 1 | Year 3 | Year 5 |
|---|---|---|---|---|
| $1,000 | Left alone: profit fades 15% a year, 1 in 4 fails | $0 | $9,200 | $26,800 |
| $1,000 | Kept flat, 1 in 4 fails | $0 | $12,800 | $38,400 |
| $2,000 | Left alone: profit fades 15% a year, 1 in 4 fails | $10,900 | $28,000 | $42,000 |
| $2,000 | Kept flat, 1 in 4 fails | $12,800 | $38,400 | $76,800 |
| $2,000 | Grown 15% a year, 1 in 4 fails | $14,700 | $51,100 | $114,000 |
| $4,000 | Kept flat, 1 in 4 fails | $12,800 | $64,000 | $128,000 |

For comparison, the same money in an index fund at 7% would be worth about $100,000, $172,000 and $315,000 after five years, which at a 4% draw is $4,000, $6,900 and $12,600 a year.

Two limits on reading this table. It buys a new $40,000 business every time the fund refills, which reaches seven or more by year five; in practice the later purchases are fewer and larger, under the three-at-once ceiling. And the whole gap between the rows is whether the businesses are looked after, so the return is earned by operating, not by picking.

## Who does what

| Job | Claude | You |
|---|---|---|
| Deal flow | Reads every listing alert that lands in Outlook each day and scores it against the buy rules | Set up the saved-search alerts once |
| Checking a deal | Reads the statements, traffic and customer records, lists what does not add up, drafts questions for the seller | Talks to the seller, decides |
| Buying | Drafts the offer and the handover list | Signs and pays |
| Running | Customer replies, listings, fixes to software, the monthly one-line result | About five hours a week of decisions per business |

## First 90 days

1. Week 1: open the separate deal-fund account and move the starting float in. Set the monthly transfer.
2. Week 1: turn on saved-search email alerts to Outlook from Flippa, Acquire.com, Bsale and SEEK Business for businesses priced $20,000–$60,000. (Their listing pages block automated reading, so alerts are the way in.)
3. Weeks 2–8: daily scoring of alerts against the buy rules. Expect most to fail rule 1 or 3. Ask for statements on the few that pass.
4. Weeks 8–12: one offer on the best passer, under rule 7.
5. Day 90: if nothing has passed, the count of what failed and why decides whether to loosen the price rule or shift to local machine businesses.

## What can go wrong

- Seller figures are false. Rule 1 and the held-back payment are the defence.
- Profit fades after handover. The model's "left alone" row shows the cost.
- Time. Three small businesses at five hours a week each is a second part-time job.
- Platform risk: a shop that depends on one marketplace or one payment provider can be switched off. Rule 3 covers it.
