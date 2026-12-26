# Demand side of a residential and light-commercial air conditioner cleaning business in Australia (as of December 2026)

Labels used on every number: **[sourced]** = read in the cited document; **[estimated]** = my arithmetic on sourced numbers; **[assumed]** = my assumption, no source.

Sources I tried and could not read (access refused; I did not work around any of them):
- ABS 4602.0.55.001 (Mar 2014) pages on abs.gov.au: HTTP 503 on two attempts. Its figures below come second-hand through the EES/AEMO report and search snippets.
- DCCEEW Cold Hard Facts 4 PDF: HTTP 403. Figures come from a trade-press summary.
- Energy Rating consultation RIS PDF (air conditioners and chillers): HTTP 403.
- Google Trends: HTTP 429. No trends series was obtained at all.
- SEEK Business franchise listing for Sanitair: HTTP 403 (search snippets only).
- No keyword-volume tool (Google Keyword Planner, Semrush, Ahrefs) was available.

---

## 1. How many air conditioners are installed, by type and state, and how fast is the base growing?

### Takeaway
The best public stock table is a 2020 estimate built on ABS ownership data: about 7.4 million of 9.9 million households (about 75%) had an air conditioner, holding about 7.1 million split systems, 1.1 million ducted systems, 1.2 million evaporative units and 0.7 million window/wall units, with roughly 2.2 million more single-phase splits in small commercial premises. Split sales of about 1.1 million a year against a 12-year life imply the split base grows about 3 to 4% a year, so the late-2026 residential split base is probably 8 to 9 million, but no published 2026 count was found.

### Cited Findings

