# Reselling on a float: the plan after the council (31 Dec 2026)

Six reviewers looked at `MODEL.md` from six sides (premise, sourcing,
money, demand signal, operations, risk). This is what they agreed, what
changes, and the tests that decide whether it is worth scaling. It
replaces `MODEL.md` as the plan; `MODEL.md` stays as the record of the
first design.

## What was wrong

1. **The discount was designed out.** Margin in reselling exists where
   buying is awkward: pickup only, bulky, untested, dirty, mislabelled,
   in a mixed lot, or sold by someone who never checked eBay. The first
   design bought only postable goods, delivered, mostly from eBay and
   interstate auction sites, which are the most efficiently priced pools
   in the country. The backtest's zero is what that design should
   produce. Selling eBay-to-eBay at 1.3x loses money at every price band.
2. **The buy rule asked for about a 194% return.** It priced off the low
   quartile and then allowed a third of that, so a working item had to be
   bought at about a quarter of its sale price. The float only needs 30%
   to 50% per turn if turns are about three weeks.
3. **Demand was measured on the wrong population.** eBay's sell-through
   is for the whole search, cases and parts included. Switch OLED shows
   15.5%, yet 192 working consoles sold in 90 days: about 15 a week.
4. **Cash, not stock, is the limit.** eBay holds payouts for sellers who
   ramp up (it is holding $2,038 now). At 14 buys a week the money tied
   up peaks near $14,800, not $8,300.
5. **Smaller things.** Sendle stopped taking bookings in January 2026, so
   free door pickup is gone. Buyer's premiums run 17% to 30%, not a flat
   19%. Allbids and Grays block search pages in robots.txt, so `/source`
   must not search them. The SA hold is 10 days unless full seller
   details are recorded. A paid helper costs about $39 an hour loaded.

## The system now

### Where stock comes from (ranked)

1. **Adelaide pickup-only auctions.** Scammell (Norwood, about 1,000 lots
   every Monday, 43 minutes away), Evans Clarke (Woodville North), Adey
   (house clearances), and Grays or Lloyds lots physically in SA. The
   bidders are locals buying for themselves; most flippers will not
   drive. One pickup run a week.
2. **Marketplace and Gumtree pickup listings within about 30 km**, via
   saved-search alerts to Outlook (never scraped). Moving, estate and
   "must go" listings. Worked by whoever has the car, from a price card.
3. **eBay pickup-only and badly titled listings in SA**, through the
   official Browse API. Interstate flippers cannot touch pickup-only.
4. **Splitting lots.** Tool kits into skins, batteries and chargers;
   camera kits into body and lenses; bulk Lego into sets. This is the
   main margin engine, not a side line.

Dropped: delivered buys from interstate auctions (premium and freight eat
the margin), return pallets (a quarter dead on arrival), Cash Converters
(they price off eBay), hard rubbish, imports.

### Where it sells

- Small, valuable, postable: eBay, handling time 2 days, two dispatch
  days a week, Australia Post labels.
- Bulky or over about $300: Marketplace and Gumtree for cash, buyer
  collects. No fees and the money arrives the same day. On the same item
  this earned about $59 against eBay's $13 in the money model.

### The buy rule (replaces the 34% share)

From clean rows only (working, single unit, no refurbished trade stock):

- **V**, clean units sold a week. Buy for eBay only if V is at least 1.
- **S**, the exact item's active listings. Weeks of supply W = S / V.
  Skip if W is over 8.
- **Exit price P**: the clean median if W is 4 or less, otherwise the
  25th percentile. If the last 30 days' median is more than 10% below
  the prior 60 days', use the lower figure (new-model risk).
- **Net N** = P x 0.866 - postage out - $13.50 (eBay), or local price -
  $5 (local).
- **Top price** = the lower of N / 1.3 (W of 4 or less) or N / 1.5
  (otherwise), and N - $40.
