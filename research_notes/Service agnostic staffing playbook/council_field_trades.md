# Council seat: outdoor, equipment-heavy and mobile services

Reviewed: `reports/Service business staffing playbook.md` (26 December 2026).
Method: walked every section and gate as if launching each of nine services: pressure washing, gutter cleaning, rubbish removal, removalists (two-person truck crews), mobile car detailing, pool servicing, bin cleaning, dog walking, commercial office cleaning at night.

Evidence labels used here: **checked** means confirmed by a web search in this pass (source linked); **unverified** means from general knowledge or reasoning, not checked. Eight searches were run; everything else is unverified and needs a primary source before it is sold.

Verdict in one line: the gates that test behaviour (instruction, reply window, punctuality, structured scoring, paid trial) survive every service. Almost everything else that looks like "core" is house cleaning with the serial numbers filed off. The claim in the modules section that "only the trial task list, the award and a few risks change" is false: at least sixteen things change (listed at the end of part 1).

---

## 1. Ranked defects

Severity: **breaks** = following the playbook as written produces a wrong, unlawful, unsafe or impossible result for that service; **weakens** = the rule still runs but gives a worse answer or misses the main risk; **cosmetic** = wording only.

### Breaks

**D1. "Households only" is presented as a core rule; it is a Victorian cleaning rule.**
Where: opening paragraph ("selling to households only"); "Two rules decide what work to accept"; "The low-friction rule is residential only until a licence is budgeted".
Exposed by: commercial office cleaning (the whole service is excluded by the core); also pressure washing, bin cleaning, rubbish removal, removalists and pool servicing, all of which have ordinary business clients (strata, shops, offices) and where the labour hire deeming does not obviously apply, because the Victorian deeming is specific to cleaning at commercial premises.
Checked: the Labour Hire Authority says commercial cleaning businesses generally need a licence, and a business that provides workers to clean commercial premises is taken to provide labour hire ([LHA](https://www.labourhireauthority.vic.gov.au/commercial-cleaning); [LHA Q&A](https://www.labourhireauthority.vic.gov.au/latest-news/licensing-qa-do-commercial-cleaners-need-a-labour-hire-licence/)). Amendments reported October 2026 tighten the cleaning definitions; details unverified.
Fix (core): delete "households only" from the core thesis. Replace with a business-level **licence-to-operate gate** that runs before any hiring: for this service, this client type and each state and council, list every licence, permit and registration the business needs. "Residential only" becomes one possible output for cleaning in Victoria, Queensland and South Australia. For commercial cleaning the licence is the entry ticket and the module says so.

**D2. The award, and every number that hangs off it, is hard-wired to the Cleaning Services Award.**
Where: cost table; "Check the award's minimum engagement"; the Pay section (no piece rates, Level 2 and 3 step, minimum engagement by area cleaned, travel between sites); trial cost of "three hours at $33.85"; Gate 1.
Exposed by: every service except commercial cleaning.
Checked:
- Removalists: Road Transport and Distribution Award; covers furniture remover's assistants; no removalist classification, graded as transport workers by vehicle ([FWO summary](https://www.fairwork.gov.au/awards-and-agreements/awards/award-summary/ma000038-summary); [FWO on classification](https://www.fairwork.gov.au/tools-and-resources/library/K600110_Classification-for-furniture-removalists-in-the-Road-Transport-Award)).
- Rubbish removal: Waste Management Award covers collecting, transporting, handling and disposing of waste to the exclusion of other awards; whether a small junk-removal business is "waste management industry" was **not settled** by the sources ([FWO summary](https://www.fairwork.gov.au/awards-and-agreements/awards/award-summary/ma000043-summary)). The Road Transport Award excludes anyone covered by the Waste Award.
- Mobile car detailing: Vehicle Repair, Services and Retail Award likely applies (secondary source only); detailer classification level not found ([FWO summary](https://www.fairwork.gov.au/awards-and-agreements/awards/award-summary/ma000089-summary)).
- Dog walking: the Animal Care and Veterinary Services Award **expressly excludes dog walkers** ([FWO summary](https://www.fairwork.gov.au/awards-and-agreements/awards/award-summary/ma000118-summary)); Miscellaneous Award coverage is probable but unconfirmed.
- Unverified: pressure washing and gutter cleaning (Cleaning Services Award, Miscellaneous Award or a building award if on construction sites); bin cleaning (Cleaning or Waste); pool servicing (no award identified in this pass).
Fix (core): make "run the Fair Work award finder and record the answer" Gate 0, with a fixed output record: award and classification; casual minimum engagement; whether piece rates are allowed; when paid time starts (depot, home, first job); travel and vehicle allowances; shift, weekend and overtime penalties; tickets or allowances (height, driving grade); the next classification step for a lead hand. Include a "no award clearly applies" branch (Miscellaneous Award or national minimum, written advice kept on file). The cost table becomes a formula fed by that record, not a table of cleaning figures.

**D3. "Casual" is baked into the default; it is the wrong default wherever hours are fixed.**
Where: opening paragraph; "the default is casual employees on the award".
Exposed by: commercial office cleaning at night (same site, same hours, every weeknight for the life of the contract: this is part-time work, 25% loading is wasted money and the casual conversion pathway applies anyway); pool servicing and bin cleaning on fixed rounds.
Fix (core): the default is "employee on the award"; **casual or part-time is a parameter** set by job pattern (D9). Fixed recurring hours gives part-time; variable or seasonal demand gives casual.

**D4. The contractor conclusion and its cost table assume labour-only work.**
Where: "Four separate tests mean the on-costs follow the worker anyway"; cost table rows 2 and 3; "the only contractor lane worth keeping is a whole round".
Exposed by: removalists (owner-driver with own truck), rubbish removal (truck plus tip fees can be a large share of the price), pressure washing and bin cleaning (operator-owned rig), pool servicing (own van, stock of chemicals). Where the contract is not more than half labour, the ATO super rule the playbook leans on does not bite, and the "Equipment" and "Price" rows of the contractor gate pass naturally. The playbook's sentence "the contractor route looks cheaper and is not" is then not established.
Also missing (unverified, from general knowledge): owner-drivers have their own regimes (Victorian Owner Drivers and Forestry Contractors Act, NSW Industrial Relations Act chapter 6, WA owner-driver law, and the Fair Work "regulated road transport contractor" provisions including unfair contract termination). The playbook mentions none of these and a removalist module must.
Fix (module parameter): **labour share of the job price** and **who owns the vehicle and plant**. The core keeps the contractor gate table unchanged (it survives) but the headline becomes conditional: "employ, unless the worker brings a vehicle and plant worth more than X and prices by result, in which case run the contractor gate". The dead middle lane (hourly individual on an ABN using the owner's gear) stays dead for every service.

**D5. The hard filter and availability script assume the worker's own car.**
Where: Gate 1 ("licence and car requirement"); Gate 2 ("licence, vehicle"); Gate 5 ("licence and registered, insured car"); risk register row "Workers' own cars".
Exposed by: removalists (company truck; the driver needs a licence class above a car licence once the truck exceeds 4.5 t GVM, unverified; the offsider needs no licence at all and is wrongly filtered out); pressure washing, bin cleaning, pool servicing, rubbish removal, mobile detailing (company ute, van or trailer rig); dog walking (on foot, or animals carried in a private car, which is its own insurance problem); night office cleaning (public transport has stopped, so "how do you get home at 1 am" matters more than car ownership, and cannot be asked as a personal question, only as "the shift ends at 1 am at this address").
Requiring a car or licence of a role that does not drive also risks an indirect discrimination complaint (unverified).
Fix (core + parameter): Gate 2 reads "meets the stated requirements for **this role**"; the module sets, per role: who drives, licence class, whose vehicle. Add a core **company vehicle row** to the risk register alongside the own-car row: licence class sighted and re-sighted, driving record check for anyone driving a business vehicle, commercial motor insurance and named or any-driver terms, pre-start check, load restraint, trailer competence, fines nominated to the driver but never deducted from wages, take-home vehicle rule, fuel card controls, telematics. The playbook's note that driving history checks take 19 business days and are unavailable in NSW stops being a footnote and becomes a scheduling constraint.

**D6. The paid trial as specified is unsafe, uninsured or impossible in most of these services.**
Where: "The trial is always paid"; Gate 10 ("3 hours, real job, real start time"); Gate 11.
Exposed by:
- Gutter cleaning: putting an unassessed stranger on a ladder or roof on a client's house is a breach of the business's safety duty. Trial must start on the ground (gutter vacuum pole) or at the owner's own property, with a competent supervisor.
- Removalists: jobs run four to ten hours and a third body cannot leave part-way; the award's casual minimum engagement may exceed three hours (unverified). Trial equals one whole job as a third hand, never driving.
- Mobile detailing: a trial on a client's $90,000 car sits squarely in the "property being worked on" hole the playbook itself identifies. First trial is on the business's own vehicle.
- Pressure washing: a wand in untrained hands etches concrete, strips paint and forces water behind cladding. Trial on a test surface first.
- Dog walking: a walk is 30 to 60 minutes; a stranger alone with a client's animal is the trial the client never agreed to. Trial is a run of walks beside a handler, with the candidate never holding the only lead.
- Night office cleaning: nobody steps on a client site before the client's induction, sign-in and (often) its own background requirements, so verification and site induction must precede the trial.
- Pool servicing: the result (water balance) is not visible at the end of the visit.
Fix (core): keep "always paid, real conditions, scored, automatic fails". Make these **module parameters**: trial length (one full job cycle, not three hours, and never below the award minimum); trial object (never the client's high-value or living thing on first exposure); trial stage 0 (off-site or ground-level competence check for any service with a serious-injury or high-damage mode); what the candidate may not do on trial (drive, climb, handle chemicals, hold the lead alone). Reword auto-fail "phone use in the home" to "personal phone use on the job".

**D7. Nobody in the business can assess the trial. The cold start is unaddressed.**
Where: "paid working interview ... beside an experienced cleaner"; Gate 9 ("a current employee vouches"); Gate 10 scoring "quality against the checklist"; floater inspections.
Exposed by: every service at launch, since the owner does not do the field work; fatal in pool servicing (chemistry), detailing (paint correction), removalists (driving and loading), gutter work (height safety), pressure washing (surface knowledge). In house cleaning an owner can judge a bathroom by looking. He cannot judge a pool, a clear coat or a load restraint.
Fix (core): add a **first-hire rule**. If the answer to "can the owner judge the result by looking?" is no, hire number one is a proven lead selected on external evidence (licence, ticket, verifiable trade history, a paid trade test set and marked by an outside expert), paid at the lead classification, and that person assesses later trials. "Experience is among the weakest predictors" stays true for attitude roles and is explicitly switched off for threshold skills and tickets.

**D8. "Never ask about ... health" is wrong for physically demanding and safety-critical roles.**
Where: Gate 5 fail column.
Exposed by: removalists (repeated heavy lifting is the job), gutter cleaning (work at height), anyone driving a heavy vehicle, pool servicing (chemical handling), dog walking (controlling strong animals).
The business has a safety duty and may lawfully ask every candidate whether they can perform the listed inherent requirements, and may use a post-offer functional assessment tied to those requirements (unverified as to exact wording; the principle is standard). A blanket "never ask" leaves the owner with no lawful route to the one question that prevents the most expensive claim.
Fix (core): replace with "never ask about a condition; ask every candidate the same question about each listed inherent requirement (lift X repeatedly, work on a ladder, drive at night), and use a post-offer functional assessment where the module's risk level is high". The module supplies the inherent requirements list.

**D9. The reliability design assumes recurring work on a fixed weekly run.**
Where: "Stable rosters beat bonuses"; daily operating rule "Fixed weekly run per worker" with trigger "any change not caused by the client"; "the client the same face"; retention above 70%.
Exposed by: removalists (one-off, end-of-month and weekend peaks), rubbish removal (on demand), pressure washing and gutter cleaning (one-off or annual, seasonal, rained off), pool servicing (summer peak). For these, a fixed weekly run does not exist, every schedule change is "caused by the client", and the trigger fires constantly or never.
The stable-schedule evidence still applies, but it has to be delivered a different way.
Fix (core + parameter): job pattern parameter with three values. **Fixed recurring**: fixed run, as written. **On demand**: fixed *shifts* (guaranteed days and start times, jobs slotted into them) so the worker's hours are stable even though the jobs are not; measure "shifts changed with under X days' notice". **Seasonal or weather-exposed**: a written weather rule in the core (who calls it, by when, what is paid, what replaces the work), a seasonal ramp plan, and bench size driven by demand swing as well as absence. The playbook's heat rule lives in the lawn module; any outdoor service needs it, so move it to the core switched on by "outdoor".

**D10. "Two-person teams" is treated as an optional reliability device; crew size is actually a hard parameter.**
Where: no-show section ("two-person teams so a no-show becomes a delay"); daily operating rules; theft row ("teams of two"); onboarding ("shadow shifts ... which a two-person team structure makes cheaper").
Exposed by:
- Removalists: two is the minimum to do the job at all. One absence cancels the job, it does not delay it. The playbook's logic inverts: crews make no-shows *worse*, so cover must be a third person on call.
- Gutter cleaning: the second person is a safety control (ladder, spotter), not a reliability control.
- Dog walking, pool servicing, bin cleaning, mobile detailing, small-site night cleaning: solo by economics. Every control that relied on a pair (theft deterrence, shadowing, delay not miss) has no substitute in the playbook.
Fix (parameter): **minimum crew by task and by safety**, and **which role must be present** (ticketed driver, lead). Core rules branch: solo services get proof-of-presence and lone-worker controls (D12) and paid shadow shifts budgeted at full cost; minimum-crew services get per-role cover.

**D11. "Hold no keys" and the home-entry framing fail in four services and are irrelevant in three.**
Where: risk register "Keys and codes"; "Insurance has two holes that matter in homes"; police-check rule "tied to unsupervised entry to homes and handling of keys".
Exposed by: night office cleaning (keys, swipe cards and alarm codes are issued by the client and held by the worker; there is no lockbox option); dog walking (client at work, worker alone in the home daily); mobile detailing (car keys, sometimes the car is moved); pool servicing (side gate, and the pool barrier must be left closed, which is a child-drowning exposure far larger than a lost key). Irrelevant to pressure washing, bin cleaning and gutter cleaning, where nobody enters.
Fix (parameter): **access mode** with values none / yard only / dwelling or premises entry / holds keys, cards or codes / takes custody of a vehicle or animal. Core supplies a procedure per value, including "leave-as-found" checks (gates, pool barrier, alarms, doors) signed off with a photo.

**D12. Proof of service and quality control assume a present, household client who can see the result and will come back.**
Where: "Quality control with the owner absent"; daily rules (rating after every job, "anything we missed?", random inspection by floater); complaint row ("Re-do first"); Housekeep 72-hour re-clean; retention above 70%.
Exposed by:
- Result invisible to the client: gutter cleaning (client cannot see the roof, so the temptation to claim skipped work is at its highest), pool servicing (failure shows days later), bin cleaning and dog walking (client absent).
- No second visit: removalists and rubbish removal cannot be inspected afterwards and cannot be re-done; a missed dog walk cannot be re-done; the remedy is money.
- Business client: for night office cleaning the rater is a facility manager, ratings "after every job" means nightly, and quality is set by the contract's audit and KPI schedule.
Fix (core + parameters): core rule becomes "every job leaves evidence the owner can check without being there". Parameters: **proof type** (before and after photos, instrument readings logged, GPS track, client sign-off at completion, contract audit); **remedy type** (re-do, or compensate when not redoable); **quality metric** (repeat rate for recurring, damage and complaint claims per hundred jobs and review rate for one-off, audit score for contract work). "Retention above 70%" moves to the recurring-household module.

**D13. The price-and-payment rule cannot be followed by services priced or varied on site.**
Where: risk register "Cash" ("workers never take payment, quote or agree extras on site; card on file").
Exposed by: rubbish removal (priced by volume at the kerb, by the crew); removalists (hourly, final price known only at the end, extras such as stairs or a piano arise on the day); pressure washing (scope grows on site); all one-off first-time customers (no card on file).
Also missing: things of value that pass through the worker's hands. Rubbish removal is the worst case: salvage resold privately, tip receipts padded, loads dumped illegally to pocket the fee (the business wears the environmental offence), plus cash side jobs with the company truck. Fuel cards in every vehicle service.
Fix (core + parameter): core rule becomes "workers never handle cash and never set a price; on-site changes follow a published rate card and are accepted by the client in writing before work continues; payment is by link or terminal to the business". Parameter: **who fixes the price and when**, and **what of value the worker controls** (disposal fees, salvage, fuel, stock). Each "yes" switches on a reconciliation control (tip docket per job matched to job number; vehicle track matched to job list).

**D14. No business-level regulatory or environmental row exists at all.**
Where: absent from the core; the only operating-licence content is cleaning labour hire and portable long service leave.
Exposed by:
- Pressure washing, mobile detailing, bin cleaning: letting wash water reach the stormwater system is an offence. Checked: Queensland Environmental Protection Act s 440ZG, council factsheets naming mobile car washing and high-pressure cleaning ([Noosa](https://noosa.qld.gov.au/downloads/file/4212/eh-fs15-water-pollution-mobile-cleaning-and-trade-industry); [Toowoomba](https://www.trc.qld.gov.au/our-environment/environmental-health/water-pressure-cleaning/)); Victoria's EPA fined a business nearly $4,000 over pressure-cleaning runoff ([EPA Victoria](https://www.epa.vic.gov.au/ask-developers-fined-contaminated-wash-water-runoff)). Water capture changes the equipment, the job time and the trial.
- Dog walking: checked, NSW councils state a maximum of four dogs under one person's control ([Inner West](https://www.innerwest.nsw.gov.au/dogs/dog-ownership-laws-and-fines)); Victorian councils run commercial dog walker permits with their own caps ([Port Phillip](https://www.portphillip.vic.gov.au/council-services/pets-and-animals/dog-walkers/)). The cap sets revenue per worker hour, so it is a staffing input, not a footnote.
- Pool servicing: checked, Queensland has a licence class for swimming pool construction, installation and maintenance ([QBCC](https://www.qbcc.qld.gov.au/licences/apply-licence/available-licences/other-trade/swimming-pool-construction-installation)); what routine chemical servicing triggers, and the other states, are unverified.
- Rubbish removal: waste transport and disposal rules, asbestos, and liability for illegal dumping (all unverified in this pass; the search returned nothing usable).
- Pressure washing: high-pressure water on asbestos cement roofs is prohibited under the model safety regulations (unverified; general knowledge). A worker who cannot recognise fibro is a business-ending hire.
- Removalists: heavy vehicle rules, loading zones and parking permits (unverified).
- Any powered equipment in residential streets: noise time limits (unverified).
Fix (core): this is the same licence-to-operate gate as D1, with a second column for **what the worker must know or hold as a result** (permit carried, water capture method, asbestos recognition, dog cap). Those feed Gate 2 (hard filter), the induction and the trial auto-fails.

**D15. Insurance guidance names the wrong two holes for most services.**
Where: "Insurance has two holes that matter in homes (the item being worked on, and client keys)"; the three broker questions; premium figures for three trades.
Exposed by: removalists (goods carried are the main loss and public liability does not cover them; transit or carrier cover is the question, unverified); mobile detailing (customer vehicle in custody and being driven); dog walking (injury, loss or death of the animal, bites to third parties, dog fights); pool servicing (chemical damage to surfaces and plant, advice liability, barrier left open); pressure washing (water ingress, surface damage); gutter cleaning (height limits, which the playbook mentions only for windows; roof and solar panel damage); rubbish removal and bin cleaning (pollution exclusions); night office cleaning (clients commonly demand $10 million to $20 million and a workers compensation certificate, unverified). None covers the business's own plant: a stolen trailer rig or a truck off the road cancels jobs exactly as a no-show does.
Fix (core): replace the three cleaning questions with a fixed broker questionnaire generated from the intake: thing being worked on; things in custody (keys, goods, vehicles, animals); things carried; pollution and discharge; height or depth limits; who drives what; contract-required limits; own plant and vehicle, including hire-in cover while it is down. Add an **equipment bench** rule next to the worker bench (spare unit or a hire account opened in advance).

**D16. The risk register has no row for the biggest physical risks in these trades.**
Where: "Worker injury" row ("ground-level window work; heat rule").
Exposed by: all nine. Missing: road crashes (probably the leading fatal risk in any mobile service, unverified); falls (gutter); manual handling as the core task (removalists, rubbish); chemicals (pool, detailing, bin cleaning); sharps, asbestos and unknown waste (rubbish removal); high-pressure injection and electricity near water (pressure washing); animal bites, including the client's dog at any at-home job (dog walking, but also pool, bin, gutter); lone work at night, violence and fatigue (office cleaning); injury to the public and to the client's animal.
The assumed 3% to 5% workers compensation rate is a cleaning guess and will be materially higher for removals and height work (unverified), which changes the employ-or-contract arithmetic in D4.
Fix (parameter): **top three ways someone gets hurt**, each mapped to a control by design (eliminate first, as the playbook already does for windows: gutter vacuum from the ground, tail-lift and trolleys, pre-dosed chemicals), an induction item, an inherent requirement (D8) and a trial auto-fail. Workers compensation class rate is an input fetched per service and state, not an assumption.

### Weakens

**D17. A blanket police check is not justified where nobody enters and nothing is held.**
Where: Gate 8; "pass/fail rule ... tied to unsupervised entry to homes and handling of keys".
Exposed by: pressure washing, gutter cleaning, bin cleaning, removalist offsider working beside a lead. The playbook's own AHRC source says to ask only where a conviction is relevant to the inherent requirements. For a no-entry role the relevant history is different (driving offences for a driver; dishonesty where tip fees or fuel cards are handled; animal cruelty for dog walking), and for some roles a check is hard to defend at all. Tasmania and the Northern Territory make irrelevant-record discrimination unlawful (unverified).
Conversely the verification list is too short elsewhere: licence class and driving record; tickets (elevated work platform, asbestos awareness, construction induction card if any work is on building sites, all unverified as to scope); Working with Children Check where the site is a school or childcare centre (night cleaning) and NDIS screening for participant clients; client-imposed clearances.
Fix (core): Gate 8 becomes "the checks the intake generated, each with its written relevance reason", not a fixed list.

**D18. The bench formula assumes interchangeable workers.**
Where: "team size times the daily absence probability"; floater who "inspects on full-attendance days".
Exposed by: removalists (one ticketed driver absent grounds a crew; with two people per crew at 5% absence, about 10% of crew-days are short); any service with a ticketed role. A floater who cannot drive the truck or hold the ticket covers nothing.
Fix (core): compute slack **per role**, and state that the floater must hold the scarcest ticket. For minimum-crew services use the crew-level probability.

**D19. Interview "at the real shift time in the real service suburb" needs a muster point.**
Where: Gate 6; availability paragraph.
Exposed by: removalists and rubbish removal (start at a depot at 6 am, jobs anywhere); night office cleaning (a 9 pm interview in a locked CBD building); dog walking (midday window).
Fix (wording + parameter): "at the real start time at the real start location (depot, first-job zone or client site)". Parameter: where the day starts.

**D20. Gate 11's "any miss; no further shifts offered" collides with the playbook's own general-protections warning.**
Where: Gate 11 fail column versus the last paragraph of "Obligations that apply whichever model is chosen".
Exposed by: every service; sharper outdoors, where a "miss" may be a refusal to work in heat, on a wet roof or with an aggressive dog, which is a protected safety right.
Fix (core): "any miss without notice under the call-out policy"; a safety stop is never a miss and is logged as a site hazard.

**D21. Poaching controls and the sole-served revenue metric only describe recurring household work.**
Where: "Poaching and the worker who holds too many clients".
Exposed by: one-off services, where the leak is cash side jobs with the business's vehicle and leads (removalists, rubbish, pressure washing); dog walking, where the bond is strongest and the capital needed to leave is nil, so the risk is the highest of any service and "introduce a second worker" also means a second stranger with the dog and the key; night office cleaning, where the client is a business (the draft ban on business-to-business no-poach terms that the playbook cites bites directly) and where contract change works in reverse: when a contract is lost or won, the workers commonly move with the site, which brings transfer-of-business consequences the funnel never contemplates (unverified).
General pattern worth stating in the core: poaching risk falls as the business-supplied equipment gets more expensive and rises with one-to-one recurring contact.
Fix (parameter): poaching mode = client walks with worker / side jobs on business equipment / staff move with the contract; one control set each.

**D22. The funnel headline is a cleaning number presented as a core planning figure.**
Where: section title "One lasting hire takes about seventy applicants"; planning funnel.
Exposed by: removalists and any licensed-driver role (small pool; the constraint is finding any qualified applicant); dog walking (very large pool, so the filters must cut harder and earlier); night cleaning (student visa holders against the 48-hour fortnight cap the playbook cites, so hours per person are capped and headcount per contract rises). The fail criterion "unexplained run of jobs under three months" misfires in seasonal and casual labour markets where short stints are normal.
Fix: retitle as a placeholder ratio; module carries "applicant pool size" (scarce ticket / ordinary / abundant) which sets ad spend, channel and how hard Gates 2 to 4 cut. Change the short-tenure fail to "ask the scored question about each short job; score the answer".

**D23. Business clients change the money, and the playbook has no row for it.**
Where: Cash, Chargeback and Bad review rows; Payday Super paragraph.
Exposed by: night office cleaning and any strata or commercial client. Invoices on 30-day or longer terms against wages weekly and super within seven business days is a working-capital gap that grows with every hire. Chargebacks and public reviews are irrelevant; the equivalents are disputed invoices, contract KPIs, termination-for-convenience clauses and client right to have a worker removed from site.
Fix (parameter): client type sets payment mode, and "weeks of payroll funded before first receipt" becomes a pre-hiring check.

**D24. Onboarding length is assumed short.**
Where: "Onboarding, the bench and the first manager"; Gate 11 "one area solo by shift 3".
Exposed by: pool servicing, detailing and pressure washing (weeks to competence, wrong-surface or wrong-dose errors are expensive); crew services where nobody is ever solo; dog walking where solo is day one or never.
Fix (parameter): time to competence and the "sign-off to work alone" criteria per equipment item and task. Gate 11's solo milestone is generated from it.

**D25. Equipment and vehicle damage by workers is not covered.**
Where: Damage row covers client property only.
Exposed by: all equipment services. The no-deduction rule the playbook cites for breakage applies equally to a wrecked pressure washer, a scraped truck or a traffic fine (extension unverified but follows the same principle).
Fix (core): extend the damage row to business property; controls are competence sign-off before use, pre-start checks, insurance excess budgeted, performance management, never wages.

### Cosmetic

**D26.** Cleaning words in core text: "re-clean" (use "rework" or "call-back"), "bathroom / edge this lawn" in Gate 7 (parameter: one job-knowledge question plus one safety-judgement question from the module), "phone use in the home", "school hours, no weekends" (weekends are the removalist peak, nights are the office cleaning norm), "cleaner or mower" in the high-income threshold sentence, "which matter in homes", title and first sentence ("cleaning, lawn or window rounds").

**D27.** Portable long service leave sits in the core but applies to contract cleaning only among these services (unverified whether construction-industry schemes catch pressure washing or gutter work on building sites). Move to the licence-to-operate gate as a generated item; remove the levy from the generic cost formula.

**D28.** Products section names cleaning coaching and maid-service software; out of this seat's scope but should be labelled as the cleaning module's market scan.

### What actually changes between services (the playbook says three things; it is at least sixteen)

Award and classification; casual or part-time; contractor lane viability; licences and permits for the business; tickets and checks for the worker; hard-filter contents; inherent physical requirements; crew size and role mix; trial design and who assesses it; roster design; proof-of-service and quality metric; remedy when it goes wrong; access and custody procedure; price and payment rule; insurance questions; vehicle and equipment regime; poaching mode; bench formula; funnel scale.

---

## 2. Proposed intake questions

Twelve questions, asked once per service per state. Each answer is a short fixed-choice value so a module can be generated mechanically. Underlying variables are in bold.

| # | Question | Underlying variable | What the answer configures |
|---|---|---|---|
| 1 | In which states and council areas will it operate, and what exactly does the worker do, in one sentence? | **Jurisdiction and regulated activity** | Licence-to-operate gate (D1, D14): labour hire, trade licence, council permit, environmental discharge and waste rules, portable leave, workers compensation class and rate. Generates worker tickets and knowledge items for Gate 2, induction and trial auto-fails. |
| 2 | What does the award finder return for that sentence? (award, classification, casual minimum engagement, piece rates allowed or not, when paid time starts, penalties, allowances) | **Award** | Cost formula, Gate 1 pay line, trial length floor, run-chaining rule, lead-hand step, whether per-job top-ups are lawful (D2). |
| 3 | Who is the client: household, business, or both? | **Client type** | Consumer law remedies versus contract terms; payment mode (card on file, pay at completion, invoice on terms) and working-capital check (D23); reviews versus audits; labour hire exposure for cleaning; insurance limit demanded; non-solicitation position. |
| 4 | Is the work fixed recurring, on demand, or seasonal; and is it stopped by weather? | **Job pattern** | Part-time or casual (D3); fixed run versus fixed shift (D9); weather and heat rule; bench sized for demand swing; quality metric (retention versus claims rate); poaching mode (D21). |
| 5 | How long is one job, how many in a day, and where does the day start (home, depot, first job, client site)? | **Job shape** | Trial length equals one job cycle; minimum engagement chaining; paid travel; interview and trial location (D19); fatigue and overtime exposure. |
| 6 | What is the smallest crew that can do one job safely, and which role must be present? | **Crew and role mix** | Solo controls or pairing; whether a no-show delays or cancels (D10); bench per role (D18); who is filtered for a licence (D5); shadow-shift cost. |
| 7 | Does the worker enter a dwelling or premises; is the client present; does the worker hold keys, cards, codes or gate access? | **Access and presence** | Whether and why a police check is relevant (D17); keys and codes procedure and leave-as-found checks (D11); theft-accusation controls; proof-of-service type (D12). |
| 8 | Is anyone or anything vulnerable on site or in the worker's care (children, aged or disability clients, animals, a pool barrier)? | **Vulnerability** | Working with Children and NDIS screening; animal welfare rules and permit caps; highest-severity incident row; trial restrictions (never alone with the animal). |
| 9 | What belonging to the client is worked on, carried or held, what is its top value, and can a failed job be done again? | **Custody and redoability** | Broker questionnaire (D15); trial object rule (D6); remedy ladder, re-do or compensate (D12); pre-job condition record; damage float. |
| 10 | What vehicle and equipment does the job need, what does it cost, who supplies it, who drives, and what licence class? What share of the job price is labour? | **Capital and who owns it** | Contractor lane open or shut and whether super follows (D4); hard filter per role (D5); company-vehicle regime; equipment sign-off, equipment bench and plant insurance (D15, D25); poaching barrier. |
| 11 | What are the three most likely ways a worker, a bystander or the environment gets hurt? | **Risk profile** | Controls by design; inherent requirements list and functional assessment (D8); trial stage 0 and auto-fails (D6); workers compensation rate; lone-worker rule; safety-stop rule (D20). |
| 12 | Is the price fixed before arrival or set or changed on site; does the worker take payment; does the worker control anything of value (disposal fees, salvage, fuel, stock)? | **Money on site** | Rate-card variation rule; payment method; reconciliation controls and side-job controls (D13). |
| 13 | How long until a novice is competent, and can the owner judge the result by looking? | **Skill and observability** | First-hire rule and who assesses trials (D7); whether experience and tickets are threshold requirements; onboarding length and solo sign-off (D24); quality method (inspection, instrument log or outside audit). |

Question 13 can be folded into 11 if twelve is a hard limit, but it drives the cold-start rule, which is the defect most likely to sink a real launch, so it earns its own line.

How the nine services answer (unverified judgement, for testing the generator):

| Service | Client | Pattern | Crew | Access | Custody / redo | Capital | Top risks | Price on site | Owner can judge |
|---|---|---|---|---|---|---|---|---|---|
| Pressure washing | Both | One-off, weather | 1 | Yard | Surface / yes | Medium, business | Discharge, surface damage, asbestos | Often varied | Partly |
| Gutter cleaning | Household, strata | Seasonal, weather | 2 for safety | Yard, roof | Roof / yes | Low to medium | Falls | Fixed | No (roof unseen) |
| Rubbish removal | Both | On demand | 2 | Entry, client present | Goods to dispose / no | High, truck | Lifting, sharps, asbestos, dumping | Set on site | Yes |
| Removalists | Both | On demand, peaks | 2 minimum, ticketed driver | Entry, client present | Goods in transit / no | High, truck | Lifting, road, goods damage | Hourly, extras | Partly |
| Mobile detailing | Both | Mixed | 1 | Vehicle keys | Vehicle / mostly | Medium, van | Discharge, paint damage, chemicals | Sometimes varied | Partly |
| Pool servicing | Household, strata | Fixed recurring, summer peak | 1 | Yard, gate, client absent | Water and plant / partly | Medium, van and stock | Chemicals, barrier left open, dogs | Fixed plus stock | No |
| Bin cleaning | Both | Fixed recurring | 1 | Kerb | None / yes | High, rig | Discharge, traffic | Fixed | Yes |
| Dog walking | Household | Fixed recurring | 1 | Entry, keys, client absent | Animal / no | Nil | Bites, lost or injured dog, traffic, heat | Fixed | No (unseen) |
| Night office cleaning | Business | Fixed recurring | 1 or more | Entry, keys and alarm, client absent | Premises / yes | Low | Lone night work, fatigue | Contract | Yes, by audit |

Reading down the columns gives the real axes: who the client is, whether the work repeats, how many people a job needs, what the worker is trusted with, what the kit costs and whose it is, how someone gets hurt, who sets the price, and whether the owner can see the result. Trade names add nothing once these are answered.

---

## 3. What I tried to break and could not

- **Gates 3 and 4 (instruction hurdle, reply window).** Service-independent. They test the behaviour itself and cost nothing. Held for all nine.
- **Structured, scored interview with fixed questions.** Holds everywhere once the two trade questions are parameters. The evidence base is all-occupation.
- **"The trial is always paid" and the unpaid-trial rule.** The legal rule is general. Only the trial's design is trade-specific (D6).
- **No fines, no wage deductions, no attendance bonus; warnings and roster priority instead.** General employment law and general evidence. Holds, and extends cleanly to equipment and vehicle damage.
- **The dead middle lane** (hourly individual on an ABN using the owner's gear and roster). Dead in every service, including the equipment-heavy ones. The contractor gate table itself also survives untouched; it is the conclusion drawn from it that is cleaning-specific (D4), and the table handles owner-drivers and rig-owning operators correctly as written.
- **Written call-out policy with notice tiers.** Holds everywhere; matters most for minimum-crew services.
- **Pre-work photos and a pre-existing damage note; the per-job evidence pack.** Generalises better than anything else in the document: it is the removalist's condition report, the detailer's walk-around, the gutter cleaner's before and after, the dog walker's GPS track. It should be promoted from two rows of the risk register to a core rule (see D12).
- **Work-rights checks, safety duties owed to contractors, small-business dismissal protections.** General law; no service changes them.
- **Never suppress reviews; never say "no refunds".** Holds for every household-facing service. Irrelevant, not wrong, for business clients.
- **A standing bench and "always carry one more finalist".** The principle holds everywhere. Only the arithmetic changes (D18).
- **Check-ins at day 1, week 1, week 4, day 90, and recording exit reasons.** No service breaks it.
- **"Replace the borrowed funnel with your own numbers after five hires."** Correct, and it is the reason D22 is only a weakening.
- **Uninsured subcontractor row (certificate of currency before first job, diarised).** Holds, and matters more in truck and rig services where subcontracting is the norm.

## Limits of this review

Eight web searches. Not checked: award coverage for pressure washing, gutter cleaning, bin cleaning and pool servicing; the Road Transport Award's casual minimum engagement; licence-class weight thresholds; owner-driver and road transport contractor laws; waste transport and asbestos rules; the asbestos high-pressure-water prohibition; pool licensing outside Queensland and the Queensland trigger for routine servicing; workers compensation class rates; transfer-of-business rules on contract change; irrelevant-criminal-record law by state. Each is flagged unverified above. Sources opened were search summaries, not the primary pages.
