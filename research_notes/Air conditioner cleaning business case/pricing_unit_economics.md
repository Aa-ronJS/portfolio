# Pricing and unit economics of an air conditioner cleaning business in Australia (late 2026)

Research date: 26 December 2026. All prices are AUD. "Sourced" means read on the page named; "snippet" means seen only in a search-result summary because the page itself could not be opened; "estimated" means calculated from a sourced figure; "assumed" means my own input with no source found. The model script is at `/tmp/claude-0/s/665436191004/scratchpad/model.py` (temporary; every input and result is reproduced below).

**Verdict on the claim tested.** The screen's revenue figure (about $70 per paid field hour ex GST) is not the weak point: my expected case gives $66 per paid hour and $76 per hour actually worked. The weak points are on the cost side and in what "gross margin" leaves out.

- Fully loaded labour at the wages job ads offer ($38/h) is about $44 per paid hour and $51 per hour actually worked, not $36.
- After van, chemicals, equipment and card fees, gross margin in the expected case is about **$9 per paid hour (13%)**, not $19 (27%).
- After marketing and a thin overhead, the expected one-van employer case **loses about $11,000 a year** before any owner salary.
- The claimed weak-winter ratio of 1.56 (revenue to wage) corresponds to about 2.6 units a day at $165, which is my *expected* winter, not a weak one. A weak winter (1.5 units a day) gives 0.86 against the bare wage and 0.64 against loaded labour.
- A 27% margin with an employed technician is reachable only at about 5.5 to 6 units a day all year, which is what a 15-year-old business with a 4,900-client database appears to do. It is not a start-up number.

---

## 1. Actual advertised prices and typical ticket per visit

### Takeaway
Advertised split-system deep-clean prices cluster at about $150 to $250 including GST for the first unit and $100 to $200 for each extra unit, with a cheap "standard/basic" tier at $69 to $110 used as a hook and electricians at $360 to $385. A blended realised price of about $165 ex GST per indoor unit is a fair expected figure; nothing found gives a measured units-per-visit number, so 1.6 units a visit is an assumption.

### Cited Findings

Operator price table (all seen 26 Dec 2026; "page date" is the date the page itself carries).

