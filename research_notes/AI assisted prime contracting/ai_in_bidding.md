# AI in finding, qualifying, writing and winning service tenders (Australia, late 2026)

How to read these notes:

- **[S]** = sourced: I opened the page (or the PDF) and read the claim there.
- **[SN]** = snippet only: the claim came back in a search summary; I did not open the page. Treat as a lead, check before quoting.
- **[V]** = vendor or consultant claim: the source sells the thing it is praising (or sells the alternative to the thing it is warning about).
- **[OS]** = overseas evidence (UK, US, NZ, Canada, global survey).
- Estimates and assumptions are only in the "Inferences" blocks and are labelled there.

Pages I could not read (not worked around): the Department of Health, Disability and Ageing PDF "Guidance for Artificial Intelligence Use in Grants and Procurement" (HTTP 403); GovBid's tender-cost article (HTTP 503); Safe Work Australia's Dec 2026 "AI and WHS myths busted" infographic (timed out); BWL Group "Procurement hits back against AI content" (page came back empty). Their contents below are from search snippets only, where used at all.

The single most useful hard number found: the Loopio/APMP 2026 benchmark (1,533 respondents, 69% North America, 20% UK, 5% Europe) shows AI use in bids went from 34% to 79% of teams in two years, submissions rose from 153 to 166 a year, hours per bid fell only from 35 to 33, and **win rates fell from 45% to 39%** and shortlist rates from 54% to 46%. The report itself says speed and quality gains from AI "are not turning into win rates".

## 1. Finding and qualifying opportunities

### Takeaway
Finding is cheap and largely solved: paid alert services cost roughly $550 to $1,450 a year and the federal portal has a free official data feed under an open licence. State and council coverage through official feeds is patchy (NSW switched its open contracts API off in 2025; Victoria has no confirmed public API), so a paid aggregator is still the practical way to cover councils. Reading tender packs and building a compliance matrix is the best-evidenced use of AI in the whole process.