- **Landed cost** = hammer x (1 + the lot's real premium tier) + 1% card
  fee + freight + that lot's share of the run cost (about $70 a run).
  Bid only so that landed cost stays under the top price.

On today's data this would have priced real buys: Switch OLED to about
$163, Sony A7 III body to about $677, Lego 75192 to about $782. Makita
drills still fail, correctly.

### The float rules

- Stock at cost + eBay funds on hold + buys in transit never exceed the
  float ($10,000). Keep 15% in cash for holds, returns and chargebacks.
- No item over 10% of the float; under $500 while proving.
- No category over 25% of stock; no more than 3 of one model.
- Unsold at 30 days: cut 15%. At 45 days: sell locally at cost. Nothing
  passes 60.
- Stop buying when any of these trips: aged stock over 25% of stock,
  4-week profit under 60% of what was predicted, duds over 15% of the
  last 20 buys, eBay holds over $3,000, cash under the reserve.

### Guard rails

- **Banned:** sealed trading cards, sealed Lego from private sellers,
  loose batteries, "unboxed new" Dyson or Apple, anything without a
  serial the maker can check, private-seller tools without ID sighted.
- **Evidence:** test on video, photograph the serial and weigh before
  listing; photograph every parcel at sealing. Anything not fully
  working is listed for parts.
- **Paperwork:** ABN and GST registration (turnover passes $75,000 at
  scale), PD173 to SA Police a month before trading, a private dealer
  register (seller details, serial, landed cost) kept outside this
  public repo. Treat the hold as 10 days until SA Police confirm 3 in
  writing.

### Who does what

- Aaron: approves spend from one morning list, signs off the weekly
  scorecard. About an hour a week.
- Helper (later): runs the playbook. About 10 hours a week at 14 items
  ($410), 21 hours at 30 items ($820).
- Claude: finds, scores, drafts listings and replies, keeps the ledger.
  Never bids, buys, pays or messages anyone.

## What it can honestly earn

$1,000 a week on $10,000 means the float earns 43% of itself a month.
No ordinary resale lane does that through eBay alone. Realistic stages,
all to be proven by the tests below:

- **Stage 1:** 10% of the float a month (about $250 a week on $10,000).
- **Stage 2:** 20% a month once holds stop and the buy rule is proven
  (about $500 a week).
- **$1,000 a week** needs one of: a $15,000 to $18,000 float, or bigger
  local flips (6 to 8 a week at about $150 profit each), or both.

Grow the float only from profit, and only while the stage's return holds.

## The tests, cheapest first

1. **Scammell back-test ($0, 2 days, Claude).** Take 30 named brand and
   model lots from the last 4 to 8 weeks of Scammell results, price each
   against eBay's clean sold median, and count how many would have
   cleared the landed-cost rule. Pass: 3 or more of 30. Fail: the
   pickup-auction premise is wrong and the rule needs revisiting.
2. **Local listing log ($0, 14 days, Aaron or a helper, 20 minutes a
   day).** For six items (Switch OLED, Sony A7 III, Lego 75192, Thermomix
   TM6, Dyson V11, Breville BES870), log every Marketplace and Gumtree
   listing within 30 km: asking price, and whether it was gone within 7
   days. Send real offers at the top price on any within 25% of it. Pass:
   4 or more achievable buys a week.
3. **Live pilot ($1,000 to $2,500, 4 to 6 weeks).** 10 to 20 buys of
   $150 or less, from the passing channels. Sell half on eBay and half
   locally. Log landed cost, every fee, days to cash and duds. Pass: net
   profit at least 40% of cost, median days to cash 35 or less, no more
   than 1 dud in 6.
4. **Free, now:** log when the current $2,038 eBay hold releases. That is
   the real cash cycle.

Only after test 3 passes: register the business, add the helper, and
grow the float from profit.

### Test 1 result (run 31 Dec 2026)

Read the furniture-and-shed catalogues of Scammell's 21 and 14 December
estate sales (about 1,330 lots; the gallery sales are jewellery and art).
Only 19 lots named a resaleable brand and model, about 10 a week. Each
was priced against eBay AU sold history for the last 90 days.

- **Pass: Roland D-50 synthesiser.** Hammer $340, landed about $425
  (18.7% premium, 1% card fee, a share of the run). One sold on eBay AU
  for $863.50. Top price under the new rule about $463: a buy, about $270
  profit. Only one sale in 90 days, so the price is thin.
- **Fail: Marantz CD-63 plus Denon AVR-2803.** Hammer $340, landed about
  $425; eBay values them at about $32 and $192. A $200 loss.
- **Probable local pass, unmeasured: Weber Q on cart, $80** (and a
  second Weber at $80). eBay rows are new retail stock, so this needs
  local sold prices.
- **No eBay AU sales at all, so no price:** Laney Linebacker 65, Toshiba
  SM-500, Tandberg TR-220, Grundig TS 340, VAF Research towers, Sanyo
  TP-X1000, TEAC DC-D6300, Onkyo system, Loewe Opta. Vintage hi-fi and
  bulky garden gear barely trade on eBay AU; it sells locally or to
  collectors.
- Not priced: Victa and Scott Bonnar mowers (eBay shows only parts),
  small tool lots under $40.

**Reading:** 1 clear pass, 1 clear fail and 1 probable out of 19 named
lots, so the pass mark (3 of 30) is not met on eBay data. The bigger
finding is that eBay data cannot price most of what this channel sells:
14 of the 19 had no usable comparable. The channel's value has to be
measured on local sale prices, which is test 2's job. Scammell is
antiques and furniture heavy; Evans Clarke (tools, liquidations) is the
next catalogue to read.

## Code changes owed

- `market.py backtest`: scale by clean units, not the search total; the
  summary miscounts margin failures as demand failures.
- `verdict.py decide`: the velocity and landed-cost rule above, with
  `rules.json` fields for it; approval limits in `rules.json`.
- `sources.json`: add Scammell and Adey; mark Allbids and Grays search
  as not readable; pickup-only lots allowed.
- `MODEL.md` and `AUTOMATION.md`: drop Sendle and free pickup; charge the
  fee on postage; add returns at 3%.
- The ledger: seller, serial, premium, freight, fees, payout release
  date, days to sell (private copy for seller details).

## Gaps found after test 1 (31 Dec 2026)

1. **Approval speed.** A good Marketplace or Gumtree listing goes within an
   hour, so a once-a-day approval list cannot buy locally. Local buying needs
   someone with standing authority to buy under the top price straight away
   and collect, which puts Aaron on call. Auctions avoid this: catalogues go
   up days ahead, one weekly bid list, fixed collection day a helper can do.
2. **Labour, not cash, is the limit.** Switch OLED: buy $163, sell about
   $290, about $220 back after fees, postage and overhead, about $57 profit
   for 1.5 to 2 hours (about $30 an hour). $1,000 a week at that size is
   about 17 flips, a full-time job, and a $39-an-hour helper costs more than
   it earns. A helper pays only on flips clearing $150 or more.
3. **Wrong item list.** The six local-log items were chosen by eBay demand,
   not by evidence of local discount. Marketplace has no email alerts, so an
   alert-based scan mostly covers Gumtree.

**Change of direction:** fewer, bigger flips sourced from scheduled pickup
auctions (instruments and pro audio, synths, full power-tool kits, camera
bodies and lenses, bikes), each clearing $150 to $300; four to seven a week
reaches $1,000. Marketplace and Gumtree become a side source for the same
categories. Test 2 is replaced by scoring every live Adelaide auction
catalogue (Scammell 18 Jan 2027, Evans Clarke general sales, Adey, SA lots
on Grays and Lloyds) as each goes up.

## Hands-off test: Amazon AU online arbitrage (31 Dec 2026)

Aim: a model with no handling (retailer to prep centre to Amazon FBA).
Source: OzBargain's live deal pages 1 to 5, physical goods from non-Amazon
retailers. Amazon AU prices via the DataForSEO Amazon API (Claude cannot
open amazon.com.au directly). Fees assumed: referral 10 to 12%, FBA $6 to
$11, prep $0.80, inbound freight $2 to $3.

- Philips 2000 Series 6.2 L airfryer: buy $83 to $88, Amazon $98 (1,000+
  sold a month). About $73 back after fees: a loss.
- LEGO SMART Play 75427: buy $149.99, Amazon $179.99 (200+ a month). About
  $149 back: break-even.
- LEGO 80122: buy $79, Amazon $109.99. About $87 back: $8 profit (10% ROI).
- DeWALT TSTAK 3-in-1, Dreame Floor X100, Husqvarna 120 Mark II: no matching
  Amazon AU listing.
- NutriBullet Turbo Ultimate Pack: listed, no price shown.

Result: 0 of 7 cleared 20% ROI against a pass mark of 20 a week. Public deal
prices are already matched on Amazon AU, so a public deal feed has no edge.
Online arbitrage would need private deal sources (in-store clearance,
cashback stacking), which brings back the physical work. Not pursued.

## Cross-border test: overseas eBay vs eBay AU (31 Dec 2026)

eBay Product Research, sold, last 90 days, both markets in AUD, core listings only (median, accessories filtered out). AU median first, then US.

- Contax T2: $1,714 v $1,634 (US postage to AU about $221)
- Olympus mju II: $459 v $493
- Roland TR-8S: $692 (1 sale) v $963
- Elektron Digitakt: $803 v $886
- Strymon BigSky: $521 v $547
- Fender American Pro II Strat: $1,847 v $2,004
- Gibson Les Paul Standard: $3,385 v $3,237
- Roland SP-404 MkII: $685 v $659

Result: no import spread. AU sold prices sit at or below US prices before postage, GST and fees. eBay is one global market; Japanese and US sellers already ship here. Not pursued.

What the four tests together say: online, catalogued, shippable stock is priced efficiently. Margin exists only where there is friction (local auctions, pickup-only, badly described lots), and friction is where the labour is. The lever is how much of that friction Aaron absorbs: about 2-3 hours a week (fortnightly auction pickup and photos) for about $200-500 a week; about 6-8 hours a week (weekly pickups across 3-4 auction houses plus Grays/Pickles online lots) for about $800-1,000.