| # | Operator | Type | City | First split (deep clean) | Additional units | Other prices | GST | Page date | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | SEQ Air Care | Independent | Brisbane | $149 | $99 each | Outdoor unit $49; "WINTER" promo gives free outdoor clean | Not stated | 4 Aug 2026 | Sourced [link](https://seqaircare.com.au/blogs/our-blog/how-much-does-air-conditioner-cleaning-cost-in-brisbane-and-is-a-deep-clean-worth-it) |
| 2 | AirCon-Men | Independent | Brisbane | $185 | $150 each for 3+ | Basic clean $110; ducted $330 (up to 4 outlets, then $15 each); outdoor $50; no call-out fee | Inc | Undated, live | Sourced [link](https://airconmen.com.au/) |
| 3 | Faze Electrical | Electrician | Brisbane | $363 | 2 for $599.50; 3 for $836; 4 for $1,072.50 | Ducted service and coil clean $621.50 | Inc | 1 Nov 2026 | Sourced [link](https://www.fazeelectrical.com.au/aircon-deep-clean-cost-brisbane/) |
| 4 | Complete Air-Con Cleaning | Independent | Brisbane, Gold Coast, Logan, Ipswich | Standard from $95; premium from $180 | Not listed | Cassette $350; ducted $265 single storey, $365 double | Ex (add 10%) | (c) 2026 | Sourced [link](https://www.completeairconcleaning.com.au/) |
| 5 | Sun City Air | Independent | Brisbane | $220 to $350 | $180 to $280 per indoor unit | Ducted $300 to $450; cassette $280 to $400 | Inc | (c) 2026 | Sourced [link](https://suncityair.com.au/services/air-conditioner-cleaning-brisbane/) |
| 6 | Fallon Solutions | Large trade company | Brisbane | "$198 Air Conditioning Filter Clean" | Not listed | $60 off first service for new customers (code WEB60) | Not stated | Live | Sourced [link](https://fallonsolutions.com.au/air-conditioning/air-conditioning-cleaning) |
| 7 | Pure Clean Air | Independent | Brisbane | $119 per unit | Not seen | | Not seen | Undated | Snippet only [link](https://cdn.oneflare.com.au/b/pure-clean-aircon-services) |
| 8 | HydroKleen Gold Coast North | Franchise | Gold Coast | "AUD 150 - AUD 170" typical job | Not seen | | Not seen | Undated directory profile | Snippet only [link](https://www.houzz.co.uk/pro/webuser-904741/hydrokleen-gold-coast-north) |
| 9 | The Guy Service Group (AC Cleaning Guys) | Independent | Sydney | $249 + GST | 2nd $199 + GST; 3rd and 4th $189 + GST each | Ducted return-air package $349 + GST; exhaust fan $75 to $150 + GST | Ex | "Updated December 2026" | Sourced [link](https://theguyservicegroup.com/aircon-cleaning-cost-sydney-guide/) |
| 10 | Eco Aircon Cleaning | Independent | Sydney | $249 + GST | 20% off each additional | Ducted from $350 + GST; outdoor condenser $149 + GST | Ex | 9 Sep 2026 | Sourced [link](https://ecoairconcleaning.com.au/aircon-cleaning-cost-sydney/) |
| 11 | Ample Air | Air-conditioning contractor | Penrith and Blue Mountains | $385 | "Discounts apply for multiple systems" | Ducted and cassette $484 | Inc | Modified 30 Nov 2026 | Sourced [link](https://ampleair.com.au/air-conditioning-service-repairs/air-conditioner-deep-cleaning-service/) |
| 12 | Sanitair (national) | Franchise | National | "standard aircon clean and sanitise from $69" | | "70 Locations Australia Wide" | Not stated | Live | Sourced [link](https://www.sanitair.com.au/) |
| 13 | Sanitair Perth | Franchise | Perth | Standard from $89; premium deep clean from $199 (the same page's FAQ says $169) | "discounted rates available" | | Not stated | Live | Sourced [link](https://www.sanitair.com.au/air-con-cleaning/perth) |
| 14 | My Cleaner Mate | Independent | Perth | $209 (FAQ on same page says $230) | $189 each (FAQ says $210) | Outdoor $55; gel $25; cassette $330 first, $290 additional; ducted from $430; evaporative from $330 | Inc | Undated; newest review 21 Dec 2026 | Sourced [link](https://mycleanermate.com.au/air-conditioner-cleaning-perth/) |
| 15 | Advanced Clean Air | Independent | Darwin | Deluxe $198 (includes outdoor coil); standard $187; FAQ says $165 | Deluxe $165 each for 3+; standard $154; FAQ $132 for 2+ | Cassette $275 to $330 | Not stated | Undated; newest article on page July 2019 | Sourced, possibly stale [link](https://www.aircondarwin.com.au/cleaning) |
| 16 | Electrodry | National franchise | Adelaide | $199 "from $299" (promotional strike-through) | $179 each | External unit included if at ground level | Not seen | Not seen | Snippet only; site returned 403 [link](https://www.electrodry.com.au/adelaide/air-conditioner-cleaning/) |
| 17 | Aircon Cleaning Adelaide | Independent | Adelaide | $229 | $189 each | Optional external unit $50 | Not seen | Not seen | Snippet only; host did not resolve [link](https://aircon-cleaning.com.au/adelaide/) |
| 18 | Adelaide Air Con Cleaning | Independent | Adelaide | From $160 + GST | "multi-unit discounts" | | Ex | Not seen | Snippet only; host did not resolve [link](https://www.adelaideairconcleaning.com.au/split-system-aircon-cleaning/) |
| 19 | Mr Duct Cleaning | Independent | Melbourne | $180 | 2nd $160; 3rd $150; 4th onward $140 | Outdoor unit included | Inc | "2026 price guide" | Snippet only; page returned empty [link](https://www.mrductcleaning.com.au/split-system-cleaning-cost-guide/) |

Aggregators and guides (not operator prices):
- Split service and clean $100 to $320 per unit nationally, typical $200; ducted $200 to $550, typical $330; GST included; "checked December 2026". City bands: Sydney, Melbourne, Perth $105 to $335; Brisbane and Darwin $100 to $320; Adelaide $92 to $295; Cairns and Townsville $110 to $345 — [WhatsTheDamage](https://whatsthedamage.com.au/air-conditioner-service-cost/)
- A much lower calculator band: one split $75 to $140 depending on city, three splits $200 to $370, ducted $270 to $505, cassette about $145 (range $130 to $200); about 18% discount on each unit after the first; mould about 25% more; same-day 20% more — [Cleaning Search calculator](https://cleaningsearch.com.au/tools/aircon-cleaning-calculator). This conflicts with the operator pages above, which are mostly well above it.
- Brisbane survey of six unnamed operators: deep clean $150 to $215 per unit, additional unit $125 to $150, cassette from about $385, ducted single storey $160 to $330, outdoor $30 to $60, "quick" clean $90 to $110; published 8 Apr 2026, updated Oct 2026 — [Aircon Clean Quotes](https://airconcleanquotes.com.au/cost-to-clean-aircon-brisbane/)
- "Most metro areas range from $120–$200 per unit" — [HVAC Shop](https://www.hvacshop.com.au/blogs/hvac-news/start-an-ac-cleaning-business-hvac-shop-australia)
- HydroKleen's own benchmark is "$140 – $250 AUD per clean" (2021 licensing pack, seen in search summary) — [HydroKleen information package](https://hydrokleen.com.au/wp-content/uploads/2021/06/Hydrokleen-Information-Package.pdf)
- Marketplace floor: Airtasker Brisbane shows a median of $287 per task (low $228, high $337), but individual completed tasks run $50 to $100 for one unit and $150 to $200 for two units (dates May 2023 to Jun 2026) — [Airtasker Brisbane](https://www.airtasker.com/au/services/aircon-cleaning/brisbane)

### Inferences
- Converted to ex GST, first-unit deep-clean prices from the 13 operators with a clear deep-clean price are roughly: $135 (SEQ, if inc GST), $150 to $180 (Darwin), $164 (Mr Duct), $168 (AirCon-Men), $180 (Complete; Electrodry promo), $181 to $199 (Sanitair Perth premium, if inc GST), $190 (My Cleaner Mate), $208 (Aircon Cleaning Adelaide), $249 (both Sydney independents), $330 to $350 (the two electrical or air-conditioning contractors). The middle of the specialist-cleaner pack is about $170 to $190 ex GST for the first unit and about $140 to $170 for extra units.
- Estimated blended price per indoor unit at 1.6 units a visit: budget operator about $118 to $125; mid-market about $160 to $165 (first $172 + 0.6 x $145 = $259 a visit, $162 a unit, plus a few dollars of outdoor-unit add-ons); Sydney premium about $215 to $230. These are the low, expected and high prices used in the model.
- Electricians charge roughly double the specialists and allow twice the time per unit, so they are not the comparison set for a cleaning-only van.
- The $69 to $110 "standard" tier is a filter-and-surface clean. It works as an advertised entry price, and it pulls the realised average down for any operator who sells many of them.
- Promotions seen: winter free-outdoor-unit code (SEQ), a $299-to-$199 strike-through (Electrodry), $60 off for new customers (Fallon). Discounting is concentrated in winter.

### Gaps
- **Units per visit is not published anywhere I could find.** The only evidence is weak: Airtasker Brisbane tasks with a stated count were 1, 1, 2, 2 and 2 units, and most operators publish 2-, 3- and 4-unit bundle prices. 1.6 units per visit is assumed.
- No operator publishes a call-out minimum; AirCon-Men states there is none. The first-unit premium ($20 to $50 over the extra-unit price) is the de facto minimum.
- Could not read: Electrodry (403), Seek job and business pages (403), commercialrealestate.com.au (403), mrductcleaning.com.au (empty), hydrokleen.com.au home page (empty). `aircon-cleaning.com.au` and `www.adelaideairconcleaning.com.au` did not resolve in this session; they would need to be allowed in the session's network settings, or may not exist under those names.
- A site at `sanitair.vercel.app` shows Sanitair premium prices of $189 to $219 by branch. It is not Sanitair's own domain, so I have not used it.
- Melbourne and Adelaide prices rest on search snippets only.

---

## 2. Real time per job and jobs per day

### Takeaway
Operators' own statements put a split deep clean at 45 to 60 minutes on the tools, with some allowing 60 to 90 minutes and electricians 90 to 120. With set-up and travel, one technician's hard ceiling is about 5 to 6 indoor units a day; HydroKleen's own pitch of "5 to 8, average 6.5" is a fully booked day with no gaps, not an annual average.

### Cited Findings
- "I generally allocate about 45 minutes for each indoor split system and about 15 minutes for each outdoor unit add-on" — [SEQ Air Care, 4 Aug 2026](https://seqaircare.com.au/blogs/our-blog/how-much-does-air-conditioner-cleaning-cost-in-brisbane-and-is-a-deep-clean-worth-it)
- Deep clean about 60 minutes; basic clean about 30 minutes — [AirCon-Men](https://airconmen.com.au/)
- "Every clean takes approximately 1 hour per unit" — [Sanitair Perth](https://www.sanitair.com.au/air-con-cleaning/perth)
- "Most standard split system cleans take around 60–90 minutes per unit" — [My Cleaner Mate, Perth](https://mycleanermate.com.au/air-conditioner-cleaning-perth/)
- "Allow 1.5 to 2 hours per indoor unit" (electrician's service and clean with pressure check) — [Faze Electrical, Nov 2026](https://www.fazeelectrical.com.au/aircon-deep-clean-cost-brisbane/)
- Thorough single split clean 45 to 60 minutes; quick tier about 30 minutes; 15 to 20 minutes is called a "red flag" — [Aircon Clean Quotes, Oct 2026](https://airconcleanquotes.com.au/cost-to-clean-aircon-brisbane/)
- "About 30 to 45 min per unit" — [Cleaning Search calculator](https://cleaningsearch.com.au/tools/aircon-cleaning-calculator)
- HydroKleen's return-on-investment worksheet: "Allow 1 hour per clean or 30 mins if two Technicians"; "We would expect this person to be carrying out 5 to 8 cleans per day, so let's use an average of 6.5 cleans per day. (We have many vans doing 15 to 20 cleans per day with two technicians.)" — [HydroKleen Global information package, 2021 (PDF read in full)](https://hydrokleen.com.au/wp-content/uploads/2021/06/Hydrokleen-Information-Package.pdf)
- Demand is seasonal: cleaning is recommended "ideally before summer" ([AirCon-Men](https://airconmen.com.au/)); a contractor reports significant service delays in summer ([Ample Air](https://ampleair.com.au/air-conditioning-service-repairs/air-conditioner-deep-cleaning-service/)); an operator runs a "WINTER" discount code ([SEQ Air Care](https://seqaircare.com.au/blogs/our-blog/how-much-does-air-conditioner-cleaning-cost-in-brisbane-and-is-a-deep-clean-worth-it)).

### Inferences
- Capacity arithmetic for a 7.6-hour paid day, with 20 minutes of set-up, pack-down and payment per visit (assumed) and 25 minutes of driving per visit (assumed), at 1.6 units a visit:
  - 60 minutes a unit: 1.6 x 60 + 20 + 25 = 141 minutes a visit, so 3.2 visits and **5.2 units** a day with zero gaps.
  - 45 minutes a unit: 117 minutes a visit, so 3.9 visits and **6.2 units** a day.
- HydroKleen's 6.5 a day therefore assumes every slot is filled and the faster job time. It is an equipment seller's figure and excludes cancellations, no-shows, rain, call-backs, and the first and last drive of the day.
- Scenario inputs used (units per working day, assumed from the ceiling above): summer low 3.5, expected 4.5, high 5.5; winter low 1.5, expected 2.5, high 4.0. Half the working days are treated as summer and half as winter.
- 15 to 20 cleans a day needs two technicians and bulk sites (hotels, apartment blocks, schools), which is commercial contract work, not household jobs.

### Gaps
- No franchise states jobs per day or revenue per van to prospective Australian franchisees on a page I could open; Sanitair's franchise FAQ answers on weekly earnings were collapsed and unreadable.
- No Reddit, Whirlpool or trade-forum thread with an operator's real daily count was found. The winter drop-off is therefore assumed, not measured. In the tropics (Darwin, Cairns, Townsville) the seasonal swing should be smaller and in Melbourne larger; no data found either way.
- Set-up time and drive time are assumptions.

---

## 3. Revenue per van per year from franchise and sale material

### Takeaway
The only hard number found is a sold Gold Coast owner-operated business: $244,641 turnover, adjusted owner earnings over $154,000, asking $120,000 to $149,000, with a database of 4,900 clients built since 2010. Franchise claims ("$6,500 per week", "solid six figure incomes") are potential or income statements with no supporting data.

### Cited Findings
- Gold Coast, established 2010, marked sold: "Last years Takings $244,641"; "Owners income Adjusted PEBITDA over - $154,000"; asking "$120,000 + sav"; "database of 4,900+ residential and commercial clients"; "Territory covers 150,000 dwellings"; leads from "annual database reminders, website enquiries and national 1300 number"; Monday to Friday hours — [Bsale listing 678824](https://bsale.com.au/listing/cleaning-air-conditi-qld-678824). A second site showed the same business at $149,000 (search summary).
- HydroKleen Mackay resale headline: "DO YOU WANT TO HAVE THE POTENTIAL TO EARN UPWARDS OF $6,500 PER WEEK? Many of our Franchisees do this and more." (search summary; the listing page itself no longer shows) — [Bsale](https://bsale.com.au/listing/mackay-qld--hydrokleen-mackay-qld-609016)
- Sanitair: "Most established franchisees are now earning solid six figure incomes"; top "man in a van" operators "earning in excess of $200,000.00 PA"; "one low fixed weekly franchise fee" and no percentage of turnover; "65+ established franchises" — [Sanitair franchise page](https://www.sanitair.com.au/franchise)
- Purify Air Con Cleaning, North Lakes (franchise resale, established 2016): asking $195,000, turnover and profit not disclosed, one branded Renault Trafic on lease, 170+ Google reviews — [Bsale listing 657512](https://bsale.com.au/listing/profitable-air-condi-brisbane-qld-657512)
- Brisbane franchise resale: asking $199,000, "approximately 9,000 clients", revenue and profit undisclosed — [Business2Sell](https://www.business2sell.com.au/businesses-details/profitable-franchise-ac-cleaning-and-maintenance-business.php). Search summaries showed the same or a similar listing elsewhere at $299,000 and $430,000.
- HydroKleen: 2015 article gives investment "$60,000 to $100,000" and "25 franchisees Australia-wide" — [Inside Franchise Business, 28 Oct 2015](https://franchisebusiness.com.au/hydrokleens-man-in-a-van-model/). Its equipment package alone is $21,987 to $22,000 with product cost of "$.50c AUD" per clean — [HydroKleen information package, 2021](https://hydrokleen.com.au/wp-content/uploads/2021/06/Hydrokleen-Information-Package.pdf). Search summaries also showed a Cairns North resale at $89,900 including a van, and another listing with a $64,500 franchise fee and 6% royalties; neither page could be opened.

### Inferences
- Gold Coast sale, estimated: $244,641 at $165 a unit over 225 working days is 6.6 units a day if the turnover is ex GST, or 6.0 a day if it includes GST. That is at or above the one-technician ceiling in section 2, so the owner either works more than 38 hours and 45 weeks, has a helper, or sells higher-ticket work. The listing does not say.
- Its owner-earnings margin is 63% ($154,000 / $244,641). That is before any wage for the person doing the cleaning.
- The sale price was about 0.8 to 1.0 times one year of owner earnings. Buyers are pricing it as a job, not as a business that runs under management.
- "$6,500 per week" is $171 per paid hour on a 38-hour week, or about 8 units a day at $165. That is above the single-technician ceiling; it is a peak-week or two-person figure.
- Two franchise databases (4,900 clients after 15 years; 9,000 clients) show where steady volume comes from: annual reminders to past customers. A new van has no database.

### Gaps
- No franchise disclosure document or earnings table was obtainable. No listing states vans, staff, hours or jobs per week.
- Whether listed turnover figures include GST is not stated.
- Seek Business and commercialrealestate.com.au listings returned 403 and were not read.

---

## 4. Costs

### Takeaway
The wage is the cost that sinks the claim: job ads for this exact role offer $35 to $45 an hour, well above the award, and with super, workers compensation and paid leave that is about $51 per hour actually worked. The van adds about $9 per paid hour; chemicals and equipment are trivial.

### Cited Findings
Wages
- Cleaning Services Award 2020 (MA000022) from 1 July 2026: Level 1 $27.08, Level 2 $27.97, Level 3 $29.45 an hour full-time; casual $33.85, $34.96, $36.81 — [Fair Work pay guide, published 24 Jun 2026 (seen via search summary)](https://calculate.fairwork.gov.au/payguides/fairwork/ma000022/pdf); secondary confirmation [RosterElf](https://www.rosterelf.com/guides/award-rates/cleaning-services)
- Job ads, 2026 (search summaries of Seek listings; Seek itself returned 403): "Air Conditioning Trades Assistant / Cleaning Technician", Brendale QLD, $35 to $45 an hour, company vehicle, no HVAC experience needed; experienced air-con cleaner, Coomera QLD, $37 to $40 an hour plus super, paid travel and vehicle costs; HVAC cleaning team leaders up to $45 an hour plus super and vehicle; duct cleaning technician $35 to $40 an hour — [Seek search pages](https://au.seek.com/air-conditioning-cleaning-jobs/in-New-South-Wales-NSW), [Seek HVAC cleaning](https://www.seek.com.au/hvac-cleaning-jobs)
- Sanitair advertises a technician role with company vehicle and full training (no rate shown) — search summary of [Seek](https://au.seek.com/sanitation-jobs/remote)

Vehicle
- ATO cents-per-kilometre rate for 2026-27 is 91 cents, covering depreciation, registration, insurance, servicing and fuel — [ATO](https://www.ato.gov.au/individuals-and-families/income-deductions-offsets-and-records/deductions-you-can-claim/work-related-deductions/cars-transport-and-travel/motor-vehicle-and-car-expenses/expenses-for-a-car-you-own-or-lease/cents-per-kilometre-method)
- Franchise resales bundle a sign-wrapped VW Caddy or a leased Renault Trafic — [Bsale 657512](https://bsale.com.au/listing/profitable-air-condi-brisbane-qld-657512)

Equipment and chemicals
- Hydrocell kit (wash bag, 17-litre portable pressure washer, wand): $883 to $1,231 on sale; with 12 bottles of coil cleaner $1,558 — [Cool Tools](https://www.cooltools.net.au/collections/cleaning-kits)
- Hydrocell 18-litre or battery kit $1,199.99; kit with 12 coil cleaners $1,605.95; heavy-duty "Tradie Bag" $539.99; cassette bag $546.95; SpeedClean cassette bib $473.95; basic reusable bags about $50 (10 to 15 uses) — [HVAC Shop](https://www.hvacshop.com.au/collections/air-conditioner-cleaning-bags)
- HydroKleen full branded equipment package $21,987; cleaning agent "$.50c AUD" per clean — [HydroKleen information package, 2021](https://hydrokleen.com.au/wp-content/uploads/2021/06/Hydrokleen-Information-Package.pdf)
- "You don't need heavy equipment or complex licensing for basic cleaning work" — [HVAC Shop](https://www.hvacshop.com.au/blogs/hvac-news/start-an-ac-cleaning-business-hvac-shop-australia)

Marketing
- No Australian cost-per-lead figure for this trade was found. US benchmarks only: home services average cost per lead US$66.02, air conditioning US$89.12 (2023) — [LocalIQ](https://localiq.com/blog/home-services-search-advertising-benchmarks/)

### Inferences
Cost inputs used in the model (per van, per year):

| Item | Value | Basis |
|---|---|---|
| Wage | $38.00/h x 1,976 paid hours = $75,088 | Estimated: lower-middle of advertised $35 to $45 |
| Super 12% | $9,011 | Assumed statutory rate; not fetched this session |
| Workers compensation 3% | $2,253 | Assumed; varies by state and industry class |
| Leave loading 17.5% on 4 weeks | $1,011 | Assumed (award-style loading) |
| **Loaded labour** | **$87,362 = $44.21 per paid hour = $51.09 per hour worked** | 45 working weeks (52 less 4 annual leave, 2 public holidays, 1 personal leave) = 1,710 hours |
| Van fixed (finance or depreciation, insurance, registration, servicing) | $13,500 | Assumed |
| Fuel and running | $9 a visit | Assumed |
| Van total at expected volume | about $17,900 | Cross-check: about 20,000 km x 91c = $18,200 |
| Equipment | $2,000 a year | Estimated: about $4,000 of kit (Hydrocell kit, spare bags, cassette bag, wet vacuum, ladders, PPE) replaced every two years |
| Chemicals and consumables | $4 a unit | Assumed; HydroKleen claims 50 cents for cleaning agent alone |
| Card and payment fees | 1.65% of ex-GST revenue | Assumed 1.5% of GST-inclusive takings |
| Marketing | $40 per booked visit (range $20 to $70) | Assumed; no Australian source |
| Overhead, one van | $9,000 | Assumed: job software about $1,000, phone $600, public liability about $1,200, accounting $3,000, uniforms, storage and sundries |

- The claim's "$36 wage" matches the casual Level 3 award rate ($36.81) or the bottom of advertised rates. As a cost it is understated either way: a casual gets no paid leave but is only paid when rostered, while a permanent employee at $36 costs $41.88 per paid hour and about $48.40 per hour worked once super, workers compensation and leave are added.
- The claimed cost base of about $51 per paid hour ($70 less $19) is about $6 an hour short of my direct costs ($44.21 labour + about $9.07 van + about $3.70 chemicals, equipment and fees = about $57), and it excludes marketing (about $10 per paid hour) and overhead (about $4.55).

### Gaps
- **Which award applies is not settled.** The Cleaning Services Award covers contract cleaning; a technician who dismantles, washes and reassembles air conditioners might instead fall under the Miscellaneous Award or a trades award. I could not open the award text (the Fair Work page timed out). The question matters little in practice because market rates are $8 to $15 above any of the award minimums.
- Workers compensation rate, vehicle costs, insurance, software and accounting are assumed, not quoted.
- Marketing cost per booked job is the least supported input in the whole model.

---

## 5. The model

### Takeaway
One employed technician in one van breaks even at about 3.9 indoor units per working day (about 19.5 units or 12 visits per working week) at $165 a unit. The expected case, 3.5 a day averaged over the year, loses about $11,000 before any owner salary; three vans with an office person lose about $106,000 at the same utilisation and only break even at about 4.7 units per van per day.

### Cited Findings
Inputs come from sections 1, 2 and 4. Sourced anchors: prices — [operator pages listed in section 1](https://airconmen.com.au/); job time and the 6.5-a-day ceiling — [HydroKleen information package](https://hydrokleen.com.au/wp-content/uploads/2021/06/Hydrokleen-Information-Package.pdf); wages — [Seek ads](https://www.seek.com.au/hvac-cleaning-jobs); mature-business turnover — [Bsale 678824](https://bsale.com.au/listing/cleaning-air-conditi-qld-678824).

### Inferences

**Per job (expected: one visit, 1.6 units, $165 a unit ex GST)**

| Line | Amount |
|---|---|
| Revenue | $264.00 |
| Chemicals (1.6 x $4) | $6.40 |
| Card fees (1.65%) | $4.36 |
| Fuel and running | $9.00 |
| Marketing | $40.00 |
| Contribution before labour and fixed costs | $204.24 ($127.65 a unit) |
| Technician time on the visit at 141 minutes x $51.09/h | $120.06 |
| Left to cover idle time, van fixed costs and overhead | $84.18 |

**Per day and per week (revenue only; $165 a unit, 7.6 paid hours)**

| Units a day | Revenue a day | Revenue per paid hour that day | Revenue a week | Ratio to loaded labour ($51.09) | Ratio to bare $38 wage | Ratio to $36 wage |
|---|---|---|---|---|---|---|
| 1.5 (weak winter) | $247.50 | $32.6 | $1,238 | 0.64 | 0.86 | 0.90 |
| 2.5 (expected winter) | $412.50 | $54.3 | $2,063 | 1.06 | 1.43 | 1.51 |
| 3.5 (weak summer; annual expected average) | $577.50 | $76.0 | $2,888 | 1.49 | 2.00 | 2.11 |
| 4.0 (strong winter) | $660.00 | $86.8 | $3,300 | 1.70 | 2.29 | 2.41 |
| 4.5 (expected summer) | $742.50 | $97.7 | $3,713 | 1.91 | 2.57 | 2.71 |
| 5.5 (strong summer) | $907.50 | $119.4 | $4,538 | 2.34 | 3.14 | 3.32 |

Daily direct cost for comparison: loaded labour $51.09 x 7.6 = $388, plus van fixed $60, so about $450 a working day before chemicals, marketing and overhead. A winter day at 2.5 units ($412.50) does not cover it.

**Per year, one van, employed technician (225 working days, half summer and half winter)**

| | Low utilisation (3.5 / 1.5), $165 | Expected (4.5 / 2.5), $165 | High utilisation (5.5 / 4.0), $165 | Mature database (6 / 6), $165 |
|---|---|---|---|---|
| Units | 562 | 788 | 1,069 | 1,350 |
| Visits | 352 | 492 | 668 | 844 |
| Revenue ex GST | $92,812 | $129,938 | $176,344 | $222,750 |
| Revenue per paid hour (1,976) | $47 | $66 | $89 | $113 |
| Revenue per hour worked (1,710) | $54 | $76 | $103 | $130 |
| Loaded labour | $87,362 | $87,362 | $87,362 | $87,362 |
| Van | $16,664 | $17,930 | $19,512 | $21,094 |
| Chemicals | $2,250 | $3,150 | $4,275 | $5,400 |
| Equipment | $2,000 | $2,000 | $2,000 | $2,000 |
| Card fees | $1,531 | $2,144 | $2,910 | $3,675 |
| **Gross margin** | **-$16,995 (-18%)** | **$17,352 (13.4%)** | **$60,285 (34%)** | **$103,219 (46%)** |
| Gross margin per paid hour | -$8.60 | $8.78 | $30.51 | $52.24 |
| Marketing ($40 a visit) | $14,062 | $19,688 | $26,719 | $33,750 |
| **Contribution after marketing** | -$31,057 | -$2,336 | $33,567 | $69,469 |
| Overhead | $9,000 | $9,000 | $9,000 | $9,000 |
| **Profit before owner salary** | **-$40,057** | **-$11,336** | **$24,567** | **$60,469** |

With price moving as well as volume: a budget operator at $125 a unit, low utilisation and $60 marketing a visit loses $69,217 on $70,312 of revenue; a premium operator at $215, high utilisation and $25 marketing makes $87,142 on $229,781.

The claimed $70 per paid field hour equals $138,320 a year, or 838 units, or 3.7 units per working day. So the revenue claim sits just above my expected case; it is the costs that were understated.

**Break-even, one van**
- Fixed costs: labour $87,362 + van fixed $13,500 + equipment $2,000 + overhead $9,000 = $111,862.
- Variable cost per unit: chemicals $4.00 + fees $2.72 + marketing $25.00 + fuel $5.63 = $37.35. Contribution per unit: $165 - $37.35 = $127.65.
- Break-even: $111,862 / $127.65 = **876 units a year = 19.5 units (12.2 visits) per working week = 3.9 units per working day** (16.9 units per calendar week).
- Break-even on gross margin only, ignoring marketing and overhead: 3.0 units a day.
- Break-even units per day at other prices: $125 gives 5.6 (above the practical ceiling); $145 gives 4.6; $185 gives 3.4; $215 gives 2.8.

**Three vans with an office person**
- Office person at $32 an hour with super, workers compensation and leave loading: $73,568 (assumed). Overhead $25,000 (assumed: software for four users, insurance, accounting, phones, storage). The owner manages unpaid.

| | Low | Expected | High |
|---|---|---|---|
| Revenue | $278,438 | $389,812 | $529,031 |
| Gross margin | -$50,985 | $52,056 | $180,856 |
| Contribution after marketing | -$93,172 | -$7,007 | $100,700 |
| Office person and overhead | $98,568 | $98,568 | $98,568 |
| **Profit before owner salary** | **-$191,740** | **-$105,575** | **$2,132** |

- Break-even: 3,190 units a year = 70.9 units a working week across three vans = **4.7 units per van per day**, every working day of the year. That is about 90% of the single-technician ceiling at 60 minutes a unit.
- Adding the office person raises the break-even per van from 3.9 to 4.7 units a day. The structure only works if the office person lifts utilisation or price by more than that, for example by working a reminder database and commercial accounts.

### Gaps
- Utilisation scenarios are assumptions bounded by the sourced ceiling; no measured annual jobs-per-day figure exists in the sources.
- Payroll tax is nil at this size (assumed below every state threshold; not checked).
- No allowance for bad debts, re-cleans, damage claims, training time or technician turnover. Each would make the result worse.

---

## 6. Sensitivity

### Takeaway
The three inputs that move the result most are jobs per day, price per unit and marketing cost per booked visit; the wage is fourth. An employed technician is unprofitable below about 3.9 units a day at $165, or below about $180 a unit at 3.5 units a day.

### Cited Findings
- Price range across operators is wide enough to span the whole sensitivity range: $135 to $249 ex GST for the first unit among specialists — [SEQ Air Care](https://seqaircare.com.au/blogs/our-blog/how-much-does-air-conditioner-cleaning-cost-in-brisbane-and-is-a-deep-clean-worth-it), [The Guy Service Group](https://theguyservicegroup.com/aircon-cleaning-cost-sydney-guide/)
- Advertised wages span $35 to $45 an hour — [Seek](https://www.seek.com.au/hvac-cleaning-jobs)

### Inferences
Change in annual profit from the expected one-van case (-$11,336):

| Input change | Effect on annual profit |
|---|---|
| Units per day up or down 0.5 (14% of volume) | +/- $14,361 |
| Units up or down 10% | +/- $10,053 |
| Price up or down 10% ($16.50 a unit) | +/- $12,779 |
| Marketing $20 instead of $40 a visit | + $9,844 |
| Marketing $70 instead of $40 a visit | - $14,766 |
| Wage up or down $4 an hour | -/+ $9,196 |
| Units per visit 2.0 instead of 1.6 (same units, fewer visits) | + $4,823 |
| Units per visit 1.3 instead of 1.6 | - $5,566 |
| Van costs up $3,000 | - $3,000 |

Thresholds:
- At $165 a unit: unprofitable below **3.9 units per working day**.
- At 3.5 units a day (expected): needs **$180 a unit ex GST** ($198 inc GST) to break even. At 4.5 a day: $148. At 2.5 a day: $237.
- A budget price of $125 a unit ex GST cannot break even with an employee at any achievable volume (needs 5.6 a day all year).
- Units per visit understates its real effect in this table: more units per visit also raises the daily ceiling, because set-up and drive time are spread over more units.

### Gaps
- Sensitivities are one at a time. In practice low volume and high marketing cost arrive together (a new van without a database), and so do high price and lower volume.

---

## 7. Upsell, mix and referral income

### Takeaway
Outdoor-unit cleans ($49 to $55, about 15 minutes) and ducted or cassette work ($265 to $484) are priced on almost every list and lift revenue per hour; maintenance plans and annual reminders are what fill winter. No source gives attach rates, and none mentions referral fees from installers.

### Cited Findings
- Outdoor unit add-on: $49 with 15 minutes allowed ([SEQ Air Care](https://seqaircare.com.au/blogs/our-blog/how-much-does-air-conditioner-cleaning-cost-in-brisbane-and-is-a-deep-clean-worth-it)); $50 ([AirCon-Men](https://airconmen.com.au/)); $55 ([My Cleaner Mate](https://mycleanermate.com.au/air-conditioner-cleaning-perth/)); $149 + GST as a stand-alone ([Eco Aircon Cleaning](https://ecoairconcleaning.com.au/aircon-cleaning-cost-sydney/)). Some operators include it free ([Advanced Clean Air deluxe](https://www.aircondarwin.com.au/cleaning)).
- Cassette: $350 + GST ([Complete Air-Con Cleaning](https://www.completeairconcleaning.com.au/)); $330 first, $290 additional ([My Cleaner Mate](https://mycleanermate.com.au/air-conditioner-cleaning-perth/)); $275 to $330 ([Advanced Clean Air](https://www.aircondarwin.com.au/cleaning)); $280 to $400 ([Sun City Air](https://suncityair.com.au/services/air-conditioner-cleaning-brisbane/)). The cassette bag costs about $547 ([HVAC Shop](https://www.hvacshop.com.au/collections/air-conditioner-cleaning-bags)).
- Ducted: $330 up to 4 outlets then $15 each ([AirCon-Men](https://airconmen.com.au/)); $265 or $365 + GST ([Complete](https://www.completeairconcleaning.com.au/)); from $430 ([My Cleaner Mate](https://mycleanermate.com.au/air-conditioner-cleaning-perth/)); $349 + GST return-air package ([The Guy Service Group](https://theguyservicegroup.com/aircon-cleaning-cost-sydney-guide/)); "Ducted head unit and coil ... not included in most ducted prices" ([Aircon Clean Quotes](https://airconcleanquotes.com.au/cost-to-clean-aircon-brisbane/)).
- Sanitising add-ons: gel $25 ([My Cleaner Mate](https://mycleanermate.com.au/air-conditioner-cleaning-perth/)); mould surcharge about 25% ([Cleaning Search](https://cleaningsearch.com.au/tools/aircon-cleaning-calculator)). Most operators fold sanitising into the deep-clean price ([AirCon-Men](https://airconmen.com.au/)).
- Adjacent add-ons on the same visit: exhaust fan or dryer vent $75 to $100 a unit ([Eco Aircon Cleaning](https://ecoairconcleaning.com.au/aircon-cleaning-cost-sydney/)); evaporative system from $330 ([My Cleaner Mate](https://mycleanermate.com.au/air-conditioner-cleaning-perth/)).
- Repeat business: leads from "annual database reminders" on a 4,900-client database ([Bsale 678824](https://bsale.com.au/listing/cleaning-air-conditi-qld-678824)); 12-month mould-free guarantee on premium cleans ([Sanitair](https://www.sanitair.com.au/)).
- Commercial: HydroKleen franchisees "have won contracts to clean major hotels and industrial sites" ([Inside Franchise Business, 2015](https://franchisebusiness.com.au/hydrokleens-man-in-a-van-model/)); vans doing 15 to 20 cleans a day with two technicians ([HydroKleen pack](https://hydrokleen.com.au/wp-content/uploads/2021/06/Hydrokleen-Information-Package.pdf)).
- Licence boundary: refrigerant top-ups and leak repairs are separate licensed work, so a cleaner must refer them out — [The Quote Yard](https://www.thequoteyard.com.au/services/air-conditioning-servicing-nsw)

### Inferences
- Estimated effect of outdoor add-on: $49 inc GST is $44.55 ex GST for 15 minutes, or about $178 an hour of on-site time, a little above the indoor-unit rate of $165 an hour. At a 40% attach rate (assumed) it adds about $18 ex GST per unit, about $14,000 a year at expected volume, which by itself would turn the expected case from -$11,300 to about +$2,000. Operators who give it away free forgo this.
- Cassette at about $300 ex GST is worth it only if it takes under about 1.8 hours; no source gives a cassette time.
- A second annual visit from the database costs no marketing: each repeat visit saves the $40 acquisition cost and fills winter days.
- Because basic cleaning needs no refrigerant licence, the cleaner regularly meets units that need repair or replacement. That is a lead source for a licensed installer.

### Gaps
- No attach rates for any add-on, no maintenance-plan prices or renewal rates, and no commercial contract rates were found.
- **No evidence at all of referral or spotter fees between cleaners and installers.** Any referral income is an assumption and should be modelled as zero until an installer agrees a figure.

---

## 8. Owner-operator compared with employer, same van

### Takeaway
The same van that shows an owner-operator $76,000 a year (a 58% margin) loses $11,000 once the owner is replaced by an employee at market wages. Nearly all of the industry's apparent margin is the owner's own unpaid labour; only at mature, database-fed volume does about a quarter of revenue survive paying a technician.

### Cited Findings
- Gold Coast owner-operated sale: owner earnings over $154,000 on $244,641 turnover (63%) — [Bsale 678824](https://bsale.com.au/listing/cleaning-air-conditi-qld-678824)
- Sanitair's "man in a van" income claims ("solid six figure incomes", top operators over $200,000) are owner incomes, not profit after wages — [Sanitair franchise page](https://www.sanitair.com.au/franchise)
- A replacement technician costs $35 to $45 an hour before on-costs — [Seek](https://www.seek.com.au/hvac-cleaning-jobs)

### Inferences

| Case ($165 a unit) | Revenue | Owner-operator earnings before own pay | Margin | Same van with employed technician |
|---|---|---|---|---|
| Low (3.5 / 1.5 a day) | $92,812 | $47,305 | 51% | -$40,057 |
| Expected (4.5 / 2.5) | $129,938 | $76,026 | 58.5% | -$11,336 |
| High (5.5 / 4.0) | $176,344 | $111,929 | 63.5% | $24,567 |
| Mature (6 a day all year) | $222,750 | $147,831 | 66% | $60,469 (27%) |

- The gap between the two columns is always $87,362: the loaded cost of the technician. An owner-operator also does the quoting, phone, booking and bookkeeping unpaid, which the employer column still does not cost.
- The model's mature case ($222,750 revenue, $147,831 owner earnings, 66%) reproduces the Gold Coast listing ($244,641, over $154,000, 63%) closely. That is a reasonable check that the cost assumptions are not too harsh.
- Applying the employer's cost to the Gold Coast business: $154,000 less $87,362 leaves about $67,000, or 27% of turnover, with nobody yet paid to manage it. So the screen's 27% figure is roughly what a 15-year-old, fully booked, database-fed van yields, not what a new employed van yields.
- For the owner-operator the expected case is equivalent to about $40 an hour for 1,900 hours with no super, leave or cover for sickness. That is roughly the wage they could earn as someone else's technician, without the capital and risk.

### Gaps
- The Gold Coast listing does not say how many hours the owner works or whether anyone else is paid; if a helper or family member works unpaid, the true margin is lower again.
- No operator interview with stated hours and takings was found.

---

## Sources that could not be read
- Refused automated access (HTTP 403), not circumvented: electrodry.com.au, seek.com.au and au.seek.com job pages, seekbusiness.com.au listings, commercialrealestate.com.au listings.
- Returned no content: hydrokleen.com.au home page, mrductcleaning.com.au pages.
- Gone (HTTP 410): aubizbuysell.com.au HydroKleen Cairns listing.
- Timed out: fairwork.gov.au cleaning award entitlements page.
- Did not resolve in this session: aircon-cleaning.com.au, www.adelaideairconcleaning.com.au (need allowing in the session's network settings, or the hostnames differ).
- Two Bsale HydroKleen listing URLs (Mackay 609016 and dual-territory 631996 / 645005) now redirect to a general search page; only their search-summary text was available.
