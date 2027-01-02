# income-engine

Screens businesses for sale against the buy rules in
`reports/Income engine plan.md`. Nothing here contacts a seller or buys anything.

    python3 screen_ef.py      # Empire Flippers public feed -> ef_screen.csv
    python3 screen_bsale.py   # Bsale listings priced $15k-$70k -> bsale_screen.csv

Flippa, SEEK Business and businessforsale.com.au block automated reading; those
come in as saved-search alert emails instead.

## Screen of 2 January 2027

**Empire Flippers (checked by the broker): 154 for sale.** Cheapest is about
A$52,000; median price about A$380,000; median 2.45 times yearly profit. One
passes every rule (#92823, about A$409,000). Most common fails: profit falling
(110), over 5 hours a week (96), price over 2.5 times (64), all sales on one
platform (60).

**Bsale, $15,000-$70,000: 1,525 listings.** 65 state a profit. 397 read as
packages or franchises (new vending routes, "own a proven agency", new
stores) and are excluded. Most listings under 1 times profit are
owner-operator jobs (salons, cafes) where the profit is the owner's wage.

Worth the five questions (none passes on paper yet, because profit is not stated):

| Listing | Price | What is known | What is missing |
|---|---|---|---|
| Vending, 5 cashless machines on 4 Brisbane sites (Bsale 691699) | $55,000 | About 4 hours a week, machines under 2 years old, sales tracked in an app | Turnover, profit; no site contracts; needs someone in Brisbane |
| Online print shop, Perth region (Bsale 688566) | $25,000 | About $200,000 turnover, no stock, customers pay before delivery | Profit, age, hours |
| Tallow skincare online shop (Bsale 686442) | $69,000 | About 3 years old, manufacture and shipping outsourced, 10,000+ customers, repeat buyers | Profit; depends on paid ads; over the $40,000 first-deal cap |
| Managed hair and beauty salon, Norwood SA (Bsale 691398) | $56,000 + stock | $197,000 sales, $28,172 net with a manager in place: 1.99 times | Staffed shop with a lease; thin margin; over the cap |
| Australian specialist online retailer (Empire Flippers #95163) | about A$139,000 | 13.6 years old, under 1 hour a week, 2.0 times profit, checked by the broker | Last 3 months down 24% on the 3 before; well over the cap |