**National stock and penetration (2020 estimate, EES for AEMO, built on ABS 2014 survey trends)**
- Households with at least one air conditioner, 2020: 7,396,742 of 9,882,413 households [sourced]; that is 74.8% [estimated]. — [EES for AEMO, July 2020, Tables 7 and 8](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Residential stock by type, 2020 [sourced, Table 10]: split reverse cycle 6,696,160; split cooling only 391,515; window/wall cooling only 357,008; window/wall reverse cycle 349,853; ducted reverse cycle 944,096; ducted cooling only 169,217; evaporative (all types) 1,157,978. Totals [estimated]: splits 7.09 million, ducted 1.11 million, window/wall 0.71 million, evaporative 1.16 million, all types about 10.07 million. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- The report notes penetration growth "has slowed considerably since 2010" and that only small changes were expected to 2020 and beyond; growth is now mostly more units per home, not more homes with a unit [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Commercial stock of single-phase splits, 2020 [sourced, Table 13]: 1,701,668 reverse cycle plus 498,070 cooling only, about 2.2 million [estimated]; national split stock from the sales model (residential plus commercial) 9.29 million [estimated from 889,585 + 8,397,828]. Assumed unit life in the model is 12 years [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Split systems are about 85% of single-phase air conditioner sales, ducted a steady 8%, window/wall about 4%, multi-head 3 to 6% [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)

**By state, 2020 (same source, Tables 7 to 10)**

| State | Households | Share with AC | Households with AC | Units per AC household (non-ducted saturation) | Split systems (both kinds) | Ducted | Evaporative | Splits per household, all households |
|---|---|---|---|---|---|---|---|---|
| NSW | 3,113,750 | 64% | 1,995,914 | 1.36 | 1,854,149 | 405,171 | 139,714 | 0.60 |
| Vic | 2,572,338 | 80% | 2,063,015 | 1.43 | 1,781,510 | 165,042 | 577,644 | 0.69 |
| Qld | 1,968,069 | 74.5% | 1,466,211 | 1.81 | 1,834,931 | 309,020 | 26,743 | 0.93 |
| SA | 724,168 | 91% | 657,545 | 1.41 | 467,594 | 59,179 | 177,537 | 0.65 |
| WA | 1,019,611 | 86% | 879,924 | 1.66 | 771,745 | 127,589 | 219,981 | 0.76 |
| Tas | 229,926 | 56% | 129,218 | 1.21 | 110,368 | 14,214 | 1,938 | 0.48 |
| NT | 81,553 | 97% | 79,433 | 2.56 | 180,533 | 2,383 | 5,560 | 2.21 |
| ACT | 171,424 | 73% | 125,482 | 1.13 | 86,006 | 30,492 | 8,784 | 0.50 |

Households, penetration, saturation and per-type stock are [sourced]; the split, ducted totals and the last column are [estimated] by adding and dividing the source's cells. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)

- Queensland has "more than 1.5 air conditioners per house" among homes with one; multiple units "tend to be split systems or window/wall units" [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Capital city versus rest of state: in ABS 2014 data Brisbane and the rest of Queensland both had about 26% of homes with no air conditioning; Brisbane had a higher reverse-cycle share and evaporative was about 2% or less in both [sourced]. No other capital-city split was published in a form I could read. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Queensland, October 2009 (ABS): 1,654,000 households; 33% (548,300) used one air conditioner, 34% (563,700) used two or more [sourced, search snippet]. — [ABS 4602.3, Oct 2009](https://www.abs.gov.au/ausstats/abs@.nsf/Lookup/6045DEB8EA681995CA2577660017E9AB)
- NT, 2014 (ABS): 97% of households had some form of cooling [sourced, search snippet]. — [ABS 4602.0.55.001, Mar 2014](https://www.abs.gov.au/ausstats/abs@.nsf/Lookup/4602.0.55.001main+features1Mar%202014)
- ABS 2014: 49% of households used reverse cycle as their main cooling system [sourced, search snippet]; a trade blog repeats the same ABS-looking split (49% reverse cycle, about 13% evaporative, 10% refrigerated cooling only, 26% none) without naming a source. — [ABS 4602.0.55.001, Mar 2014](https://www.abs.gov.au/ausstats/abs@.nsf/Lookup/4602.0.55.001main+features1Mar%202014); [CrispAir blog (marketing, undated)](https://crispair.com.au/how-australians-use-their-air-con/)
- Conflicting, lower figures: Finder (page updated 13 Oct 2026, data for summer 2024-25) gives 63% of households using air conditioning nationally, SA 74%, Vic 67%, Qld 63%, WA 62%, NSW 60%, with no survey name or sample size [sourced]. These are 10 to 25 points below the EES/ABS penetration figures for SA, Vic, Qld and WA; the likely reason is "use" versus "have", but Finder does not say. — [Finder](https://www.finder.com.au/energy/aircon-statistics); contradicted by [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)

**Sales and growth**
- Single split sales (wall hung, cassette, console) in 2022: 1.14 million units; multi-splits about 36,000; small self-contained (window/wall and portable) about 200,000 [sourced, trade press summarising Cold Hard Facts 4, published Aug 2024]. — [Climate Control News, 1 Oct 2024](https://www.climatecontrolnews.com.au/news/latest/snapshot-of-local-ac-market)
- Split system imports rose from 1,091,622 (2015) to 1,455,682 (2022), up 33%; single split systems are projected to grow about 4% a year (CAGR) to 2036 [sourced]. — [Climate Control News, 1 Oct 2024](https://www.climatecontrolnews.com.au/news/latest/snapshot-of-local-ac-market)
- Earlier years: single split sales were estimated at 1.3 million in 2021 and 1.22 million in 2020 [sourced, search snippets of the DCCEEW reports]. — [Cold Hard Facts 2022](https://www.dcceew.gov.au/sites/default/files/documents/cold-hard-facts-2022.pdf); [Cold Hard Facts 2021](https://www.dcceew.gov.au/sites/default/files/documents/cold-hard-facts-2021.pdf)
- Older benchmark: around one million refrigerative air conditioners sold a year, stock almost 12 million in 2014 (all sectors) [sourced, search snippet; PDF itself refused access]. — [Energy Rating consultation RIS](https://www.energyrating.gov.au/sites/default/files/2023-02/221215_Consultation_RIS_-_air_conditioners_and_chillers.pdf)
- Household numbers are projected to rise from 10.0 million (2021) to 13.3 to 13.9 million (2046) [sourced, search snippet]. — [ABS household projections methodology, 2021-2046](https://www.abs.gov.au/methodologies/household-and-family-projections-australia-methodology/2021-2046-0)

**Electrification policy**
- Victoria: more than 156,000 gas appliances were upgraded to efficient electric alternatives through Victorian Energy Upgrades and Solar Victoria since 2023 (combined, all appliance types) [sourced, search snippet]. — [Victorian Gas Substitution Roadmap 2025](https://www.energy.vic.gov.au/__data/assets/word_doc/0035/775664/victorian-gas-substitution-roadmap-2025-accessible.docx)
- Victoria: VEU discount of up to $1,610 for replacing a gas space heater with a reverse-cycle air conditioner [sourced, search snippet]. — [Energy Matters guide](https://www.energymatters.com.au/getting-off-gas-victoria-2027-guide/)
- Victoria: rules announced in 2025 had all-electric new homes from 1 January 2027 and, in rentals, gas heaters replaced by reverse-cycle air conditioners at end of life from 1 March 2027 [sourced, search snippets]. — [Victorian Government, electric and efficiency standards](https://www.energy.vic.gov.au/households/electric-and-efficiency-standards-for-buildings); [RenewEconomy](https://reneweconomy.com.au/victoria-extends-gas-ban-to-all-new-homes-and-hot-water-systems-sets-strict-rules-to-electrify-rentals/)
- CONFLICT, unverified: one trade article reports that on 22 December 2026 a new Victorian government signed a regulation revoking the 2027 gas rules. I saw this only as a search snippet and did not confirm it against a government source. Treat the Victorian electrification tailwind as uncertain until checked. — [Energy Matters, "Victoria scraps gas ban"](https://www.energymatters.com.au/renewable-news/victoria-gas-ban-reversal-2027/)
- Victorian rental minimum standards allow a non-ducted air conditioner or heat pump of 2 stars or above to count as the required fixed heater, which pushes landlords toward split systems [sourced, search snippet]. — [Consumer Affairs Victoria, minimum standards](https://www.consumer.vic.gov.au/housing/renting/repairs-alterations-safety-and-pets/minimum-standards/minimum-standards-for-rental-properties?utm_id=RMS)

### Inferences
- Replacement demand is about 0.77 million splits a year (9.29 million national split stock in 2020 divided by a 12-year life) [estimated]. Against sales of about 1.14 million (2022), net additions are roughly 0.35 million a year, or about 3.8% of stock [estimated]. That matches the 4% CAGR projection in Cold Hard Facts 4.
- Late-2026 residential split stock: 7.09 million in 2020 grown at 2% a year gives 8.0 million; at 4% a year gives 9.0 million [estimated]. Use 8 to 9 million, central 8.5 million. Small-commercial single-phase splits on the same growth: about 2.5 to 2.8 million [estimated].
- The addressable base for a "bag and wash" service is splits plus cassettes plus (with different kit) ducted. Evaporative coolers (1.16 million, concentrated in Vic, WA, SA) are a different service and are not a wet-coil mould problem.
- Queensland and the NT matter more than their household counts suggest because of units per home: Queensland has about as many residential splits as NSW (1.83 million versus 1.85 million) with 37% fewer households, and the NT has 2.2 splits per household.
- The 2020 table is itself a projection from a 2014 ABS survey. Nobody appears to have published a survey-based household air conditioner count since 2014.

### Gaps
- No published 2025 or 2026 installed-stock figure by type or state was found. The 2021 Residential Baseline Study output tables (energyrating.gov.au) and the Cold Hard Facts 4 PDF would hold later model estimates; the first was not located as a readable table and the second refused access.
- Capital-city level stock (Sydney, Brisbane, Perth, Darwin and so on) is not published; only Brisbane versus rest of Queensland was described.
- Portable units: no stock figure found (only combined sales of about 200,000 a year with window/wall).
- No annual count of reverse-cycle installs driven by rebates, in any state.
- Cassette units are not separated from wall splits in any source read.

---

## 2. How often are units professionally cleaned, versus what is recommended?

### Takeaway
There is no Australian survey of how many owners have ever paid for a professional clean; the only survey evidence is about people rinsing their own filters, and it shows a large neglected majority. Recommendations range from "yearly" (most manufacturers and operators) to "only if a fault develops" (some manufacturers, per CHOICE).

### Cited Findings
- iSelect survey of 1,000 Australians: 36% clean their air conditioner filters once a year, 12% never do; Victoria is highest for "never" at 14% [sourced, search snippet; survey date not shown]. — [iSelect](https://www.iselect.com.au/energy/insights/spring-cleaning-mistakes/)
- Canstar Blue survey of 635 households that bought a new air conditioner in the previous three years: 41% had never cleaned the internal filter, 37% had never cleaned in or around the outdoor unit [sourced via trade press; dates from about 2016]. — [ChannelNews](https://www.channelnews.com.au/who-has-the-best-air-conditioners/)
- CHOICE: some manufacturers recommend a service once a year; others say a service is only needed if a fault develops [sourced, search snippet]. — [CHOICE, how to clean your air conditioner](https://www.choice.com.au/home-and-living/cooling/air-conditioners/articles/how-to-clean-your-air-co)
- Fujitsu General Australia says mould removal calls for a professional who specialises in cleaning air conditioning equipment (manufacturer guidance) [sourced, search snippet]. — [Fujitsu General help centre](https://www.fujitsugeneral.com.au/help-centre/frequently-asked-questions/answer/there-is-mould-in-my-air-conditioner-why)
- The Good Guys: deep coil and blower cleaning needs the unit partly dismantled and is not a DIY job (retailer guidance) [sourced, search snippet]. — [The Good Guys](https://www.thegoodguys.com.au/whats-new/air-conditioner-split-system-cleaning-step-by-step)
- Operator recommendations (marketing): full professional service every 12 months, ideally September to October; other operator pages say 12 to 24 months for standard homes and 6 to 12 months for heavy use, pets or allergies [sourced, search snippets]. — [Fallon Solutions](https://fallonsolutions.com.au/handy-hints/get-your-aircon-serviced-after-heavy-summer-use-why-its-essential/); [Seeley International](https://www.seeleyinternational.com/blog/how-often-should-you-service-your-air-conditioner/)
- Queensland RTA (regulator) describes a property manager arranging an annual professional service as a sensible split of tasks, with tenants cleaning filters [sourced, search snippet]. — [RTA Queensland](https://www.rta.qld.gov.au/during-a-tenancy/maintenance/air-conditioning-and-ceiling-fans)
- Overseas tropical guidance (Singapore, Philippines, Hong Kong press; mostly service-company sources): professional cleaning every 3 to 6 months for daily users; one expert quoted says mould usually starts forming five to six months after a clean [sourced, search snippets; marketing-heavy, not Australian]. — [SCMP](https://www.scmp.com/lifestyle/health-wellness/article/3358156/how-often-should-your-air-conditioner-be-cleaned-prevent-health-risks); [Midea Philippines](https://www.midea.com/ph/news/aircon-cleaning-schedule-in-the-philippines--filters--self-cleaning--and-professional-deep-cleaning)
- A 2024 Chinese study found units last cleaned more than 3 years earlier carried higher fungal counts in all four sampled parts than units cleaned within 3 years [sourced]. — [Sun et al., Frontiers in Public Health, 2024](https://www.frontiersin.org/articles/10.3389/fpubh.2024.1429626/full)

### Inferences
- If roughly half of owners do not even rinse a filter yearly, the share paying for an annual deep clean must be small. My working range for the share of residential splits professionally deep-cleaned in a given year is 3 to 10% [assumed]; nothing found supports a tighter number.
- The gap between "recommended yearly" and actual behaviour is the opportunity and also the warning: most owners do not feel the need until there is a smell, visible mould, a leak or a lease event.

### Gaps
- No survey or operator data on the share of owners who have ever paid for a clean, or on repeat rates. This is the single biggest hole in the demand case and can only be closed by asking operators or running a small survey.
- No Australian tropical-zone (Darwin, Cairns, Townsville) evidence on cleaning intervals was found; searches returned Asian sources only.

---

## 3. Size of the market: cleans a year, revenue, operators

### Takeaway
No published estimate of cleans a year or industry revenue exists that I could find. A bottom-up build gives about 0.25 to 0.85 million residential split deep-cleans a year, worth roughly $40 million to $130 million, with a central case near half a million cleans and $75 million; every driver other than the installed base is an assumption.

### Cited Findings
- Sanitair describes itself as having 65+ franchisees and as the largest and oldest specialised HVAC hygiene provider in Australia; one listing gives entry at $9,995 including equipment and training; resale listings range from about $55,000 to $360,000 [sourced, search snippets of broker listings; marketing]. — [SEEK Business, Sanitair](https://www.seekbusiness.com.au/franchise/sanitair-air-conditioning-cleaning/12193)
- HydroKleen: a franchise news item reports three new franchises taking the network to 21 nationally (undated in results); a sale listing claims "potential to earn upwards of $6,500 per week" [sourced, marketing, unverified]. — [Business Franchise Australia](https://businessfranchiseaustralia.com.au/news/hydrokleen-signs-three-new-franchises-2); [Bsale listing, Mackay](https://bsale.com.au/listing/mackay-qld--hydrokleen-mackay-qld-609016)
- A Brisbane air conditioner cleaning franchise resale was listed at $299,000 with "repeat residential and commercial clients" [sourced, search snippet; marketing]. — [SEEK Business listing](https://www.seekbusiness.com.au/business-listing/36671-profitable-franchise-ac-cleaning-amp-maintenance-business/776099)
- Airtasker "aircon cleaning" page, read 26 Dec 2026: page price guide $170 low, $200 median, $300 high per task; 20 most recent posted tasks (7 Sep to 13 Dec 2026) had budgets from $60 to $600, 10 in NSW, 5 in Qld, 2 Vic, 2 WA, 1 SA; average 3 offers per task within about 20 minutes [sourced; posted budgets, not final prices; a task can cover several units]. — [Airtasker](https://www.airtasker.com/au/services/aircon-cleaning)
- Airtasker city pages: Sydney median $185, Brisbane Southside median $250 [sourced, search snippets]. — [Airtasker Sydney](https://www.airtasker.com/au/services/aircon-cleaning/sydney); [Airtasker Brisbane Southside](https://www.airtasker.com/au/services/aircon-cleaning/brisbane-southside/)
- A maintenance guide puts a professional service at $220 to $350 on average [sourced, search snippet; low-quality business source]. — [Repair Cost Hub](https://repaircosthub.com/au/blog/aircon-maintenance-tips-australia)
- Licensing context: 20,944 Refrigerant Trading Authorisations at end of 2023, 17% of them for split system installation [sourced]. Cleaning without opening the refrigerant circuit is done by unlicensed cleaners, so this is the adjacent trade's size, not the cleaning trade's. — [Climate Control News, 1 Oct 2024](https://www.climatecontrolnews.com.au/news/latest/snapshot-of-local-ac-market)

### Inferences
Bottom-up estimate, late 2026, residential splits only:

| Driver | Low | Central | High | Basis |
|---|---|---|---|---|
| Residential split stock | 8.0 m | 8.5 m | 9.0 m | [estimated] from 7.09 m in 2020 at 2 to 4% a year |
| Share deep-cleaned by a paid operator each year | 3% | 6% | 10% | [assumed] |
| Cleans a year | 240,000 | 510,000 | 900,000 | [estimated] |
| Revenue per unit (multi-unit jobs discount the headline price) | $150 | $150 | $150 | [assumed], anchored to Airtasker $170 to $300 per task |
| Residential split revenue | $36 m | $77 m | $135 m | [estimated] |

- Adding ducted (1.1 million homes in 2020) and small-commercial splits (about 2.5 to 2.8 million, likely cleaned more often because of contracts) could plausibly take the total to $60 million to $200 million [assumed]. This is an order-of-magnitude figure, not a measurement.
- Operator cross-check: one van doing 4 units a day for 220 days cleans about 880 units a year [assumed]. Half a million cleans would then need about 580 full-time vans nationally. The two named franchises together show about 86 territories, so on these assumptions they would be roughly 15% of capacity, with the rest independents, HVAC installers and marketplace taskers. That is consistent with a fragmented trade but proves nothing.
- A one-point move in the "share cleaned each year" assumption is worth about 85,000 cleans and $13 million. The market size is therefore set almost entirely by an unknown behaviour, not by the installed base, which is known to within about 10%.

### Gaps
- No industry revenue figure, no count of cleans, no count of operators. IBISWorld has no dedicated category that surfaced; ABN/ANZSIC data does not separate this trade.
- Franchise disclosure documents (which would give territory counts, turnover and closures) were not obtained.
- Sanitair's and HydroKleen's own sites were not read directly; franchise counts are from broker listings and an undated article.

---

## 4. Who buys, and which segments recur?

### Takeaway
No state tenancy law or rental minimum standard found requires periodic air conditioner servicing; the legal hooks are indirect (premises free of mould and damp, fixtures maintained in working order, tenants keep the place clean). Landlords and property managers are therefore a "sensible practice" buyer, not a compelled one, and the genuinely contract-like recurring demand sits with commercial and institutional sites, for which I found no demand data.

### Cited Findings
- Queensland: "There are no specific rules about air conditioning or ceiling fans in Queensland tenancy law"; they fall under general cleaning, maintenance and repair rules. Tenants keep the property clean, which can include cleaning air conditioner filters or vents; repair or replacement is generally the lessor's job; the owner or manager cannot require the tenant to use a particular cleaning company [sourced, search snippet of regulator page]. — [RTA Queensland](https://www.rta.qld.gov.au/during-a-tenancy/maintenance/air-conditioning-and-ceiling-fans)
- Queensland minimum housing standards apply to all rental premises from 1 September 2024 and require the property to be free from mould, damp or vermin [sourced, search snippet]. — [RTA Queensland, minimum housing standards](https://www.rta.qld.gov.au/during-a-tenancy/minimum-housing-standards)
- Victoria: rental minimum standards include being free from mould caused by or related to the building structure; urgent repairs now include repairs or replacements relating to air conditioning; from 25 November 2025 it is an offence to advertise or offer a property that does not meet the standards [sourced, search snippets]. — [Consumer Affairs Victoria](https://www.consumer.vic.gov.au/housing/renting/repairs-alterations-safety-and-pets/minimum-standards/minimum-standards-for-rental-properties?utm_id=RMS); [Tenants Victoria](https://tenantsvic.org.au/advice/new-rental-laws/minimum-standards/)
- NSW: landlords, agents and tenants all have responsibilities to report and fix mould; a broken air conditioner is listed among items needing urgent repair when not the tenant's fault; tenants must keep the property reasonably clean [sourced, search snippets]. — [NSW Government, mould in a rental property](https://www.nsw.gov.au/housing-and-construction/rules/mould-a-rental-property); [Tenants' Union of NSW](https://tenants.org.au/factsheet-06-repairs-and-maintenance)
- WA: if fixtures such as air conditioners appeared to be available at inspection, the lessor must maintain them unless disclosed as not working; mould caused by faults in fixtures is the lessor's to fix [sourced, search snippets]. — [WA Consumer Protection, rental home maintenance](https://consumerprotection.wa.gov.au/rental-home-maintenance); [WA Commissioner's blog on mould](https://www.commerce.wa.gov.au/announcements/commissioners-blog-mould-rental-properties)
- WA public housing has its own air conditioner maintenance policy for government regional officer housing, which shows at least one institutional landlord treats it as scheduled maintenance [sourced, title only; document not read]. — [WA GROH air conditioner maintenance policy](https://www.wa.gov.au/system/files/2023-07/groh_air_conditioner_maintenance_policy.pdf)
- NT: landlords must keep the property in a reasonable state of repair; no air-conditioner-specific text found [sourced, search snippet]. — [NT Government](https://nt.gov.au/property/renters/repairs-and-maintenance-on-rented-properties)
- Commercial and institutional buildings: AS/NZS 3666 covers design, installation, commissioning, cleaning, operation and maintenance of air-handling systems for microbial control, and WA health regulations make compliance with it mandatory for those it applies to [sourced, search snippets; versions cited are old]. — [Standards Australia, AS/NZS 3666.2:2011](https://store.standards.org.au/product/as-nzs-3666-2-2011); [WA Health (Air-handling and Water Systems) Regulations 1994](https://www.legislation.wa.gov.au/legislation/prod/filestore.nsf/FileURL/mrdoc_29678.htm/$FILE/Health%20(Air-handling%20and%20Water%20Systems)%20Regulations%201994%20-%20%5B01-d0-01%5D.html)
- A December 2026 study in an Australian coastal healthcare facility found fungal structures, including ones consistent with Aspergillus, in the air conditioning during high humidity, and reported up to 90% reduction in airborne fungi from air cleaning plus duct replacement and cleaning; the air-cleaner supplier supplied the device (conflict of interest), and it concerns ducted hospital plant, not splits [sourced, search snippets]. — [Scimex summary](https://www.scimex.org/newsfeed/high-humidity-exposes-hidden-health-risks-in-hospital-air-conditioning)
- Operator listings describe "repeat residential and commercial clients" (marketing) [sourced, search snippet]. — [SEEK Business listing](https://www.seekbusiness.com.au/business-listing/36671-profitable-franchise-ac-cleaning-amp-maintenance-business/776099)
- HydroKleen states it is approved by the National Asthma Council's Sensitive Choice program (company claim, not verified with the Council) [sourced, search snippet]. — [HydroKleen Brisbane South on Houzz](https://www.houzz.se/pro/brisbanesouth/hydrokleen-brisbane-south)

### Inferences
Segment view (my judgement; no segment-share data exists):

| Segment | Trigger | Recurring? | Evidence strength |
|---|---|---|---|
| Owner-occupiers | Smell, visible mould, drips, pre-summer, allergy | Weak; depends on reminders | Indirect (filter surveys) |
| Landlords via property managers | Mould complaint, new tenancy, regulator calls annual service "sensible" | Moderate; one manager controls hundreds of units | Regulator guidance, no mandate |
| Tenants | End-of-lease clean, mould dispute | One-off | Tenants cannot be forced to use a named firm (Qld) |
| Strata | Common-area and lot units | Lot owners pay individually | None found |
| Short-stay hosts | Guest smell complaints, reviews | Likely annual | None found |
| Shops, clinics, gyms, childcare | Duty of care, long run hours | Best recurring prospect | Standards exist for building systems; no small-site mandate found |
| Aged care, NDIS, schools | Vulnerable occupants, procurement panels | Contract-based | Hospital fungal study only |

- The rental sector is the largest organised channel: Victoria and Queensland now put "free of mould" into enforceable minimum standards, which gives managers a reason to document a clean, even though no rule names the air conditioner.
- Because a landlord cannot dictate the tenant's cleaner but must fix mould from fixtures, the practical sale is to the property manager as scheduled maintenance, not to the tenant.

### Gaps
- No data on what share of cleans each segment buys.
- Childcare (National Quality Framework), aged care (quality standards) and NDIS rules were not checked directly; I found no source stating that any of them mandates split system cleaning at a set interval.
- SA, Tasmania and ACT tenancy rules were not checked.
- Whether NDIS or home care package funds can pay for a clean was not researched.

---

## 5. Demand drivers and triggers

### Takeaway
The mechanism behind demand is well established (cooling coils sit below dew point, stay wet, catch dust and grow fungi), so need scales with humidity and run hours. I found no Australian data ranking cities by cleaning demand, so the city ordering rests on installed base and general climate knowledge.

### Cited Findings
- Fujitsu General Australia: during cooling the indoor coil is, most of the time, below the dew point of the surrounding air, so it is wet [sourced, search snippet]. — [Fujitsu General help centre](https://www.fujitsugeneral.com.au/help-centre/frequently-asked-questions/answer/there-is-mould-in-my-air-conditioner-why)
- National Asthma Council Australia: mould is a common trigger for allergic asthma [sourced, search snippet]. — [National Asthma Council, mould fact sheet](https://www.nationalasthma.org.au/resources/mould-triggers-my-asthma-and-allergies)
- Asthma Australia: air conditioners can harbour mould and spores; clean visible mould and replace filters per the manufacturer [sourced, search snippet, dated 2020]. — [Asthma Australia](https://asthma.org.au/blog/my-asthma-has-been-triggered-by-mould)
- Better Health Channel (Victorian Government): keep air conditioner filters regularly maintained and cleaned in an asthma-friendly home [sourced, search snippet]. — [Better Health Channel](https://www.betterhealth.vic.gov.au/health/conditionsandtreatments/asthma-friendly-home)
- Renters finding mould inside air conditioners is a recurring news story [sourced, headline only]. — [Yahoo News Australia](https://au.news.yahoo.com/aussie-renters-worrying-find-inside-air-conditioning-235434304.html)
- Energy cost pressure: Finder estimates $3.1 billion national summer air conditioning spend in 2024-25, about $305 per household, and 4.4 million households cutting air conditioner use in 2025, up from 3.6 million [sourced; Finder's own calculations, method not shown]. — [Finder](https://www.finder.com.au/energy/aircon-statistics)
- Run-time by city (measured CSIRO household data used by EES): summer power draw for splits is similar across Brisbane, Adelaide and Melbourne at about 0.25 kW average in January; Brisbane also shows some cooling in April and October [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- NT homes have the most units (2.56 non-ducted units per air-conditioned home) and 34% of NT units are cooling-only splits, the signature of year-round cooling [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)

### Inferences
- Triggers in likely order of how often they convert to a paid job: visible black mould on the louvres or a musty smell; water dripping from the indoor unit (blocked drain); a lease event; a pre-summer reminder; an asthma or allergy concern; a power-bill worry. The first three are urgent and price-insensitive; the last three need marketing.
- Humid, long-cooling-season places (Darwin, Cairns, Townsville, then Brisbane, Gold Coast and Sunshine Coast, then coastal NSW) should need cleaning most often. Dry-heat cities (Perth, Adelaide) run units hard but grow less mould, and have a large evaporative share that this service does not address (25% of WA units and 27% of SA units in 2020).

### Gaps
- No city-level humidity, dew-point or mould statistics were collected in this pass (Bureau of Meteorology data would supply them).
- No Australian evidence on which trigger actually drives bookings; operators would know.
- Flood and wet-year effects (for example post-flood mould surges in south-east Queensland and northern NSW) were not quantified.

---

## 6. Seasonality

### Takeaway
I could not obtain any Google Trends series (access was rate-limited), so there is no month-by-month search data in these notes. Operator material points to a spring and pre-summer peak with a second, softer post-summer push; measured usage data shows real winter reverse-cycle heating in Adelaide and, to a lesser degree, Sydney and Melbourne, but little in Brisbane.

### Cited Findings
- Operators (marketing): best time to book is spring before the first hot run, September to October; another page from the same operator argues for right after the heavy summer months [sourced, search snippets]. — [Fallon Solutions](https://fallonsolutions.com.au/handy-hints/get-your-aircon-serviced-after-heavy-summer-use-why-its-essential/)
- A cleaning-kit retailer calls pre-summer the busiest and most expensive service season and says systems left idle over winter get dusty or mouldy (marketing) [sourced, search snippet]. — [HVAC Shop](https://www.hvacshop.com.au/blogs/hvac-news/aussie-summer-prep-ac-cleaning-checklist-your-no-nonsense-guide-to-getting-your-aircon-summer-ready-before-the-scorcher-hits)
- Business-for-sale guidance tells buyers of air conditioner cleaning businesses to check whether the business "generates steady off-season income", which implies an off-season exists [sourced, search snippet]. — [BusinessForSale](https://www.businessforsale.com.au/for-sale/air-conditioner-cleaning)
- Measured household data: Brisbane shows "only a modest amount of heating in winter"; Adelaide shows "a significant heating load in winter" because reverse cycle is very popular for heating there; Melbourne shows only a small winter heating load for splits, put down to ducted gas heating, with market data showing reverse-cycle heating rising and gas declining in Victoria [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- The same report treats May to September as the winter profile, April and October as shoulder, with morning (about 7 am) and evening (about 7 pm) heating peaks [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- About 90% of split systems sold are reverse cycle, so nearly every unit can heat [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Marketplace evidence: the 20 most recent Airtasker aircon-cleaning tasks ran 7 Sep to 13 Dec 2026, about one every five days on that page, which shows spring activity but cannot show the winter comparison [sourced]. — [Airtasker](https://www.airtasker.com/au/services/aircon-cleaning)

### Inferences
- A second, winter peak is plausible in Adelaide, Canberra, Melbourne, Hobart and inland NSW, where the unit is the heater, and it should strengthen as gas heating is replaced. In Brisbane and northward the winter is a genuine trough: little heating, little cooling. In Darwin the dry season (May to September) is the low period but units still run.
- Heating mode dries the indoor coil rather than wetting it, so winter use does not feed mould the way cooling does. A winter "second peak" in cleaning would come from smell and dust on first heater use and from marketing, not from fresh growth. This is my reasoning, not a sourced finding.
- Recurring commercial and property-manager contracts are the practical way to fill winter, which is what the business-for-sale guidance hints at.

### Gaps
- Google Trends month-by-month and state-by-state series for "aircon cleaning", "air conditioner cleaning" and "split system clean": not obtained. This is a five-minute manual check in a browser and should be done before any decision.
- No operator booking data by month.

---

## 7. Search demand

### Takeaway
Not obtainable in this pass. No monthly search volumes were found for any term in any city.

### Cited Findings
- Airtasker maintains dedicated landing pages for "aircon cleaning" for Sydney, Brisbane (north, south, west, southside), Ipswich, Melbourne south-east and others, which indicates enough search demand for a marketplace to target them suburb by suburb, but gives no volumes [sourced]. — [Airtasker Brisbane](https://airtasker.com/au/services/aircon-cleaning/brisbane); [Airtasker Sydney](https://www.airtasker.com/au/services/aircon-cleaning/sydney)
- National chains also run city pages (for example Electrodry in Brisbane and Adelaide) [sourced, search results]. — [Electrodry Brisbane](https://electrodry.com.au/brisbane/air-conditioner-cleaning)

### Inferences
- Of the 20 most recent Airtasker tasks, half were in NSW and a quarter in Queensland. With 20 data points this says little, but it does not support the idea that demand is confined to the tropics.

### Gaps
- Monthly search volumes by city need Google Keyword Planner, Semrush or Ahrefs. None was available.

---

## 8. Does the service do what it claims?

### Takeaway
Hygiene claims are well supported: two peer-reviewed studies of household split units show heavy microbial loads and a more than 99% reduction from disassembly and high-pressure washing. Energy claims are weakly supported: the independent literature puts the typical residential penalty from fouled coils at under 5%, far below the "up to 30%" in operator marketing. Health-outcome claims are unproven.

### Cited Findings

**Microbial contamination and cleaning (evidence)**
- Japan, 17 homes of people with allergic fungal airway disease, ductless mini-splits disassembled in autumn 2020: the parts downstream of the heat exchanger (blower fan area) were the main fungal reservoirs; high-pressure washing cut fungal abundance by more than 99% in all parts; common genera were Cladosporium, Toxicocladosporium, Aureobasidium, Aspergillus and Rhodotorula [sourced, abstract]. — [Shiraishi et al., Indoor Air, 2023](https://ouci.dntb.gov.ua/works/4N6Q5Ke4)
- China (Chengdu), 10 household units sampled Sep to Nov 2022 before and after professional disassembly cleaning: before cleaning, bacteria were 5,042 to 12,296 CFU/cm2 and fungi 818 to 1,650 CFU/cm2 across outlet, filter, fin and drain pan; after cleaning, bacteria fell to about 15 to 19 and fungi to about 8 to 12 CFU/cm2 (P < 0.001). Authors note the counts far exceed the 500 CFU/cm2 limit China applies to public air conditioning outlets. No health outcomes were measured; Legionella was not detected. Small convenience sample [sourced]. — [Sun et al., Frontiers in Public Health, 2024](https://www.frontiersin.org/articles/10.3389/fpubh.2024.1429626/full)
- Japan, 17 houses: Methylobacterium and Sphingomonadaceae dominated the evaporators of split units; the authors caution that results may apply only to the units studied [sourced, search snippet]. — [Bacterial communities in air-conditioning units in 17 Japanese houses](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9697849/)
- No Australian peer-reviewed study of mould in domestic split systems was found; the nearest is the hospital study noted in section 4. — [Scimex summary](https://www.scimex.org/newsfeed/high-humidity-exposes-hidden-health-risks-in-hospital-air-conditioning)

**Energy (evidence)**
- Lawrence Berkeley National Laboratory (Siegel et al., 2002): typical residential evaporator coils foul enough to double pressure drop in about 7 to 11 years; the resulting efficiency and capacity loss is typically less than 5%, but can be much greater for marginal systems or extreme conditions. US ducted systems, not splits [sourced, search snippet]. — [LBNL, Dirty air conditioners: energy implications of coil fouling](https://eta-publications.lbl.gov/publications/dirty-air-conditioners-energy)
- NREL (Wilson et al., 2013) parametric study: energy savings from cleaning coils and filters "will be negligible for residential buildings" at fouling levels reported in the literature, and negative for small commercial buildings with constant-volume fans [sourced, search snippet]. — [NREL](https://research-hub.nrel.gov/en/publications/parametric-study-of-energy-savings-from-cleaning-coils-and-filter/)
- A Thai student study reported split efficiency falling 3.01% a month and an optimal cleaning interval of 3 months; small, not peer-reviewed, tropical conditions [sourced, search snippet; low quality]. — [Chulalongkorn University repository](https://cuir.car.chula.ac.th/dspace/bitstream/123456789/76537/1/6087506320.pdf)

**Health (evidence)**
- National Asthma Council Australia: air filters and ionisers reduce airborne mould, "but how this affects asthma control is uncertain" [sourced, search snippet]. — [National Asthma Council, mould fact sheet](https://www.nationalasthma.org.au/resources/mould-triggers-my-asthma-and-allergies)
- No trial was found showing that cleaning a domestic air conditioner reduces asthma or allergy symptoms.

**Marketing claims (not evidence)**
- "Save you up to 30% on your air conditioning running costs" [sourced as a claim]. — [HydroKleen Brisbane South on Houzz](https://www.houzz.se/pro/brisbanesouth/hydrokleen-brisbane-south)
- Manufacturer pages (Daikin, Panasonic) promote filter cleaning and mould-control features; these are commercial sources [sourced, search results]. — [Daikin Australia](https://www.daikin.com.au/article/cleaning-air-conditioner-filters-energy-efficiency)

### Inferences
- The defensible pitch is hygiene and smell: "this removes over 99% of what is growing in the unit", with before-and-after waste water as proof. The Japanese study even validates the bag-and-wash effluent as a fair picture of what was on the fan.
- The energy-saving pitch should be modest or dropped. Splits in humid climates with years of neglect may do better than the US ducted studies suggest, since a matted blower wheel cuts airflow hard, but no independent measurement backs "30%", and Australian Consumer Law makes unsupported savings claims a risk.
- Health claims should stop at "removes mould that asthma bodies list as a trigger".

### Gaps
- No independent measurement of energy use before and after a bag-and-wash clean of a split system in Australian conditions.
- No data on how quickly a cleaned unit re-fouls in Brisbane versus Darwin versus Sydney, which is what sets the true repeat interval.
- Full text of the Indoor Air 2023 paper was not read (abstract only).

---

## 9. Best and worst cities and regions

### Takeaway
On installed base and units per home, south-east Queensland is the strongest large market, the tropical north (Darwin, Cairns, Townsville) has the most intense need per household but few households, and Sydney is the largest under-served base. Hobart, Canberra and, for this particular service, Melbourne look weakest. Household income was not researched, so this ranking is on base and climate only.

### Cited Findings
- Queensland: 1.83 million residential splits in 2020, 0.93 per household across all households, 1.81 non-ducted units per air-conditioned home; evaporative share 1.8% [sourced and estimated, see section 1 table]. Queensland South (the NEM sub-region covering Brisbane, Gold Coast and Sunshine Coast) held about 1.10 million air-conditioned households, Queensland North about 230,000 and Central about 121,000 [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- NT: 97% penetration, 2.56 non-ducted units per air-conditioned home, about 180,500 splits across only 81,553 households [sourced and estimated]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- NSW: 1.85 million residential splits plus 405,000 ducted, but only 64% penetration and 0.60 splits per household [sourced and estimated]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- WA: 86% penetration, 1.66 units per air-conditioned home, about 772,000 splits, but 25% of units are evaporative [sourced and estimated]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Victoria: 80% penetration but 28% of units evaporative, and measured winter and summer split use in Melbourne is low relative to Adelaide and Brisbane [sourced]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- SA: 91% penetration, significant winter reverse-cycle heating, 27% evaporative, about 468,000 splits [sourced and estimated]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Tasmania and ACT: 56% and 73% penetration, about 110,000 and 86,000 splits [sourced and estimated]. — [EES for AEMO, 2020](https://www.aemo.com.au/-/media/files/initiatives/der/2020/2020-08-05-ees-ac-load-composition.pdf?la=en)
- Perth is projected to be the fastest-growing capital by households (older ABS 2011-2036 series, since superseded) [sourced, search snippet]. — [ABS 3236.0 explanatory notes](https://www.abs.gov.au/AUSSTATS/abs@.nsf/Lookup/3236.0Explanatory%20Notes12011%20to%202036)

### Inferences
Ranking (my judgement from the table above plus general climate knowledge; income not assessed):

Best
1. **Brisbane, Gold Coast, Sunshine Coast (south-east Queensland).** About 1.1 million air-conditioned homes with close to two units each, humid subtropical summers, almost no evaporative coolers, and several established operators proving demand. Downside: the most competition, and a real winter trough.
2. **Sydney and coastal NSW (Newcastle, Central Coast, Wollongong, Northern Rivers).** The biggest absolute base (1.85 million splits), humid summers, some winter heating use for a flatter year, and penetration still rising from a low 64%. Half of recent marketplace tasks were in NSW.
3. **Townsville, Cairns, Mackay (north Queensland).** About 230,000 air-conditioned homes, long wet season, year-round running, so the shortest natural repeat interval of any sizeable region. Small enough for one operator to become the known name.
4. **Darwin.** Highest need per household in the country (2.2 splits per household, 97% penetration, cooling-only units) but only about 80,000 households in the whole Territory, so it supports a few vans, not a network.
5. **Perth.** High penetration, many units per home, strong incomes and household growth, but dry heat means less mould and a quarter of units are evaporative. A volume and energy-bill market more than a mould market.

Worst
- **Hobart and Tasmania.** Lowest penetration (56%), fewest units, heating-dominated, small.
- **Canberra.** Small base (about 86,000 splits), a high ducted share (24%), dry climate.
- **Melbourne, for this service.** Large numbers on paper but 28% evaporative, low measured run hours and a dry-summer climate. It improves if reverse-cycle heating keeps replacing gas, which is now politically uncertain.
- **Adelaide** sits in the middle: very high penetration and real two-season use, but dry and 27% evaporative.

### Gaps
- Household income by city was not researched; the "income" leg of the ranking is missing and should be added from ABS Census data.
- Competitor density by city was outside this brief but decides whether the best-looking market (south-east Queensland) is still open.
- City-level stock is inferred from state and NEM sub-region figures, not measured.