### Cited Findings
- **TenderLink** lists monthly plans of $95, $105 and $120 + GST on its own subscription page, with annual options. [SN] — [TenderLink subscribe page](https://illion.tenderlink.com/subscribe-online/)
- **Australian Tenders** starts at about $67 a month (Lite: 1 user, 1 state or territory). [SN] — [capabilitystatement.com.au tender search guide](https://capabilitystatement.com.au/tender/finding/)
- **TenderSearch** listed "from $67 a month or $725 a year"; another guide says 10% off yearly, which does not reconcile, so the annual figure is unconfirmed. **Tenders.Net** pricing is not public. [SN] — [capabilitystatement.com.au](https://capabilitystatement.com.au/tender/finding/); [Security industry tender platforms guide](https://securityindustry.com.au/security-tender-platforms/)
- **TenderHub** Standard plan $550 billed annually. [SN][V] — [TenderHub pricing](https://www.tenderhub.com.au/pricing)
- **Australia Tender Alerts** Starter $599 a year, Professional $799 a year. [SN][V] — [Australia Tender Alerts](https://australiatenderalerts.com/)
- **AusTender has an official OCDS API** (Open Contracting Data Standard 1.1), federal contract notices from 1 January 2013, no API key, rate limits not published, no paging (you narrow the date window). Material is licensed CC BY 3.0 AU, **with exceptions that include Approach to Market material** (that is, the open tender documents themselves are carved out of the open licence). Published by the Department of Finance. [SN, from a third-party catalogue; verify against tenders.gov.au terms] — [Aus Data Catalog: AusTender OCDS API](https://ausdatacatalog.com/apis/austender-ocds-api); [connection guide](https://ausdatacatalog.com/guides/how-to-connect-austender-api-australia)
- **NSW**: the Treasury OCDS-compliant contracts API ran from 2018 and was discontinued in February or March 2025 during the migration to buy.nsw.gov.au (sources disagree on the month). The NSW eTendering site is described by an aggregator as exposing open tenders, planning notices and standing offers through a public API. [SN] — [Demiton: Australia's procurement transparency gap](https://demiton.io/blog/australia-procurement-transparency-gap); [Demiton connector docs](https://docs.demiton.io/connectors/intelligence/tender-portals/)
- **Queensland**: QTenders has a public API used by third-party scrapers for open tenders and awards; contract data is also on data.qld.gov.au as CSV. **Victoria**: no confirmed public API; award notices are HTML only. **VendorPanel** (widely used by councils) has a public tender RSS feed. [SN] — [Demiton connector docs](https://docs.demiton.io/connectors/intelligence/tender-portals/); [Apify AU gov tenders actor](https://apify.com/powersforgood/au-gov-tenders)
- Typical response window: a 2026 snapshot of live Australian tenders (Tender Relief's monitor) gives a **median of 26 days, with a quarter allowing 20 days or fewer**. [S][V] — [The Business Show AU / Scryve](https://thebusinessshow.au/blog-library/ai-now-both-sides-tender-table-heres-wins)
- What AI does well at this stage, per an Australian tender firm's review: requirement extraction, compliance checklists, document summaries and formatting checks. [S][V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- Industry commentary puts about 60% of tender losses at the compliance-check stage; the source itself flags this as an estimate, not research. [S][V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- Contractors' own use (UK/European construction survey, sample not stated): 43% use AI to identify risks in tender documents (7% as first pass, 36% as support). [S][OS] — [RLB Procurement Trends Report 2026](https://www.rlb.com/europe/resources/insights/procurement-trends-report-2026/ai-in-tender-responses)
- Go/no-go discipline is what separates winners: 81% of top performers (50%+ win rate) use a go/no-go process against 75% on average, and go/no-go use fell to its lowest since 2021 in the same year volumes rose and win rates fell. [S][OS] — [Loopio/APMP 2026 Trends Report (PDF)](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)

### Inferences
- (Estimated from the sources above) One person can cover federal, state and council opportunities for about $600 to $1,500 a year in alert subscriptions; a general LLM subscription does the pack-reading. A purpose-built tool is not needed to find or qualify.
- (Assumed) Because open-tender documents are excluded from AusTender's open licence and state portals have their own terms, building a private scraper over tender packs is on weaker ground than using the notice-level feed plus a paid aggregator. This needs each portal's terms read directly.
- The compliance matrix is where AI most clearly earns its keep for a sole bidder, because missed mandatory requirements are a common, avoidable way to lose, and extraction from a long pack is a task LLMs do reliably when the output is checked against the source.

### Gaps
- Did not open the official tenders.gov.au terms of use or the AusTender GitHub repository; licence terms above are from a third-party catalogue.
- No pricing found for VendorPanel (supplier side), Tenders.Net, or Local Buy; nothing found on WA Tenders, SA Tenders or Tasmanian portal feeds.
- No independent accuracy test found for AI compliance-matrix extraction (miss rate on mandatory requirements).

## 2. Writing: bid-writing AI products and general LLMs

### Takeaway
There is now a crowded Australian market of AI tender tools priced from about $79 to $1,000 a month, and enterprise products at US$10,000+ a year. No independent evidence was found that any of them raises win rates; the largest survey available shows time per bid barely moved (35 to 33 hours) while win rates fell. Every win-rate or "60 hours down to 10" figure found is a vendor claim.

### Cited Findings
Australian tools (all prices are vendor-published and [SN] unless noted; GST treatment not verified):
- **Doreva**: $199, $499, $999 a month; per organisation, tiered by concurrent active tenders. — [Doreva](https://doreva.ai/)
- **GovBid**: from $349 a month "for unlimited tender responses"; its own cost article gives a $300 to $1,500 a month range. — [GovBid blog](https://www.govbid.com.au/blog/ai-tender-writing-australia-govbid)
- **TenderBuilt**: $79 to $1,190 + GST a month for self-serve AI drafting. — [TenderBuilt cost guide](https://tenderbuilt.com.au/how-much-does-a-tender-writer-cost-in-australia/)
- **BidShortlist**: $149 per bid pay-as-you-go; $199 a month for up to 15 bids; $499 a month for up to 30. — [BidShortlist](https://bidshortlist.com.au/)
- **Scryve**: $134 to $494 a month plus GST. — [Scryve pricing](https://scryve.io/pricing)
- **GroundWork (Intrawork)**: A$99 a month (one tender seat), A$199 a month for a team. — [Intrawork GroundWork](https://www.intrawork.com.au/groundwork)

International enterprise tools:
- **Responsive**: Emerging edition from US$10,000 a year; higher tiers by quote. **Loopio**: quote only; a competitor estimates about US$1,200 a month. **AutogenAI**: no published price; a competitor estimates US$30,000+ a year. Competitor estimates are not verified list prices. [SN] — [Bidara comparison](https://www.bidara.ai/comparison/ai-proposal-software); [AutoRFP.ai roundup](https://autorfp.ai/blog/best-rfp-software)

Evidence on results:
- 79% of bid teams used generative AI in 2025, up from 34% in 2023; 57% use general tools (ChatGPT and Copilot each 57%), 43% use AI inside RFP software (up from 33%). [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- Average time per response 33 hours, down from 35. Small and midsize businesses 27 hours; enterprise 39; RFP-software users 32. The report says: "a two hour decrease feels small compared to the promise of AI." [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- Section heading in the same report: "Speed & Quality are Top AI Benefits, But They're Not Turning into Win Rates"; teams "are not listing improved win rates as a key benefit of using AI". [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- Top performers spend slightly more time per bid (35 hours against 33) and use AI to analyse quality and check accuracy rather than only to draft. [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- Of AI-using teams, 65% use ChatGPT for response generation but only 33% draw on their own content library (as relayed by TenderBuilt from Loopio/APMP). [S][V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- Vendor time claims: GovBid "60+ hours" to 10 to 15 hours; Australian Tenders "can save 40+ hours per tender"; TenderBuilt's own estimate 30 to 50 hours saved on compliance extraction, first drafts and formatting. None independently verified; TenderBuilt says so of the vendor win-rate claims. [V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/); [Australian Tenders guide page](https://info.australiantenders.com.au/guide-to-procurement-and-ai-use-in-tendering)
- Typical unaided effort cited for a government response: 40 to 80 hours. [S][V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- UK/European contractors: 76% use AI somewhere in tender responses; qualitative answers are the commonest use (8% first drafts, 68% support); only 13% use it in pricing or subcontractor evaluation. [S][OS] — [RLB 2026](https://www.rlb.com/europe/resources/insights/procurement-trends-report-2026/ai-in-tender-responses)
- Confidentiality: Loopio warns against feeding past bids or proprietary data into general AI tools (note Loopio sells the alternative). [S][V][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- A 46% share of Australian businesses using AI do not measure its impact (MYOB, as relayed). [S, secondary] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)

### Inferences
- (Estimated from Loopio) The measured time saving across 1,533 teams is about 6% per bid, not the 60 to 80% vendors quote. The gap is plausibly because teams reinvest the time, and because review, evidence-gathering, pricing and forms were never the drafting step.
- A general LLM with a well-kept answer library (past responses, insurances, policies, referee details, CVs, case studies with real numbers) gives a sole bidder most of what the $200 to $1,000 a month tools sell. The tools' real additions are the pack-parsing interface, the compliance tracker and Australian templates. (Assumed; no head-to-head test found.)
- Pricing schedules are the least AI-assisted part of bidding in the one survey that measured it (13%), which matches the fact that price depends on site measures, labour rates and subcontractor quotes the model does not have.

### Gaps
- No independent (non-vendor) study found comparing win rates for AI-assisted and unassisted bids, in Australia or elsewhere.
- No Australian data on hours per bid for small service tenders specifically; Loopio's sample is mainly North American B2B responders, not sole operators bidding for council work.
- AutogenAI, Loopio and Tendl Australian pricing not found. GovBid's cost article could not be read (503).

## 3. What buyers say about AI-written bids

### Takeaway
As at late 2026 there is no general Australian rule banning or requiring disclosure of AI use in writing a tender; it is set tender by tender, and some agencies have started asking. The Commonwealth's stated position is that suppliers remain fully responsible for what they deliver whether or not AI was used, and existing law on misleading conduct applies to a tender regardless of who or what wrote it. No confirmed Australian disqualification for AI-written content was found.

### Cited Findings
- "There is no blanket prohibition on using AI to assist in writing tender responses in Australia"; "Some agencies are beginning to require disclosure of AI use in tender preparation" (no agencies named). [S][V] — [Australian Tenders](https://info.australiantenders.com.au/guide-to-procurement-and-ai-use-in-tendering)
- The Commonwealth Procurement Rules (November 2025) contain no specific provision on suppliers using AI to write responses; no formal declaration requirement exists; Queensland and Victoria have no specific policy on supplier AI use in tender writing; NSW has an AI procurement guide and assurance framework (aimed at buying AI); the author found no confirmed Australian case of disqualification for AI-generated content. [S][V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- APS AI Plan (2025): suppliers on whole-of-government panels must advise of any planned AI use (in delivery) when responding to requests for quote; new ClauseBank clauses say contractors remain responsible for their services "regardless of whether generative AI is used in their development or delivery", plus a transparency clause that agencies use to meet probity obligations. [SN, news report quoting the plan] — [Port News / ACM syndicated report](https://www.portnews.com.au/story/9110516/new-ai-plan-for-the-aps-sets-out-expectations-for-contractors/)
- The DTA Policy for the Responsible Use of AI in Government v2.0 binds agencies, not suppliers directly; sources give 15 December 2025 as commencement and 15 June 2026 for the first mandatory requirement. [S][V] / [SN] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/); [Australian Tenders policies blog](https://info.australiantenders.com.au/blog/policies-frameworks-ai-tendering-australia-new-zealand)
- The Department of Health, Disability and Ageing published "Guidance for Artificial Intelligence Use in Grants and Procurement" (file dated December 2026), described in search results as expecting providers to use AI responsibly and transparently. **I could not open it (403).** [SN] — [health.gov.au PDF](https://www.health.gov.au/sites/default/files/2026-12/guidance-for-artificial-intelligence-use-in-grants-and-procurement.pdf)
- Buyers are using AI too. K&L Gates (April 2026) advises WA local governments that AI can sort, summarise and do preliminary assessments of tenders but "cannot replace the need for human decision making", and recommends tender terms that disclose AI use in assessment, reserve the right to disregard its output, and obtain bidders' consent and a waiver. It also warns bidders may "curate" responses so an AI rates them well, for example by overstating financial capacity or experience. [S] — [K&L Gates via National Law Review](https://natlawreview.com/article/can-local-governments-western-australia-use-ai-assess-tenders-and-expressions)
- A Sparke Helmore procurement guide recommends that requests for tender ask tenderers about any AI they intend to use and state whether the agency may use AI in evaluation. [SN] — [Sparke Helmore guide](https://www.sparke.com.au/custom/files/docs/short20guide20to20comply20with20voluntary20standard.pdf)
- Overseas, disclosure is already standard in places: UK PPN 02/24 (March 2024; carried into PPN 017 for newer procurements) says AI use in bids is not banned, lets buyers add a disclosure question, and says the answers are for information only and must not be scored. European Commission tender specifications require tenderers to state whether large language models were used. [SN][OS] — [Trowers & Hamlins on PPN 02/24](https://www.trowers.com/insights/2024/april/ppn-0224-improving-transparency-of-ai-use-in-procurement); [Burges Salmon](https://www.burges-salmon.com/articles/102j46e/improving-ai-transparency-in-procurement-procurement-policy-note-02-24/); [EC tender specifications example](https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/tender-details/docs/5b19c4de-a562-4fc7-b4d3-081a496cdd2a-CN/Tender%20specifications_V1.pdf)
- Evaluator reaction: evaluators usually cannot prove AI use but recognise generic, formulaic answers; a case attributed to NZ consultancy Plan A had an AI-generated answer score in the "major reservations" band after evaluators received a near-identical answer from a competitor; Executive Compass: "trained evaluators are looking for the best solution, not the best writing"; AI answers that look alike across bidders produce tied scores that are then decided on price. [S][V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/). Note: I opened Plan A's March 2026 article and it does **not** contain the "major reservations" case, so that anecdote is unverified at source. — [Plan A](https://plana.co.nz/ai-will-not-win-your-tender-people-will/)
- Plan A (NZ): "AI-generated responses often sound authoritative but misinterpret the question"; generic language "scores 'adequate' instead of 'excellent'". [S][V][OS] — [Plan A](https://plana.co.nz/ai-will-not-win-your-tender-people-will/)
- "Generic, machine-flavoured responses have become instantly recognisable, and instantly cullable." [S][V] — [The Business Show AU / Scryve](https://thebusinessshow.au/blog-library/ai-now-both-sides-tender-table-heres-wins)
- Liability: section 18 of the Australian Consumer Law covers business-to-business dealings including tenders and proposals; no intent or carelessness is needed, so an honestly believed but false statement can still breach it; section 236 allows damages. Capability claims are representations and can also engage section 29 (which carries penalties; section 18 itself does not). [SN, legal blogs; sources conflicted on penalties] — [Artificer Legal: misrepresentation in business contracts](https://artificer.legal/misrepresentation-business-contracts); [Stonegate Legal](https://stonegatelegal.com.au/misrepresentation-in-commercial-contracts-under-australian-law/)
- The Australian precedent for AI errors in government work: Deloitte Australia agreed in October 2025 to repay the final instalment of a A$440,000 Department of Employment and Workplace Relations contract after its report was found to contain a fabricated quote from a Federal Court judgment and references to non-existent research; the corrected version disclosed use of Azure OpenAI GPT-4o. No further penalty was reported. [SN, multiple news outlets] — [The Register](https://www.theregister.com/2025/10/06/deloitte_ai_report_australia/); [Fortune](https://fortune.com/2025/10/07/deloitte-ai-australia-government-report-hallucinations-technology-290000-refund/)

### Inferences
- The practical risk for a sole bidder is not "being caught using AI". It is (a) a false statement of experience, staff, licences or insurances that becomes a contract warranty and a section 18 exposure, and (b) answers so generic they score mid-band and leave price to decide.
- (Assumed, standard tender practice; not verified against a specific document in this research) most conditions of tendering already include a declaration that the information is true and correct and a right to exclude or terminate for false or misleading information, so no AI-specific clause is needed for a buyer to act.
- Expect disclosure questions to spread in Australia through 2027: the UK and EU already ask, Commonwealth panels ask about delivery, law firms are advising councils to write AI terms into tender conditions, and a federal department issued grants-and-procurement AI guidance in December 2026.

### Gaps
- No primary Australian tender document with an AI-use declaration was located and read; "some agencies ask" rests on commercial blogs.
- The health.gov.au guidance (the most relevant primary document found) could not be read.
- Did not verify the ClauseBank wording, the NSW or other state procurement boards' positions, or any council's conditions at source.
- No evidence found of AI-text detection software being used by Australian evaluators.

## 4. What actually decides small service tenders

### Takeaway
In council service tenders price is commonly 30 to 65% of the score, local-supplier preference is worth about 5%, and the rest goes to demonstrated capability, past performance and capacity, which are checked through referees. Incumbents keep roughly half to three-quarters of re-tenders in the overseas data that exists. Better writing moves the non-price score only where there is real evidence behind it.

### Cited Findings
- Monash City Council (Vic) cleaning tender, 2020: minimum 60% price weighting unless Council approves otherwise, 40% non-price. [SN, council report] — [Monash council report](https://www.monash.vic.gov.au/files/content/public/about-us/council/council-meetings/agendas-minutes/2020/25-august-2020/4.2-report-council-meeting-25-august-2020.pdf)
- Tasman Council (Tas) cleaning tender: value for money (tendered price) 65%. [SN] — [Tasman Council tender document](https://www.tasman.tas.gov.au/wp-content/uploads/2015/08/Cleaning-of-Tasman-Council-Facilities.pdf)
- Katherine Town Council (NT) cleaning tender, 2022: past performance 15%, local development 30%, value adding 5%, capacity 20%, price 30%. [SN] — [Katherine RFT T22-13](https://www.katherine.nt.gov.au/documents/416/t22-13-4-request-for-tender-cleaning-all-locations-may-2022)
- Moorabool Shire (Vic): 5% local price preference in evaluation. Camden Council (NSW): 5% weighting to local suppliers on purchases over $100,000, and "Council may also ask you to provide referees to verify your capabilities and work experience". [SN] — [Moorabool local supplier guide](https://www.moorabool.vic.gov.au/files/content/public/v/15/services-and-support/business-support/council-procurement/local-supplier-tender-ready.pdf); [Camden: evaluating tenders](https://www.camden.nsw.gov.au/guide-to-doing-business-with-council/evaluating)
- Shire of Murray (WA) cleaning tender, 2026: lowest price not necessarily accepted; assessed on value for money. [SN] — [Shire of Murray minutes](https://www.murray.wa.gov.au/documents/842/t261-provision-of-cleaning-services-confirmed-minutes)
- A commercial guide says price is typically 30 to 40% in cleaning tenders. [SN][V] — [Australia Tender Alerts](https://australiatenderalerts.com/blog/cleaning-tenders-government-australia/)
- Incumbent retention (no Australian data found): US federal service recompetes FY2026, 206 contracts, incumbents kept about 58%; 89% when only one offer came in; 44% with four or more offers. [SN][OS] — [GovCon Wire / Cleatus](https://www.govconwire.com/articles/yigit-guney-cleatus-federal-recompete-incumbent-win-rate-fy2026)
- Quebec open data, 54,500 re-tenders: retention about 39% in civil engineering and close to 75% in recurring goods; the previous winner re-bids in only 31% of cycles and loses 44% of the time when it does. [SN][OS] — [Adjudica](https://adjudica.ca/en/blog/why-you-lost-the-tender-quebec)
- Where writing loses: methodology needs site-specific detail AI cannot access; CVs, WHS plans and project references "must reflect reality and are often verified later"; local knowledge such as council preferences and subcontractor capacity cannot be generated. [S][V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- "The first cut is won with specificity: evidence, local knowledge"; "speed without strategy simply produces more polished losing bids." [S][V] — [The Business Show AU / Scryve](https://thebusinessshow.au/blog-library/ai-now-both-sides-tender-table-heres-wins)
- Only 13% of teams blame their own proposal quality for losses. [S, as relayed][OS] — [The Business Show AU / Scryve](https://thebusinessshow.au/blog-library/ai-now-both-sides-tender-table-heres-wins)
- Once shortlisted, odds are good: the gap between shortlist rate (46%) and win rate (39%) is 7 points; "the challenge appears to be getting shortlisted in the first place". [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)

### Inferences
- Writing changes the outcome in three places: passing the compliance gate (complete, on time, every mandatory item answered), lifting a non-price score from mid-band to top-band **when there is real evidence to cite**, and making a methodology read as specific to this site. It does not change price, does not create referees or a delivery history, and does not overcome a satisfied buyer with a known incumbent.
- For a new entrant with no contract history, the binding constraint is evidence (referees, comparable contracts, named staff), not prose. With price at 30 to 65% and past performance and capacity scored separately and verified, a well-written bid from a firm with no track record should expect to score low on the criteria writing cannot fix. (Estimated from the weightings above.)
- The incumbent data implies the best targets are re-tenders where the incumbent is not returning or is known to be performing badly, and tenders with few bidders. (Estimated from Quebec and US figures; Australian applicability assumed.)

### Gaps
- No Australian study of incumbent retention or bidder counts in council service tenders found.
- Council examples were read from search snippets, not opened; weightings should be checked in the linked documents.
- No direct statements from Australian procurement officers were found on what tips small service tenders; the practitioner views here come from bid consultants and vendors.

## 5. Volume strategy: can one person bid for far more, and what happens when everyone does?

### Takeaway
AI does make it mechanically possible to submit more bids, and the market has already done so, with the measurable result that win and shortlist rates fell. The evidence supports using AI to be more selective and more specific per bid, not to multiply submissions. Evidence that buyers are being "flooded" is anecdotal; evidence that they are changing how they evaluate is mostly recommendation rather than documented practice.

### Cited Findings
- Average team submitted 166 responses in 2025 (153 the year before); 49% responded to more, 35% about the same; 68% received more RFPs. [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- Win rate fell to 39% from 45%, the lowest in the survey's seven years; shortlist ("advancement") rate fell to 46% from 54%. North American win rate 37% (from 44%); UK 47%. [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- The report's own reading: "volume is up, while win rates are not"; teams became "less selective and less likely to use a go/no-go process"; "more is not always better". It attributes the fall partly to the economy as well as volume. [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- SMBs "struggle more than their larger counterparts with resourcing and win rates". [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- AI has also made it cheaper for buyers to issue tenders in the first place. [S][V] — [The Business Show AU / Scryve](https://thebusinessshow.au/blog-library/ai-now-both-sides-tender-table-heres-wins)
- A vendor's observation: firms that use AI simply to bid more without tightening qualification "generally see win rate fall and cost per win rise". [SN][V] — [Arched](https://arched.ai/resources/ai-bid-management-software)
- Buyer-side advice (RLB): assume qualitative answers may be machine-assisted; write questions that test project-specific understanding; weight proof points and examples more; use interviews and clarification stages to check that written answers connect to the real team and method; judge "credibility, relevance, and verifiable substance rather than polish". [S][OS] — [RLB 2026](https://www.rlb.com/europe/resources/insights/procurement-trends-report-2026/ai-in-tender-responses)
- Contrary view: one 2026 market analysis claims the feared homogenisation of AI-assisted bids "has not materialised"; sourcing unclear. [SN] — [Vanderhelm Research](https://vanderhelmresearch.org/whitepapers/2026-comparative-market-analysis-ai-bid-writing-tender-automation)

### Inferences
- (Estimated from Loopio) Across the surveyed market, about 8% more bids were submitted and the win rate dropped six points, so the average team won fewer contracts in absolute terms (roughly 65 against 69) despite bidding more. Volume alone has a negative return at the market level.
- For a sole bidder the cap on volume is not drafting time. It is site visits, pricing each job, obtaining subcontractor quotes, and the capacity to mobilise if two bids land at once. AI removes none of these. (Assumed.)
- Likely buyer responses over the next two years, in order of how well supported they are: more weight on verifiable evidence and referees (recommended by RLB), more clarification interviews (recommended), disclosure questions (already in UK and EU), mandatory site attendance and pass/fail gates (assumed; no source found documenting a change).

### Gaps
- No quantified evidence found of Australian buyers receiving more bids per tender, or of documented changes to word limits, interviews, site visits or gates in response to AI.
- No data on bidder counts per tender over time in Australia.
- Loopio's sample skews to North American B2B and to teams, not sole operators; the direction is informative but the numbers do not transfer directly.

## 6. Setting up to deliver with AI (management systems, SWMS, policies, contracts)

### Takeaway
AI is good at producing first drafts of policies, procedures, registers, forms and induction material, and auditors do not care who wrote them. Certification is awarded for an implemented system with records and staff who work to it, which AI cannot generate, and regulators say a generic safe work method statement is not compliant until reviewed for the specific site. First-year certification for a micro-business runs from roughly $7,000 to $28,000 per standard on consultant-published figures.

### Cited Findings
- Auditors check whether the documented system matches actual practice and "do not check whether documentation was written by AI or humans". [SN][V] — [CertBetter](https://certbetter.com/blog/how-artificial-intelligence-is-changing-the-iso-certification-process); [My ISO Consultants](https://www.myisoconsultants.com/post/how-ai-generated-procedures-can-lead-to-iso-audit-failures-my-iso-consultants)
- Where AI-built systems fail at audit (Australian consultancy): generic organisational context; plausible risks that do not match real operations; documents with no records behind them; invented clause numbers and controls; polished procedures staff have never read. A certificate is for "a conforming, implemented, provable system, not for documentation". The internal audit must be objective and impartial. [S][V] — [Streamline ISO Consultants](https://streamline.business/building-iso-system-with-ai-where-it-goes-wrong/)
- What AI is fine for, same source: first drafts of policies and procedures, turning rough notes into structured documents, explaining clauses in plain English, mapping activities to clauses, a starting risk register to be reviewed. It can reduce implementation-support cost; the certification body audit and a genuine internal audit remain. Certification is through JAS-ANZ accredited bodies. [S][V] — [Streamline](https://streamline.business/building-iso-system-with-ai-where-it-goes-wrong/)
- Costs (AUD, first year, small business, all consultant or vendor figures that disagree): ISO 9001 $7,000 to $25,000 over three to six months, or a minimum of $10,000 to $15,000; certification-body fees alone $3,000 to $6,000 for stage 1 and 2 under 20 staff. ISO 45001 $15,000 to $22,000 for 5 to 15 employees, or $14,000 to $28,000 for low to medium risk. ISO 14001 consultancy $6,000 to $20,000 plus certification-body fees. Surveillance audits $2,000 to $5,000 a year. [SN][V] — [Streamline ISO 9001 cost](https://streamline.business/iso-9001-certification-cost-australia/); [Citation Group](https://citationgroup.com.au/resources/how-much-does-iso-certification-cost-in-australia/); [CertBetter 9001](https://certbetter.com/blog/iso-9001-certification-cost-australia-2026-real-prices-from-50-providers); [CertBetter 45001](https://certbetter.com/blog/iso-45001-certification-cost-australia-2026-real-prices-from-50-providers); [Cert360](https://cert360.com.au/how-much-does-iso-certification-cost-australia/)
- Safe work method statements: SafeWork NSW allows a generic one for recurring high-risk work only after it is reviewed against site-specific hazards and risks. WorkSafe ACT: a generic one used across workplaces "may not meet the requirements" unless reviewed and amended for the specific workplace. The Office of the Federal Safety Commissioner: one that has not been made site specific will not meet its requirements. [SN, regulator pages] — [SafeWork NSW](https://www.safework.nsw.gov.au/your-industry/construction/construction/general-requirements/prepare-safe-work-method-statement); [WorkSafe ACT](https://www.worksafe.act.gov.au/health-and-safety-portal/managing-safety/safe-work-method-statements); [OFSC fact sheet](https://www.fsc.gov.au/sites/default/files/2022-08/Fact%20Sheet%20%E2%80%93%20Safe%20Work%20Method%20Statements%20%28SWMS%29.pdf)
- A vendor of an AI generator says the same of its own output: a generated statement is "a template, not a compliant site document" and does not by itself discharge duties under WHS law. [SN][V] — [Plexa SWMS generator](https://www.plexapro.com/tools/swms-generator)
- Safe Work Australia published AI and WHS material in July and December 2026 (fact sheet on opportunities and risks; "myths busted" infographic). I could not open the infographic; no regulator statement specifically about AI-drafted safety documents was found. [SN] — [Safe Work Australia fact sheet, July 2026](https://www.safeworkaustralia.gov.au/sites/default/files/2026-07/aidigitaltech_opportunities_risks_factsheet_july2026.pdf); [managing risks page](https://www.safeworkaustralia.gov.au/safety-topic/hazards/digital-technologies-ai/pcbu-information/managing-risks)

### Inferences
- A person can credibly produce an uncertified but coherent WHS, quality and environmental document set with AI in days. Many small council tenders accept "a system aligned to" the standard, with certification required or weighted more heavily on larger contracts. (Assumed; check each tender's mandatory criteria. Not sourced in this research.)
- The hard part of certification for a new business is that there is nothing to audit yet: no jobs, no records, no internal audit, no management review. Typical practice is that a certification body wants some months of operating records first. (Assumed from general practice and consistent with the "three to six months" figure; not confirmed with a certification body.)
- Human expert still required: a competent person to make each safety document site-specific and to consult the workers doing the job; an independent internal auditor; a lawyer for subcontractor agreements, because head-contract terms (indemnities, insurance levels, security of payment, sham-contracting and labour-hire licensing risk) must flow down correctly and an AI draft will not know the head contract or state law nuances. (Assumed; legal points not researched here.)

### Gaps
- No statement found from JAS-ANZ or a named certification body on AI-generated management systems; all commentary is from consultants who sell implementation help.
- No certification-body quote obtained for a one or two person business; all costs are consultant-published ranges that conflict.
- Did not research legal requirements for subcontractor agreements, labour-hire licensing or what tenders at different values require by way of certification.

## 7. Operating with AI (scheduling, compliance tracking, inspection, phone and email agents)

### Takeaway
The tooling exists and is cheap at the front end (AI phone agents from about $49 a month), but research here is thin: contractor-compliance platforms mostly price by quote, are built for larger principals, and nothing found documents what small Australian facilities or property service firms actually run.

### Cited Findings
- AI phone agents sold to Australian trade and service businesses cost about $49 to $399 a month, with extra minutes, setup, SMS and numbers on top. [SN][V] — [LeadAI cost guide](https://www.leadai.com.au/guides/ai-receptionist-cost)
- ServiceM8's Phone Agent is about A$49 a month for 500 minutes then 8c a minute, on top of a ServiceM8 subscription (an older page says about $32). [SN][V] — [LeadAI: AI staff for trades](https://www.leadai.com.au/guides/ai-staff-for-trades-australia); [Buzzlink](https://www.buzzlinkconnect.com.au/learning-centre/resources/best-ai-receptionist-for-tradies-australia)
- Other examples: Johnni from $139 a month + GST; Aussie AI Agency from $149 a month ex GST; Leva Relay A$199 a month flat. [SN][V] — [Johnni](https://johnni.ai/); [Aussie AI Agency](https://aussieaiagency.com.au/ai-receptionist-for-tradies); [aistaff.au comparison](https://aistaff.au/)
- Contractor compliance platforms: Cm3, Rapid Global, LinkSafe, HSI Donesafe and WHS Monitor price by quote. Rapid Global tracks expiry of insurances and licences with automated reminders. [SN][V] — [Altora comparison](https://www.altora.com/contractor-management-system/compare/); [DDDI guide](https://dddi.com.au/insights/industry/contractor-management-software)
- Cm3 is paid by the contractor, not the client: reported at $399 to $3,045 a year ex GST by risk profile (another source says $650 + GST), covering unlimited clients. Sources conflict. One source reports Achilles completed its purchase of Cm3 on 2 November 2026 (single source). [SN] — [Software Finder: Cm3](https://softwarefinder.com/governance-risk-compliance-software/cm3-contractor-management); [IHSEQ comparison](https://www.ihseq.com.au/cm3-vs-avetta-vs-cbre-pulse-vs-rapid-global/)
- ComplyFlow advertises a free starter plan for up to 5 users and 5 sites. [SN][V] — [ComplyFlow](https://www.complyflow.com/blog/best-contractor-management-software-australia)

### Inferences
- Cm3-type prequalification cuts both ways for a prime contractor: larger clients will require **you** to be prequalified on their chosen platform (a cost of entry and another document check AI cannot shortcut), and you can require the same of your subcontractors at their expense. (Estimated from the contractor-pays model.)
- For a micro prime contractor the minimum workable stack is a job-management app with scheduling, photo forms and invoicing, a document-expiry register for subcontractor licences and insurances, and an AI phone or email front door that logs requests. All of this is under roughly $300 to $500 a month. (Estimated from prices above plus assumed job-management pricing, which was not researched.)
- AI phone agents are marketed to tradies taking new-customer calls. A contract help desk with response-time obligations is a different duty; no evidence was found either way on buyers accepting an AI agent as the contract's service desk. (Assumed.)

### Gaps
- Nothing found on what small Australian facilities, cleaning or property service firms actually use; nothing on Simpro, Fergus, SafetyCulture pricing or AI features, or on photo-inspection and client-reporting tools.
- No independent evidence on AI phone agent reliability or customer acceptance.
- This question needs its own research pass; the findings above are price leads only.

## 8. The honest limits and failure stories

### Takeaway
AI cannot attend the site, hold the relationship, be the named accountable person, supply referees, or make a claim true. The documented failures are of two kinds: fabricated content getting through review (Deloitte), and generic content scoring in the middle while price decides. No documented case of a fully automated bidding operation succeeding or failing was found.

### Cited Findings
- AI cannot access site conditions, so methodology written without a visit is generic; hallucinations can produce "invented case studies, incorrect compliance claims, or fabricated statistics"; local knowledge cannot be replicated. [S][V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- A senior bid reviewer shown raw ChatGPT output judged it would score low "for ambiguity, unanswered questions, and lack of evidence" (Contracts Advance test, as relayed). [S][V][OS] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- AI responses "often sound authoritative but misinterpret the question"; "What it should never replace is human judgement." [S][V][OS] — [Plan A](https://plana.co.nz/ai-will-not-win-your-tender-people-will/)
- Human decision-making cannot be replaced on the buyer's side either. [S] — [K&L Gates](https://natlawreview.com/article/can-local-governments-western-australia-use-ai-assess-tenders-and-expressions)
- Accountability stays with the supplier: Commonwealth clauses say contractors remain responsible "regardless of whether generative AI is used". [SN] — [Port News / ACM](https://www.portnews.com.au/story/9110516/new-ai-plan-for-the-aps-sets-out-expectations-for-contractors/)
- Deloitte Australia, October 2025: partial refund on a A$440,000 federal contract after fabricated citations and a made-up court quote; a Greens senator called for the full amount back. [SN] — [The Register](https://www.theregister.com/2025/10/06/deloitte_ai_report_australia/)
- Market-level failure of volume: more bids, lower win and shortlist rates (section 5). [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- Referees and experience are verified after submission. [SN]/[S][V] — [Camden Council](https://www.camden.nsw.gov.au/guide-to-doing-business-with-council/evaluating); [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)

### Inferences
- The "win with AI, then use AI to set up to deliver" sequence has a structural problem: the scored criteria in small service tenders (past performance, capacity, referees, named staff, existing systems) ask about what exists **before** the bid. AI can document a capability; it cannot backdate one. The gap has to be closed by something real: a subcontractor or partner whose track record can honestly be put forward, small direct-quote jobs below tender thresholds to build referees, or a joint bid. (Inference from sections 3 and 4.)
- Stating future capability as present capability is the specific line that turns an AI-polished bid into a misleading one. (Inference from the section 18 material.)
- Tasks that stay human, by this evidence: site visit and measure; pricing and the decision to carry the risk; choosing and vetting subcontractors; referee relationships; signing declarations; clarification interviews and presentations; being the contract manager the client phones.

### Gaps
- No documented case found of an AI-led or fully automated bidding business, successful or failed. The idea is being marketed, but there is no public outcome data.
- No Australian case found of a contract terminated or a tenderer excluded for AI-fabricated claims.

## 9. A realistic one-person workflow, hours, and pre-submission checks

### Takeaway
A defensible estimate is that AI takes a small service tender from roughly 40 to 80 hours down to about 20 to 35 for a first bid and 10 to 20 once an answer library exists, with the remaining hours being the parts that decide the result. The independent benchmark shows much smaller savings in practice than vendors claim, so plan on the conservative end.

### Cited Findings
- Unaided: 40 to 80 hours for a government response (consultant estimate); survey average 33 hours across all team types and 27 hours for small and midsize businesses, already including widespread AI use. [S][V] / [S][OS] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/); [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- Vendor claims with AI: 10 to 15 hours (GovBid); 30 to 50 hours saved (TenderBuilt). [V] — [TenderBuilt](https://tenderbuilt.com.au/ai-tender-writing-australia/)
- Measured: two hours saved per bid year on year as AI use reached 79%. [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)
- Median Australian response window 26 days; a quarter are 20 days or fewer. [S][V] — [The Business Show AU / Scryve](https://thebusinessshow.au/blog-library/ai-now-both-sides-tender-table-heres-wins)
- Best practice from top performers: go/no-go first; separate reviews for compliance, then clarity; use AI to check quality and accuracy, not only to draft. [S][OS] — [Loopio/APMP 2026 report](https://link.loopio.com/hubfs/Content%20Pieces/FY26%20Trends%20Report/trends-report-2026-digital-Master.pdf)

### Inferences
All hours below are **my estimates**, built from the ranges above; none is measured.

| Step | Without AI | With AI | What AI does | What stays human |
|---|---|---|---|---|
| 1. Alerts and triage (per week, not per bid) | 2 to 3 h | 0.5 h | Summarises notices against a fixed profile | Deciding the profile |
| 2. Read the pack, list mandatory items, build compliance matrix | 4 to 8 h | 1 to 2 h | Extraction, matrix, list of questions to ask the buyer | Checking every "must" against the source pages |
| 3. Go/no-go | 1 h | 0.5 h | Scores against written rules (incumbent? referees fit? insurance level? site within reach? price weighting?) | The decision |
| 4. Site visit, briefing, clarification questions | 3 to 6 h | 3 to 6 h | Nothing | All of it |
| 5. Pricing and subcontractor quotes | 6 to 15 h | 5 to 12 h | Schedule layout, arithmetic checks, rate comparisons | Measures, rates, quotes, margin, risk |
| 6. Draft responses to each criterion | 15 to 30 h | 3 to 6 h | First drafts from the answer library and site notes, word-limit fitting | Supplying real evidence; rewriting anything generic |
| 7. Attachments (insurances, licences, policies, CVs, referees, forms) | 4 to 8 h | 2 to 4 h | Checklist, form filling from a master record | Confirming referees, currency of certificates, signatures |
| 8. Review and submit | 4 to 8 h | 3 to 5 h | Scoring the draft against the criteria as a mock evaluator, cross-checking figures | Final read, declarations, upload a day early |
| **Total per bid** | **about 40 to 75 h** | **about 18 to 35 h** (10 to 20 h for a repeat of a similar bid) | | |

- Tool cost for this workflow: (estimated) $50 to $130 a month for an alert service plus $30 to $60 a month for a general LLM subscription; add $80 to $500 a month only if a purpose-built tender tool proves its worth.
- At a 26-day median window, one person working part-time on bids could plausibly sustain two to four serious submissions a month. Steps 4 and 5 are the limit, not step 6.

Checks a human must do before submitting (derived from sections 3, 4, 6 and 8):
1. Every factual claim traces to a document you hold: contract names, dates, values, staff, qualifications, licences, insurance levels, certifications. Delete anything that does not.
2. Nothing planned is written as if it exists. Future tense for future capability.
3. Every referee has agreed, knows the bid is in, and will say what the bid says.
4. Every mandatory requirement in the matrix is answered, in the buyer's format, within limits, with the right form versions.
5. Prices agree across the schedule, the narrative and the forms; rates cover award wages and on-costs.
6. The methodology names this site's actual conditions seen on the visit.
7. Any AI-use question or declaration in the conditions is answered truthfully; check the conditions for one each time.
8. No confidential buyer material was put into a tool whose terms allow training on it.
9. Subcontractors named in the bid have agreed in writing and their licences and insurances are current.
10. You could deliver it if you won it next month, alongside anything else outstanding.

### Gaps
- No measured hours-per-bid data exists for a sole operator bidding for small Australian service contracts, with or without AI; the table is an estimate.
- No evidence on win rates for new entrants in small council service tenders, so the expected number of bids per win cannot be given from sources.
