# Service price screen: which local services can an absent owner run with paid workers?

Research date: 26 December 2026. Prices and wages are for Australia, 2026-27 financial year.

## Read this first

**Finding.** Of 22 services screened, only three clear the bar with properly employed workers at ordinary market prices: general pest control, gutter cleaning and split-system air conditioner cleaning. Six more sit at about break-even and need premium pricing, tight routes or add-on sales. The popular ones (house cleaning, mowing, handyman, car detailing, dog walking, removals) lose money with employees at market prices, which is why they are run by owner-operators and franchisees.

**The entry rule mostly holds, with one correction.** "Revenue per paid hour at least 2 times the wage, under 1.7 loses money" is right for services with light gear. Where the business supplies a vehicle, machines, chemicals or pays tip fees, break-even is about 1.9 to 2.0 and the target should be about 2.4. Rubbish removal shows why: it scores 1.78 and still loses money, because tip fees take roughly 30% of revenue.

**How much to trust this.** The wage figures and NDIS prices are solid. The customer prices come from cost-guide websites and are indicative. The weakest inputs are my own assumptions: how long each job takes and what share of a paid day is billable. Those two assumptions drive the ranking, so each one is stated and a sensitivity table is included. Treat the bands as a shortlist to test with real quotes, not a verdict.

### How numbers are marked

- **[S]** sourced: the figure appears in a named source.
- **[E]** estimated from a source: I calculated it from a sourced figure (for example price per job divided by assumed hours).
- **[A]** assumed: my own working assumption, no source found.

### What I could not read

- hipages cost guides did not surface in any search, so none of the prices are from hipages. Prices come from Airtasker, Oneflare, Bark, Yellow Pages, Finder, Canstar, operator pages and whatsthedamage.com.au.
- whatsthedamage.com.au supplied many of the price bands. It describes itself as an independent cost guide, but its city pages repeat near-identical bands, so treat it as one source, not many.
- Most pages were read as search-result summaries, not opened in full.
- The WorkCover WA 2026-27 recommended premium rates PDF returned HTTP 403, and searches did not return industry-level rates for NSW or Victoria. **All workers compensation rates below are assumed.**
- IBISWorld margin and wage-share figures are behind a paywall.
- Official Fair Work pay guides were not opened. Award rates are from third-party pay-rate sites that agree with each other and with the 4.75% increase.
- No price data was found for car park sweeping, so only line marking is screened.
- Time per job and items per hour were not found for most services.

## Method

For each service:

1. **Revenue per billable hour, ex GST.** Price per job divided by on-site hours, or the hourly rate, less GST (divide by 1.1). NDIS supports are GST-free.
2. **Billable share.** The part of a paid hour that a customer pays for. The rest is driving, set-up, gaps, wet days and re-dos. Employees must be paid for travel between jobs.
3. **Revenue per paid hour (R)** = revenue per billable hour x billable share.
4. **Wage per paid hour (W).** Casual award rate (includes the 25% loading), or the going wage where it is above the award. For permanent staff the wage is multiplied by 1.17 to cover leave and public holidays [A].
5. **Loaded labour (L)** = W x (1 + super 12% [S] + workers compensation [A] + portable long service leave where it applies [A]). Payroll tax is left out (a one-crew business is under every state's threshold).
6. **Other direct costs (D)** per paid hour: vehicle, machines, chemicals, tip fees.
7. **Gross margin** = R - L - D. The last column takes off a further 20% of revenue [A] for overheads an absent owner cannot avoid: phones and booking, marketing, insurance, software, a lead hand's extra pay, re-dos and bad debts. That column is before any pay or profit for the owner.

**Wage inputs for 2026-27**

| Item | Figure | Mark |
|---|---|---|
| Annual Wage Review 2026: award rates up 4.75% from first full pay period on or after 1 July 2026 | 4.75% | [S] Fair Work Ombudsman |
| National minimum wage | $26.44/hr | [S] FWC, FWO |
| Cleaning Services Award level 1 | $27.08 base, $33.85 casual | [S] third-party pay sites |
| Cleaning Services Award level 2, level 3 casual | $34.96, $36.81 | [S] third-party |
| Road Transport and Distribution Award grade 2, grade 3 | $27.51 / $34.39 casual; $27.83 / $34.79 casual | [S] third-party |
| Gardening and Landscaping Award level 4 (qualified) | $29.45 base, $36.81 casual | [S] third-party |
| Gardening Award level 2 | about $27.08 base, $33.85 casual | [E] not found; set equal to the matching cleaning rate |
| Pest Control Award level 2 | $25.10 in 2025 draft; x 1.0475 = $26.29, lifted to the $26.44 floor | [E] |
| Miscellaneous Award levels 1 to 4 | $25.74 (see note), $27.08, $29.45, $32.13 | [S] third-party |
| SCHADS home care (disability) level 2 | about $28.86 base July 2026, plus 15% interim rise late 2026 = about $33.19 base, $41.49 casual | [E] sources conflict |
| Superannuation guarantee | 12% | [S] |

Conflicts to note:

- Miscellaneous Award level 1 is quoted at $25.74, which is below the $26.44 floor the Commission set. One of them is wrong; use $26.44 at least.
- SCHADS home care: one source gives $28.86/hr for level 2 from July 2026; a Fair Work draft determination shows $1,203.90 a week (about $31.68/hr). The date of the 15% interim rise is given as 1 October 2026 by one source and 1 December 2026 by another. The NDIS price rise on 1 December 2026 fits the December date.
- Going wages: Indeed puts the average cleaner at $33.43/hr [S]; Payscale says $25.87 [S], which is below the legal minimum and should be ignored. Pest technicians: Payscale $25.84 average, Jooble $36.02, Seek ads $35 to $48 [S]. I used $36 permanent for pest technicians.

## The table

All dollar figures are per paid field hour, ex GST. R/W is the entry rule's ratio. R/L is revenue over loaded labour, as asked.

| Service | Rev per billable hr | Billable share | Rev per paid hr (R) | Wage (W) | On-cost | Loaded labour (L) | Other direct (D) | Gross margin R-L-D | GM % | R/W | R/L | After 20% overhead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| House cleaning, regular | $50 | 0.80 | $40.0 | $33.85 | 17.0% | $39.6 | $3.0 | -$2.6 | -7% | 1.18 | 1.01 | -$10.6 |
| End-of-lease cleaning | $46 | 0.78 | $35.5 | $33.85 | 17.0% | $39.6 | $4.0 | -$8.1 | -23% | 1.05 | 0.90 | -$15.2 |
| Commercial office cleaning | $50 | 0.92 | $46.0 | $36.00 | 17.5% | $42.3 | $2.0 | $1.7 | 4% | 1.28 | 1.09 | -$7.5 |
| Carpet and upholstery | $119 | 0.55 | $65.5 | $36.00 | 17.0% | $42.1 | $10.0 | $13.3 | 20% | 1.82 | 1.55 | $0.2 |
| Window cleaning (homes) | $65 | 0.70 | $45.5 | $36.00 | 17.0% | $42.1 | $5.0 | -$1.6 | -4% | 1.26 | 1.08 | -$10.7 |
| Pressure washing | $75 | 0.60 | $45.0 | $36.00 | 17.0% | $42.1 | $8.0 | -$5.1 | -11% | 1.25 | 1.07 | -$14.1 |
| Gutter cleaning | $130 | 0.60 | $78.0 | $38.00 | 19.0% | $45.2 | $9.0 | $23.8 | 30% | 2.05 | 1.72 | $8.2 |
| Lawn mowing, dense route | $90 | 0.65 | $58.5 | $35.00 | 18.0% | $41.3 | $11.0 | $6.2 | 11% | 1.67 | 1.42 | -$5.5 |
| Garden maintenance, hourly | $59 | 0.70 | $41.3 | $35.00 | 18.0% | $41.3 | $9.0 | -$9.0 | -22% | 1.18 | 1.00 | -$17.3 |
| Pool servicing | $100 | 0.60 | $66.0 | $36.00 | 16.0% | $41.8 | $8.0 | $16.2 | 25% | 1.83 | 1.58 | $3.0 |
| Pest control, general | $180 | 0.50 | $90.0 | $42.10 | 15.0% | $48.4 | $14.0 | $27.6 | 31% | 2.14 | 1.86 | $9.6 |
| Mobile car detailing | $64 | 0.70 | $44.8 | $34.00 | 15.0% | $39.1 | $7.0 | -$1.3 | -3% | 1.32 | 1.15 | -$10.3 |
| Rubbish removal | n/a | n/a | $64.0 | $36.00 | 19.0% | $42.8 | $31.0 | -$9.8 | -15% | 1.78 | 1.49 | -$22.6 |
| Removalists (per worker) | $68 | 0.80 | $54.4 | $36.00 | 20.0% | $43.2 | $11.0 | $0.2 | 0% | 1.51 | 1.26 | -$10.7 |
| Handyman | $82 | 0.60 | $49.2 | $46.80 | 17.0% | $54.8 | $8.0 | -$13.6 | -28% | 1.05 | 0.90 | -$23.4 |
| Bin cleaning, half density | n/a | n/a | $55.0 | $34.00 | 17.0% | $39.8 | $19.0 | -$3.8 | -7% | 1.62 | 1.38 | -$14.8 |
| Bin cleaning, full density | n/a | n/a | $109.0 | $34.00 | 17.0% | $39.8 | $19.0 | $50.2 | 46% | 3.21 | 2.74 | $28.4 |
| Solar panel cleaning | $145 | 0.45 | $65.2 | $38.00 | 19.0% | $45.2 | $7.0 | $13.0 | 20% | 1.72 | 1.44 | $0.0 |
| Dog walking, solo | $54 | 0.55 | $30.0 | $33.85 | 15.0% | $38.9 | $3.0 | -$12.0 | -40% | 0.89 | 0.77 | -$17.9 |
| Dog walking, group | $114 | 0.50 | $57.0 | $33.85 | 15.0% | $38.9 | $8.0 | $10.1 | 18% | 1.68 | 1.46 | -$1.3 |
| Mobile dog grooming | $67 | 0.75 | $50.0 | $38.00 | 15.0% | $43.7 | $12.0 | -$5.7 | -11% | 1.32 | 1.14 | -$15.7 |
| Mobile dog wash only | $91 | 0.60 | $54.6 | $34.00 | 15.0% | $39.1 | $9.0 | $6.5 | 12% | 1.61 | 1.40 | -$4.4 |
| Test and tag | $99 | 0.60 | $59.4 | $35.00 | 14.0% | $39.9 | $7.5 | $12.0 | 20% | 1.70 | 1.49 | $0.1 |
| Line marking, 60% booked | $112 | 0.60 | $67.5 | $38.00 | 19.0% | $45.2 | $21.0 | $1.3 | 2% | 1.78 | 1.49 | -$12.2 |
| Line marking, 80% booked | $112 | 0.80 | $90.0 | $38.00 | 19.0% | $45.2 | $25.5 | $19.3 | 21% | 2.37 | 1.99 | $1.3 |
| Air conditioner cleaning | $140 | 0.50 | $70.0 | $36.00 | 16.0% | $41.8 | $9.0 | $19.2 | 27% | 1.94 | 1.68 | $5.2 |
| NDIS cleaning, Cleaning Award | $65 | 0.85 | $54.9 | $33.85 | 17.0% | $39.6 | $3.0 | $12.3 | 22% | 1.62 | 1.39 | $1.3 |
| NDIS cleaning, SCHADS home care | $65 | 0.85 | $54.9 | $41.49 | 16.0% | $48.1 | $3.0 | $3.8 | 7% | 1.32 | 1.14 | -$7.2 |
| NDIS yard work | $63 | 0.85 | $53.9 | $35.00 | 18.0% | $41.3 | $9.0 | $3.6 | 7% | 1.54 | 1.31 | -$7.2 |

Worked example, pest control: $280 job inc GST [E] / 1.1 = $255; at 1.25 hours on site [A] that is about $204 per billable hour, trimmed to $180 to allow for cheaper repeat and multi-service jobs [A]. x 0.50 billable = $90.0. Wage $36 permanent [E] x 1.17 leave = $42.10. x 1.15 (super 12%, workers compensation 3% [A]) = $48.4. Ute $8 and chemicals $6 [A] = $14. Margin $90.0 - $48.4 - $14.0 = $27.6. Ratio 90.0 / 42.10 = 2.14.

### Testing the entry rule

Profit before owner pay = R - 1.17W - D - 0.2R. Setting that to zero:

| Other direct costs as share of revenue | Break-even R/W | R/W for a 10% margin |
|---|---|---|
| 5% (cleaning with client's products) | 1.56 | 1.80 |
| 10% (own car, light kit) | 1.67 | 1.95 |
| 20% (van plus machine plus chemicals) | 1.95 | 2.34 |
| 30% (trucks, tip fees, paint) | 2.34 | 2.93 |

So the reviewer's "under 1.7 loses, 2.0 works, 2.2 with a vehicle" is confirmed for light services and slightly too generous for heavy ones. A cleaner version of the rule: **take other direct costs off revenue first, then ask for at least 1.75 times the wage; under 1.5 loses money.**

### Sensitivity: the billable share decides everything

| Service | Share assumed | R/W at share minus 0.10 | R/W as assumed | R/W at share plus 0.10 |
|---|---|---|---|---|
| Pest control | 0.50 | 1.71 | 2.14 | 2.57 |
| Gutter cleaning | 0.60 | 1.71 | 2.05 | 2.39 |
| Air conditioner cleaning | 0.50 | 1.56 | 1.94 | 2.33 |
| Pool servicing | 0.60 | 1.56 | 1.83 | 2.11 |
| Carpet cleaning | 0.55 | 1.49 | 1.82 | 2.15 |
| Test and tag | 0.60 | 1.41 | 1.70 | 1.98 |
| House cleaning | 0.80 | 1.03 | 1.18 | 1.33 |

One lost job a day moves a "works" service to "break-even". Even at 0.90 billable, house cleaning does not reach 1.5.

## Service by service

Prices are inc GST unless marked. "Capital" is a rough figure for one crew [A].

### 1. House cleaning, regular

- **Price.** National typical $55/hr, range $35 to $80 (whatsthedamage [S]); Bark average $50 [S]; Oneflare $30 to $75 [S]; Sydney $62.40, Darwin $47.48 (Maid2Match, an operator [S]). Three-bedroom standard clean $160 to $320, typical $220 [S]. Used $55 inc = $50 ex.
- **Worker.** Cleaning Award level 1 casual $33.85 [S]. On-cost 17% (super 12%, workers compensation 4% [A], portable leave 1% [A]).
- **Billable share 0.80** [A]: two or three homes a day, 20 to 30 minutes paid driving between each, late cancellations.
- **Other costs.** $3/hr for products and car allowance [A].
- **Result.** Loses $2.60 a paid hour before overheads. To reach R/W of 1.75 the price would need to be about $81/hr inc GST, which is the very top of the market range.
- **Barriers.** No licence in any state. Police checks expected. Capital under $3,000. Insurance easy.
- **Labour.** Plentiful but high turnover; good cleaners leave to work for themselves at $40 to $50 cash.
- **Demand.** Recurring weekly or fortnightly, low seasonality, won through Google and referrals. Very crowded: Jim's Cleaning is the group's second-largest division [S, company claim]; platforms and sole traders set the price.
- **Absent owner.** Client can judge quality. Worst case is theft or breakage. A lead hand can run it. Fit is good; the money is not.

### 2. End-of-lease cleaning

- **Price.** $120 to $700 (Airtasker [S]); "from $410" (MaidForYou, operator [S]); deep clean $250 to $600, typical $380 [S]. Used $450 for a three-bedroom home [E], 9 labour hours [A] = $45.50/hr ex.
- **Billable share 0.78** [A]: one job a day per pair, plus free re-cleans under bond-back guarantees.
- **Result.** Worse than regular cleaning at typical prices. Works only at $600 or more for the same job.
- **Demand.** One-off, steady through the year with a December to February peak. Won through property managers. The agent's exit inspection is a hard, external quality test, which suits an absent owner, but re-cleans are unpaid.
- **Barriers and labour.** As for house cleaning. Usually done by subcontract teams paid per job.

### 3. Commercial office cleaning

- **Price.** $35 to $65/hr, national average $45 to $55 (Clean Group, operator [S]); $2 to $4 per square metre per clean [S]; Sydney $50, Adelaide $40 [S]. Commercial quotes are normally ex GST [A]. Used $50 ex.
- **Worker.** Casual $33.85 plus early-morning and evening shift penalties; used $36 blended [A]. Portable long service leave levies apply to contract cleaning in several states (about 1.5% [A]).
- **Billable share 0.92** [A]: fixed sites and fixed shifts, but two-hour minimum shifts and split shifts waste time.
- **Result.** $1.70 a paid hour before overheads. Does not work with direct employees at typical quoted rates. The industry runs on subcontract chains and franchise packages (Jani-King, Jim's and similar sell contracts to owner-operators), and has a long history of underpayment findings [A, general knowledge].
- **Barriers.** No cleaning licence. Victoria's labour hire licensing rules treat some commercial cleaning supply as labour hire [A, from memory; check]. Security checks for some sites.
- **Demand.** Recurring monthly contracts, no seasonality, won by tender and cold approach, lost on price.
- **Absent owner.** Fit is good (site supervisors, checklists, night audits) but margins come only from scale or subcontracting, and the owner stays liable if subcontractors underpay.

### 4. Carpet and upholstery cleaning

- **Price.** $25 to $50 a room (whatsthedamage [S]); $40 to $75 a room (Calibre Cleaning, operator [S]); Yellow Pages $25 to $45 [S]. Three-bedroom house $150 to $350 [S]. Used $230 a job, 1.75 hours on site [A] = $119/hr ex.
- **Worker.** Cleaning Award level 2 casual $34.96 [S]; used $36 [A].
- **Billable share 0.55** [A]: three jobs a day, half an hour between, hoses and set-up.
- **Other costs.** $10/hr: van, truck-mount or portable machine, chemicals [A]. Capital $25,000 to $60,000 with a van.
- **Result.** $13.30 a paid hour, break-even after overheads. Works with a minimum charge of $150 or more and end-of-lease volume.
- **Barriers.** No licence. Insurance easy.
- **Labour.** Easy to train in weeks; technicians often leave to buy their own machine.
- **Demand.** One-off, tied to lease ends; won through property managers and Google. Crowded, with heavy discounting ("3 rooms $99").
- **Absent owner.** Result is visible; worst case is shrinkage or water damage. Lead-hand friendly.

### 5. Window cleaning (homes)

- **Price.** $40 to $80/hr, typical $55 (whatsthedamage, August 2026 [S]); medium home $150 to $350 [S]. Used $65/hr ex [E].
- **Billable share 0.70** [A]. Rain stops work.
- **Result.** Loses money on home jobs. Shopfront and strata rounds are denser and may reach break-even [A].
- **Barriers.** No licence. Work above two storeys needs rope or lift tickets and dearer insurance.
- **Absent owner.** Quality obvious to client. Worst case is a fall.

### 6. Pressure washing

- **Price.** $40 to $100/hr, typical $65 (whatsthedamage [S]); driveway $100 to $300, typical $190 [S]; most jobs $150 to $500 (Airtasker [S]). Used $75/hr ex [E].
- **Billable share 0.60** [A]: one-off jobs, quoting visits, weather.
- **Result.** Loses money as a stand-alone employed service. Useful as an add-on for a crew already on site for gutters or windows.
- **Barriers.** No licence; water run-off rules apply. Capital $8,000 to $20,000.

### 7. Gutter cleaning

- **Price.** Single storey $100 to $280, typical $180; double storey $180 to $450, typical $290 (whatsthedamage [S]). Airtasker median completed job about $220 [S]. Yellow Pages $200 to $600 [S]. Used $130 per billable hour ex, from a $180 job at 1.25 hours [A].
- **Worker.** $38/hr [A], a premium for roof work. Workers compensation 7% [A].
- **Billable share 0.60** [A]: four or five jobs a day in season.
- **Other costs.** $9/hr: van and gutter vacuum [A]. Capital $20,000 to $40,000.
- **Result.** $23.80 a paid hour, 30% gross margin, $8.20 after overheads. The best pure margin of the cheap-to-enter services.
- **Barriers.** No licence. Fall risk is the whole issue: insurers ask about height, and a vacuum-from-the-ground system avoids most of it.
- **Demand.** Repeat yearly or twice yearly, strongly seasonal (autumn leaf fall, pre-bushfire season). Won through Google and letterbox drops. Moderately crowded; several gutter-vacuum franchises exist [A].
- **Absent owner.** Before-and-after photos prove the job. Worst case is a serious fall, which is the worst outcome on this whole list.

### 8. Lawn mowing and garden maintenance

- **Price.** Gardener $45 to $100/hr, typical $65 (whatsthedamage [S]); Bark average $57 [S]; Yellow Pages $45 to $85 [S]; Oneflare state averages NSW $85, VIC $75, QLD $70, WA $65, SA $60 [S]. Medium lawn on a fortnightly plan $60 to $120, typical $75 [S]. Used $90 per on-site hour ex for mowing ($75 lawn in 45 minutes [A]) and $59 for hourly gardening.
- **Worker.** Gardening Award level 2 casual about $33.85 [E]; used $35.
- **Billable share 0.65 mowing, 0.70 gardening** [A], averaged across a year in which winter volume drops by a third or more.
- **Other costs.** $9 to $11/hr: ute, trailer, mowers, fuel, green waste [A]. Capital $25,000 to $45,000.
- **Result.** A tight mowing-only route gets to $6.20 a paid hour, which does not cover overheads. Hourly gardening loses money.
- **Why.** The price is set by owner-operators. Jim's Mowing alone reports over 1,500 franchisees in Australia and New Zealand [S, company claim].
- **Barriers.** No licence for mowing; commercial herbicide spraying needs a chemical-use ticket [A].
- **Absent owner.** Quality obvious. Worst case moderate (thrown stones, machinery injuries).

### 9. Pool servicing

- **Price.** Sources conflict. Finder: routine visits $100 to $250 [S]. Airtasker: standard clean $50 to $130, or $60 to $100/hr, and "about two hours" [S]. Sydney plans $160 to $260 a month fortnightly, $260 to $345 weekly, average plan about $205 a month (whatsthedamage [S]). Used $100 per billable hour ex [E] plus $6 a paid hour of margin on chemicals and parts [A].
- **Worker.** Used $36/hr [A]. No specific award found; likely Miscellaneous Award level 3 ($29.45 base [S]) as the floor.
- **Billable share 0.60** [A]: eight to ten pools a day in summer, less in winter.
- **Other costs.** $8/hr van and testing gear [A]. Capital $30,000 to $50,000 with stock.
- **Result.** $16.20 a paid hour, $3.00 after overheads. Equipment sales and repairs (pumps, chlorinators, filters) are the real profit in this trade and are not in the table.
- **Barriers.** No licence for routine servicing in the four states [A, check]. Building-type repairs over the state thresholds, electrical work and pool safety inspections are licensed.
- **Labour.** Moderately hard; trained technicians are scarce in summer and can leave with a round.
- **Demand.** Recurring weekly to monthly, summer-weighted, sticky customers. Jim's Pool Care reached 160 mobile shops in March 2026 [S, trade press]; Poolwerx and Swimart also have large networks [A].
- **Absent owner.** Water test results are an objective record. Worst case is a chemical injury or a green pool.

### 10. Pest control

- **Price.** General treatment: Sydney $205 to $520; Brisbane $180 to $450; Melbourne $190 to $470; Adelaide average $275 (whatsthedamage [S]). Yellow Pages $350 to $450 for exterior pest and rodent [S]. Termite inspection $250 to $600 (hipages as quoted by Canstar, date unclear [S]); Sydney $290 to $575 [S].
- **Worker.** Award level 2 is only about $26.44 [E]; the market pays far more. Seek ads $35 to $48/hr [S]. Used $36 permanent, $42.10 with leave.
- **Billable share 0.50** [A]: four jobs a day, half an hour between, reports, quieter winters.
- **Other costs.** $14/hr: ute and chemicals [A]. Capital $30,000 to $50,000.
- **Result.** $27.60 a paid hour, 31% gross margin, $9.60 after overheads. R/W 2.14, the strongest on the list.
- **Barriers.** This is the catch.
  - NSW: each technician needs an EPA pest management technician licence [S].
  - VIC: each technician needs a Department of Health licence; one industry document says no company licence is needed [S, weak].
  - QLD: Queensland Health licence, individuals only [S]. Termite chemical work also needs a QBCC licence, which a company holds through a licensed nominee [A, from memory; check].
  - WA: technician licence and the business must be registered with the Department of Health, with vehicle, signage and chemical storage standards [S].
  - An unlicensed owner appears able to own the business in every state as long as every person applying pesticide is licensed, but I did not find a source that says so directly. Confirm with each regulator.
  - Insurance: general pest is easy. Timber pest inspections need professional indemnity cover that is costly and claims-prone [A].
- **Labour.** Hard. Licensed technicians are scarce and are the business; trainees take months to qualify.
- **Demand.** Annual repeat plus one-offs, summer peak, strong commercial contracts (food premises need monthly service). Crowded at the top (Rentokil, Flick, Jim's) and with sole traders.
- **Absent owner.** Clients cannot easily judge quality; call-backs are the signal. Worst case is a missed termite nest or pesticide misuse.

### 11. Mobile car detailing

- **Price.** Full detail $205 to $310 (Airtasker [S]); $120 to $380 by state (Oneflare [S]); about $300 in Sydney (operator [S]). Three to five hours [S]. Used $280 over four hours = $64/hr ex.
- **Result.** Loses money with employees. The earlier review's 1.7 was before travel and gaps; with them it is 1.32.
- **Barriers.** No licence; wash-water rules. Capital $15,000 to $35,000.
- **Absent owner.** Paint damage claims; quality obvious.

### 12. Rubbish removal

- **Price.** $80 to $135 per cubic metre for household rubbish (whatsthedamage [S]); Oneflare average $75 household, $100 commercial [S]; quarter load $120 to $490, typical $330 [S].
- **Revenue per paid hour.** Two people, two 9 cubic metre loads a day at 60% average fill and $105 a cubic metre [A] = about $64 per paid worker hour.
- **Other costs.** Tip fees about 30% of revenue [A] plus $12/hr truck. The Victorian metro landfill levy alone is $177.19 a tonne for 2026-27 [S]; NSW metro levy was $163.20 in 2023-24 [S]; one Queensland council charges $289 a tonne at the gate [S].
- **Result.** Loses about $10 a paid hour at market prices. At $135 a cubic metre and 75% fill it makes about $18 [E].
- **Barriers.** No trade licence. Truck licence class for the vehicle; asbestos, tyres and other controlled waste need permits [A]. Capital $40,000 to $80,000.
- **Demand.** One-off, steady, won on Google the same day. Crowded with franchises and cash operators.
- **Absent owner.** Price is quoted on site by the crew, which invites under-quoting and cash jobs. Illegal dumping is the worst case and the fine lands on the business.

### 13. Removalists

- **Price.** Two movers and a truck $100 to $180/hr, typical $140; another page says $120 to $220, typical $160 (both whatsthedamage [S]); Airtasker $111 to $200, median $116 [S]; Grace $180 to $280 [S, operator, high end]. Used $150 = $68 per worker hour ex.
- **Worker.** Road Transport Award grade 2 or 3, casual $34.39 to $34.79 [S]. Used $36. Weekend penalties are extra and most moves are on Saturdays.
- **Billable share 0.80** [A]: travel is usually charged to the customer.
- **Result.** Break-even before overheads at typical prices. At $180/hr it makes about $11 a paid hour [E].
- **Barriers.** No removalist licence. Truck licence class; goods-in-transit and public liability cover. Capital $50,000 to $90,000.
- **Labour.** Physically hard, high injury rates, high turnover.
- **Absent owner.** Damage claims and no-shows. Needs a strong lead hand on every truck.

### 14. Handyman

- **Price.** $50 to $120/hr, typical $90 (whatsthedamage index, October 2026 [S]); Sydney typical $105 [S]; Airtasker $40 to $90 [S].
- **Worker.** A capable all-rounder costs $40/hr or more permanent [A].
- **Billable share 0.60** [A]: quotes, hardware runs, small jobs.
- **Result.** Loses about $14 a paid hour.
- **Barriers.** Job value caps without a builder's licence: NSW $5,000 [S, NSW Government]; QLD $3,300 [S, QBCC]; VIC $10,000 [S, secondary]; WA $20,000 [S, one secondary source]. Plumbing, electrical and gas work need a licence at any value.
- **Absent owner.** Poor fit: the worker is the product and quality is hard to check.

### 15. Bin cleaning

- **Price.** $13 to $17 a clean on a plan, $37 one-off (Darwin operator [S]); from $6 a bin four-weekly (Illawarra operator [S]). Commercial 1,100 litre bins $22 to $32 plus GST [S].
- **Productivity.** Not sourced. Assumed 10 bins a paid hour on a full route and 5 on a half-built one [A].
- **Result.** Swings from a loss to $50 a paid hour depending on route density. Low confidence.
- **Barriers.** No licence; wastewater disposal rules. Capital $40,000 to $120,000 for a wash unit.
- **Demand.** Recurring but thin: few households pay, and the round must follow council collection days.
- **Absent owner.** One operator and a truck; easy to check. The risk is never reaching density.

### 16. Solar panel cleaning

- **Price.** $150 to $400 a home [S]; up to 10 panels $150 to $200, 11 to 20 panels $200 to $280; $8 to $15 a panel, commercial $5 to $10 (NSW guide [S]); a 200-panel commercial roof about $2.88 a panel per clean [S].
- **Billable share 0.45** [A]: scattered one-off jobs.
- **Result.** Break-even alone. Worth having as an add-on for a gutter or window crew that is already on the roof.
- **Barriers.** No licence for washing; roof-height risk.

### 17. Dog walking and pet sitting

- **Price.** 30-minute walk $25 to $35 typical; Sydney $25 to $45; average $30.62 (Airtasker, Bark, Trusted Housesitters [S]).
- **Result.** Solo walks earn about $30 a paid hour against $39 of labour. Group walks (four dogs [A]) get near break-even. Overnight sitting cannot be staffed under award rates.
- **Barriers.** No licence; councils cap dogs per walker [A].
- **Absent owner.** Does not work. Platforms supply gig sitters at prices an employer cannot match.

### 18. Mobile dog grooming

- **Price.** Small-dog full groom about $80 (Hepper [S]); mobile "around $70 not uncommon", $50 to $120 by state (Airtasker [S]). Salon full groom two to three hours [S]. Used $110 over 1.5 hours for a mobile van [A].
- **Result.** Loses money; skilled groomers cost $38/hr [A] and the fitted van is dear. A wash-only hydrobath round does better but still falls short.
- **Labour.** Good groomers go out on their own.

### 19. Test and tag

- **Price (ex GST).** $3.50 to $9.50 an item for 1 to 50 items; $3.20 to $6 for 51 to 200; $2.10 to $4.95 above 200. Minimum site charge $89 to $250, typical $125 (whatsthedamage, November 2026 [S]; The Local Guys, a franchise, gives similar ranges [S]).
- **Productivity.** Not sourced. Assumed 22 items an hour at $4.50 [A] = $99 an hour on site.
- **Billable share 0.60** [A].
- **Result.** $12.00 a paid hour, break-even after overheads at 1.70. Add-ons priced higher per item (safety switch tests, exit lights, fire extinguisher checks) are what lift it.
- **Barriers.** QLD: a business that tests and tags for others must hold an electrical contractor licence [S, WorkSafe Queensland], which needs a qualified technical person. Other states rely on a "competent person" trained to the standard [A, not confirmed in search]. Capital $8,000 to $15,000 plus a car. Insurance easy.
- **Labour.** Easy: a short course, clean daytime work.
- **Demand.** Business customers, repeat every 3 to 12 months by regulation, no seasonality. Crowded with franchises.
- **Absent owner.** Good fit: every item is logged, results are auditable, worst case is low.

### 20. Line marking

- **Price.** Car park bay re-mark $15 to $45; new set-out $25 to $50; minimum job $250 to $600; day rate for crew and machine $1,200 to $2,800, typical $1,800 (whatsthedamage city pages, which disagree with each other [S, weak]).
- **Result.** Entirely about how many days are booked: break-even at 60%, about $19 a paid hour at 80%.
- **Barriers.** No licence on private land; road work needs traffic management accreditation [A]. Capital $40,000 to $100,000.
- **Labour.** Skilled operator needed; night and weekend work.
- **Absent owner.** Quoting from plans is a skill the owner or a lead hand must hold.

### 21. Air conditioner cleaning (split systems)

- **Price.** $100 to $320 a unit (whatsthedamage [S]); NSW deep clean $180 to $280, basic service $90 to $150 in 30 to 45 minutes [S]; WA chemical coil clean $180 to $380 [S]. Used $140 per billable hour ex [E], allowing for multi-unit discounts.
- **Worker.** Used $36/hr [A]; trained in days, no trade needed for washing only.
- **Billable share 0.50** [A]: three to five units a day, strongly seasonal.
- **Other costs.** $9/hr van, wash kit, chemicals [A]. Capital $20,000 to $35,000.
- **Result.** $19.20 a paid hour, 27% gross margin, $5.20 after overheads.
- **Barriers.** No licence if the refrigerant circuit and wiring are not touched; refrigerant work needs a national handling licence and electrical work an electrician [A, check].
- **Demand.** Yearly repeat, spring and summer peak, strongest in QLD, NT and WA. Landlords and property managers buy in bulk. Specialist franchises exist (HydroKleen, Sanitair) [A].
- **Absent owner.** Before-and-after photos prove the work. Worst case is water in the electronics, a few hundred dollars per claim.

### 22. NDIS domestic assistance

- **Price.** From 1 December 2026: house cleaning $64.59/hr (was $60.10); house or yard maintenance $63.42/hr (was $59.01), national limits [S, ndis.gov.au]. Remote $84.14 and very remote $90.15 on the earlier schedule [S]. GST-free.
- **Worker.** Which award applies is the key question. Domestic help for people with disability in their homes fits the SCHADS home care stream [A, my reading], at about $41.49 casual after the late-2026 rise [E]. A business paying Cleaning Award rates ($33.85) would show a better margin but may be underpaying.
- **Billable share 0.85** [A]: two-hour visits, some travel time claimable.
- **Result.** $12.30 a paid hour on Cleaning Award rates; $3.80 on SCHADS rates. Yard work $3.60.
- **Barriers.** Unregistered providers can serve self-managed and plan-managed participants [S, NDIS Commission]. Mandatory registration is expanding from 1 July 2027 and the scope for household tasks is not confirmed [S]. Worker screening and police checks expected.
- **Demand.** Recurring, weekday, no seasonality, won through support coordinators. Many small providers.
- **Absent owner.** Vulnerable clients raise the stakes; a complaint goes to a federal regulator. Payment depends on plan funding and correct claims.

## Ranking

### Band 1: works with employed labour at market prices

| Service | R/W | Gross margin per paid hr | After overheads | Main condition |
|---|---|---|---|---|
| Pest control (general) | 2.14 | $27.6 | $9.6 | Every technician licensed |
| Gutter cleaning | 2.05 | $23.8 | $8.2 | Fall risk controlled; seasonal |
| Air conditioner cleaning | 1.94 | $19.2 | $5.2 | Enough volume outside summer |

### Band 2: works only with premium pricing, tight routing, add-ons or a subcontract model

| Service | R/W | What makes it work |
|---|---|---|
| Pool servicing | 1.83 | Dense rounds plus equipment sales |
| Carpet and upholstery | 1.82 | Minimum charge, property-manager volume |
| Test and tag | 1.70 | Add-on tests; avoid QLD without a licensed nominee |
| Solar panel cleaning | 1.72 | Only as an add-on to gutters or windows |
| NDIS cleaning and yard work | 1.32 to 1.62 | Depends on which award applies |
| Line marking | 1.78 to 2.37 | 80% of days booked |
| Bin cleaning | 1.62 to 3.21 | Full route density |
| Lawn mowing | 1.67 | Subcontract or franchise-style owner-drivers |
| Removalists | 1.51 | Premium rate of $180/hr or more |
| Rubbish removal | 1.78 (misleading) | $135 a cubic metre and full trucks |
| Commercial office cleaning | 1.28 | Scale or subcontracting |
| End-of-lease cleaning | 1.05 | $600 or more per home, per-job subcontract teams |

### Band 3: does not work for an absent owner

Regular house cleaning (1.18), window cleaning for homes (1.26), pressure washing alone (1.25), hourly garden maintenance (1.18), mobile car detailing (1.32), handyman (1.05), mobile dog grooming (1.32), dog walking and pet sitting (0.89 solo).

## The three strongest candidates

**1. Pest control (general pests first, termites later).** Revenue about $90 per paid hour against a $42 wage: ratio 2.14, gross margin 31%. Yearly repeat customers, commercial contracts that renew monthly, and a licence wall that keeps out casual competitors. An owner without a licence can employ licensed technicians (confirm per state; WA also registers the business).
*Biggest risk:* the licensed technician is the business. If one leaves, a van sits idle for months while a trainee qualifies, and the technician can take customers.

**2. Air conditioner cleaning.** About $70 per paid hour against a $36 wage: ratio 1.94, gross margin 27%. Low capital, a worker trainable in days, photo proof of every job, small worst-case claims, and bulk buyers in property managers.
*Biggest risk:* seasonality. If winter billable share drops from 0.50 to 0.40 the ratio falls to 1.56 and the year only breaks even. It needs a second winter service for the same van.

**3. Pool servicing.** About $66 per paid hour including chemical margin against a $36 wage: ratio 1.83, gross margin 25%, before equipment sales. The most recurring revenue on the list, objective quality records, sticky customers.
*Biggest risk:* the price data conflict (visits quoted from $50 to $250), so the margin could be half or double what is shown. Get three real route price lists before committing.

**Why gutter cleaning is not in the top three despite the second-best margin:** its worst outcome is a worker falling from a roof, with no owner on site. It becomes a strong candidate only with a ground-based vacuum system and a firm no-roof rule, and then mainly as a seasonal partner to another service.

**Honourable mention: test and tag.** Lowest risk and easiest staffing on the list, auditable, business customers, but only break-even at typical per-item prices.

## Pairs that share customers, workers or equipment

| Pair | What is shared | Why it helps |
|---|---|---|
| Pest control + carpet cleaning | Property managers, end-of-lease tenants | Sold as one bond-clean bundle; flea treatment and carpet clean on the same visit |
| Air conditioner cleaning + pest control or carpet | Property managers, landlords, same van class | Fills the air conditioner winter gap |
| Gutter + solar panel + window + pressure washing | Same crew, van, poles and pumps; same households | One exterior-cleaning visit lifts revenue per stop and billable share |
| Pool servicing + air conditioner cleaning | Same households, both summer-heavy | Shared customers but the same seasonal trough, so weaker than it looks |
| Test and tag + exit light and extinguisher checks + commercial cleaning | Same business customers | The cleaning contract opens the door for compliance testing |
| House cleaning + NDIS cleaning | Same workers | NDIS hours pay about $55 per paid hour against $40 privately |
| Lawn mowing + NDIS yard work + gutters | Same crew and ute | NDIS yard hours fill gaps in a mowing route |
| Rubbish removal + removalists + end-of-lease cleaning | Truck, crew, moving households | One customer, three invoices in one week |
| Line marking + pressure washing | Car park and strata owners | Wash before marking |

## Main caveats

1. Billable share and time per job are my assumptions and they decide the ranking. A change of 0.10 moves any service one band.
2. Prices come mostly from cost-guide sites with their own interests; no hipages data was seen. Real quotes from three local operators per service would be much better evidence.
3. Workers compensation rates are assumed, not sourced.
4. The 20% overhead allowance is assumed. A new business with one crew will run higher until it fills its diary.
5. Licence notes marked [A] are from memory and must be checked with the state regulator before acting.
6. The SCHADS and NDIS figures are in the middle of a phased 2026 to 2027 change; recheck after 1 July 2027.
7. The Band 1 margins are thin: $5 to $10 a paid hour after overheads is about $10,000 to $20,000 a year per full-time worker before owner pay.

## Sources

Wages and on-costs
- Fair Work Ombudsman, minimum wages increase from 1 July 2026: https://www.fairwork.gov.au/about-us/workplace-laws/annual-wage-review/annual-wage-review-2026
- Fair Work Commission, Annual Wage Review 2026 decision announcement: https://www.fwc.gov.au/documents/resources/annual-wage-review-2026-decision-announcement.pdf
- Cleaning Award rates 2026-27: https://fairworkmate.com.au/tools/pay-rates/cleaning and https://www.rosterelf.com/guides/award-rates/cleaning-services
- Road Transport Award rates 2026-27: https://fairworkmate.com.au/tools/pay-rates/industry/road-transport and https://www.workstem.com/au/blog/road-transport-award-rates-2026-27-ma000038/
- Furniture removalist classification: https://www.fairwork.gov.au/tools-and-resources/library/K600110_Classification-for-furniture-removalists-in-the-Road-Transport-Award
- Landscaper pay 2026-27: https://pay-calculator-australia.com/job-pay-rates/landscaper/
- Pest Control Award 2025 draft wages: https://web-prd.fwc.gov.au/documents/sites/wage-reviews/2024-25/ma000097-wages-draft-2025.pdf
- Miscellaneous Award rates 2026-27: https://www.rosterelf.com/guides/award-rates/miscellaneous
- SCHADS home care: https://fairworkmate.com.au/tools/pay-rates/industry/home-care and https://employmenthero.com/blog/schads-rates-classification-structure-changes/
- Cleaner pay: https://au.indeed.com/salaries/cleaner-Salaries and https://www.payscale.com/research/AU/Job=Cleaner/Hourly_Rate
- Pest technician pay: https://www.payscale.com/research/AU/Job=Pest_Control_Technician/Hourly_Rate , https://au.jooble.org/salary/pest-control , https://au.seek.com/pest-controller-jobs
- WorkSafe Victoria average premium 1.8%: https://www.worksafe.vic.gov.au/industry-rates-and-key-dates
- icare premium updates (rate freeze): https://icare.nsw.gov.au/employers/premiums/premium-updates
- WorkCover WA 2026-27 recommended rates (returned 403, not read): https://www.workcover.wa.gov.au/resources/rates-fees-payments/

Prices
- House cleaning: https://whatsthedamage.com.au/house-cleaning-cost/ , https://www.bark.com/en/au/cleaners/house-cleaner-cost , https://oneflare.com.au/costs/cleaner , https://www.airtasker.com/au/costs/cleaning/cleaner-cost/ , https://www.maid2match.com.au/cost-of-house-cleaning-in-australia/ , https://www.maidforyou.com.au/blog/cost-cleaning-australia/
- Commercial cleaning: https://www.clean-group.com.au/how-much-does-workplace-cleaning-cost-in-australia , https://whatsthedamage.com.au/commercial-cleaning-cost-australia/ , https://commercialcleaning.au/how-much-does-workplace-cleaning-cost-in-australia/
- Carpet: https://whatsthedamage.com.au/carpet-cleaning-cost/ , https://www.calibrecleaning.com.au/blog/carpet-steam-cleaning-price/ , https://www.yellowpages.com.au/articles/carpet-furniture-cleaning-protection/carpet-cleaning-costs
- Windows: https://whatsthedamage.com.au/window-cleaning-cost/
- Pressure washing: https://whatsthedamage.com.au/pressure-washing-cost/ , https://www.airtasker.com/au/costs/high-pressure-cleaning/pressure-washing-cost
- Gutters: https://whatsthedamage.com.au/gutter-cleaning-cost/ , https://www.airtasker.com/au/costs/gutter-cleaning/gutter-cleaning-cost/ , https://www.yellowpages.com.au/articles/roof-restoration-and-repairs/gutter-cleaning-cost
- Gardening and mowing: https://www.yellowpages.com.au/articles/gardeners/how-much-do-gardeners-cost , https://www.bark.com/en/au/home-improvement-hub/gardener-cost/ , https://whatsthedamage.com.au/lawn-mowing-cost/ , https://oneflare.com.au/costs/gardener
- Pools: https://www.finder.com.au/energy/how-much-does-a-swimming-pool-cost-to-run , https://www.airtasker.com/au/costs/pool-cleaning/pool-cleaning-cost , https://whatsthedamage.com.au/pool-maintenance-cost-sydney/
- Pest: https://whatsthedamage.com.au/pest-control-cost/ , https://www.yellowpages.com.au/articles/pest-control/how-much-does-pest-control-cost , https://www.canstar.com.au/home-loans/termite-treatment-cost
- Car detailing: https://www.airtasker.com/au/costs/car-detailing/car-detailing-cost/ , https://oneflare.com.au/costs/car-detailing , https://starcarwash.com.au/detailing-services , https://schmicko.com.au/sydney/mobile-car-detailing/
- Rubbish removal: https://whatsthedamage.com.au/rubbish-removal-cost/ , https://oneflare.com.au/costs/rubbish-removal
- Removalists: https://whatsthedamage.com.au/removalist-cost/ , https://www.airtasker.com/au/costs/removals/removalists-cost , https://www.grace.com.au/removalist-costs-australia/ , https://www.canstar.com.au/home-loans/removalist-cost/
- Handyman: https://whatsthedamage.com.au/price-index/2026-10/ , https://whatsthedamage.com.au/handyman-cost-sydney/ , https://www.airtasker.com/handyman/price/handyman-cost
- Bin cleaning: https://wheeliecleanbinsnt.squarespace.com/packages , https://localsearch.com.au/find/bin-cleaning/windang-nsw
- Solar panels: https://www.thequoteyard.com.au/services/solar-panel-cleaning-cost-2026-nsw , https://www.airtasker.com/au/costs/solar-panel-cleaning/solar-panel-cleaning-cost , https://www.energymatters.com.au/renewable-news/how-much-does-solar-panel-cleaning-cost-factors-to-consider/
- Dog walking: https://www.airtasker.com/au/costs/dog-walking/dog-walking-cost , https://www.bark.com/en/au/dog-walking/cost-of-a-dog-walker
- Dog grooming: https://articles.hepper.com/au/cost-of-dog-grooming-australia/ , https://www.airtasker.com/au/costs/mobile-dog-grooming/mobile-dog-grooming-cost
- Test and tag: https://whatsthedamage.com.au/test-and-tag-cost-australia/ , https://thelocalguystestandtag.com.au/blog/test-and-tag-price-list/
- Air conditioner cleaning: https://whatsthedamage.com.au/air-conditioner-service-cost/ , https://www.thequoteyard.com.au/services/air-conditioning-servicing-nsw
- Line marking: https://whatsthedamage.com.au/line-marking-cost-australia/
- NDIS price rise 1 December 2026: https://www.ndis.gov.au/news/11733-ndis-price-increase-1-december-2026-gender-based-undervaluation-priority-awards-review
- Tip fees and levies: https://epa.vic.gov.au/waste-levy , https://www.epa.nsw.gov.au/Your-environment/Waste/waste-levy/levy-regulated-area-and-levy-rates , https://www.qld.gov.au/environment/circular-economy-waste-reduction/disposal-levy/about/levy-rates

Licences and market
- NSW pest licence: https://www.epa.nsw.gov.au/Your-environment/Pesticides/pesticide-use-nsw/engaging-a-pest-management-technician
- VIC pest licence: https://health.vic.gov.au/environmental-health/pest-control-legislation-and-licensing
- QLD pest licence: https://ablis.business.gov.au/service/qld/pest-management-technicians-licence/41001
- WA pest licence and business registration: https://www.health.wa.gov.au/Articles/N_R/Pest-industry-licensing-and-registration
- QLD test and tag: https://www.worksafe.qld.gov.au/news-and-events/newsletters/esafe-newsletters/esafe-editions/esafe-electrical/2023-newsletters/may-2023/testing-and-tagging-update
- NSW minor trade work threshold: https://www.nsw.gov.au/business-and-economy/licences-and-credentials/building-and-trade-licences-and-registrations/minor-trade-work
- QBCC licence threshold: https://qbcc.qld.gov.au/licences/start-your-career/when-you-need-licence
- VIC and WA thresholds (secondary): https://www.upcover.com/blog/what-can-a-handyman-do-without-a-licence-in-australia
- NDIS unregistered providers: https://www.ndiscommission.gov.au/providers/unregistered-providers
- NDIS mandatory registration expansion: https://www.ndis.gov.au/news/crackdown-sales-ndis-businesses-mandatory-registration-set-expand-1-july
- Jim's Group division sizes (company claims): https://jims.net/?p=293190 ; pool shops: https://www.splash.online/articles/jims-pool-care-reaches-160-australian-mobile-pool-shops
- IBISWorld industry pages (figures paywalled): https://www.ibisworld.com/australia/industry/commercial-cleaning-services-in-australia/574/ , https://www.ibisworld.com/australia/industry/gardening-services-in-australia/676/
