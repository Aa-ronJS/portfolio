# Service-agnostic staffing playbook: 02 Forms and scripts

This file is general information only: read the Notice at the top of 01 Core playbook first, and take each point it lists to a qualified person before first use.

## How to read this file

- Every item here is named in 01 Core playbook. The IDs match. If this file and the core ever disagree, the core wins. The cases found while writing this file are listed at the end under "Questions back to the core".
- `[PS-xx: ____]` means: write in the current value from the Playbook settings table in the core (the tuned value if you have one). Do it once, when you set up the pack.
- `[DV-xx: ____]` and `[J-xx: ____]` mean: write in the value or rule you looked up in 03 Reference tables, for the places in S-02.
- `[S-xx]` and `[F-05 part n]` mean: copy the answer from the service sheet or the role card.
- `[ ]` is a tick box. `____` is a blank to write in.
- Forms are filled once per field role unless the header says otherwise.
- Say this to every candidate, at every step: "Tell us if you need a different way to do this." (H-00.5)

## Contents

Forms: F-01 Service sheet, F-02 Price test calculator, F-03 Permission-to-trade record, F-04 Insurance questions and answers, F-05 Role card, F-06 Engagement decision record, F-07 Log workbook, F-08 Interview score sheet, F-09 Check consents and verification record, F-10 Start pack checklist, F-11 Trial scorecard, F-12 Written offer with the worker deal, F-13 Standard-setting brief.

Scripts: SC-01 Job ad, SC-02 First call script, SC-03 Outcome messages, SC-04 Adviser questions.

Policies: P-01 Attendance and call-out policy, P-02 Client terms and client promise, P-03 Safety rules and right to stop, P-04 Criminal record relevance rule.

Then: Backlog. Questions back to the core.

---

## F-01 Service sheet

| | |
|---|---|
| **ID and name** | F-01 Service sheet |
| **Who fills it in** | The owner |
| **When** | Lines S-01 and S-02 before Stage A. The rest at Stage B. Again whenever the service, the place or the client type changes (S-R6). |
| **What it feeds** | F-02, F-03, F-04, F-05, F-06, SC-01, SC-02, SC-04, and every rule in the core that starts "When S-xx is" |

**Before you start.** One sheet for each field role. Start from this blank every time. Do not copy another role's sheet. Each answer is one of the allowed values. "Multi" means tick every value that applies. If you do not know, write UNKNOWN: that is a proper answer, and the last column shows what it blocks until you find out (SC-04 gives the question to ask). If nothing fits, tick the value marked ▲, carry on, and write a note in the box at the end.

Role sheet number: ____ Date filled: ____ Filled by: ____

### Part 1. The role and the place

| ID | Question | Allowed values | Your answer | UNKNOWN blocks |
|---|---|---|---|---|
| S-01 Role and task | In one sentence: what does this worker do, and for whom? | Free text, one sentence. Name the task and the kind of client. | ____ | Cannot be unknown |
| S-02 Places | Which places will this role work in? | The name of each jurisdiction sheet in 03 Reference tables that covers a place you will work. | ____ | Cannot be unknown |

### Part 2. The client and the work

| ID | Question | Allowed values | Your answer | UNKNOWN blocks |
|---|---|---|---|---|
| S-03 Client and who sets the rules (multi) | Who pays for the work, and who tells the worker what to do on site? | `[ ]` HOUSEHOLD: a private person at their home. `[ ]` BUSINESS: a business or organisation. `[ ]` FUNDED: a funder, insurer or head contractor sets the price or the rules. `[ ]` DIRECTED_BY_CLIENT ▲: on site, the client directs the worker and you do not. `[ ]` UNKNOWN | | A-02 |
| S-04 Work pattern (multi) | How does the work arrive? | `[ ]` FIXED_RECURRING: the same jobs at the same times each week or fortnight. `[ ]` BOOKED: appointments, repeat or one-off. `[ ]` CALL_OUT ▲: urgent jobs, including after hours. Add if true: `[ ]` SEASONAL: the work drops for part of the year. `[ ]` WEATHER_STOPPED: weather can stop a day's work. `[ ]` UNKNOWN | | Stage C |
| S-05 Job shape | How long is a job, how many fit in a day, and where does the day start? | Paid hours per job: ____ Jobs per worker per day: ____ The day starts at (tick one): `[ ]` HOME `[ ]` DEPOT `[ ]` FIRST_JOB `[ ]` CLIENT_SITE (one site all day). `[ ]` UNKNOWN | | A-01 |
| S-06 Smallest safe crew | What is the fewest people who can do one job safely and lawfully? | `[ ]` SOLO: one person. `[ ]` CREW ▲ of ____ people. Role that must be present, if any: ____ `[ ]` UNKNOWN | | H-06 |
| S-19 What the client buys | Would the client mind if a different worker turned up? | `[ ]` THE_BUSINESS: no, as long as the job is done right. `[ ]` THE_PERSON ▲: yes, the relationship with this worker is the service. `[ ]` ONE_OFF: there is no ongoing relationship. `[ ]` UNKNOWN | | Stage F |

### Part 3. Permission, skill and people

| ID | Question | Allowed values | Your answer | UNKNOWN blocks |
|---|---|---|---|---|
| S-07 Business authority | Does the business need permission from a regulator to sell this work? Look up J-03 and J-21. | `[ ]` NONE: no permission needed. `[ ]` THRESHOLD: allowed without a licence up to a scope or job value. `[ ]` LICENCE: the business must hold one. `[ ]` LICENCE_WITH_NOMINEE ▲: a licence that relies on a named qualified person. `[ ]` REGISTRATION: registration with a funded scheme. `[ ]` UNKNOWN | | A-02 |
| S-08 Worker credential and skill | What must a new person already have, and how long until they can do a full job alone? | `[ ]` TRAIN_SHORT: does a full job alone to the standard inside `[PS-04: ____]`. `[ ]` TRAIN_LONG: takes longer than that. `[ ]` EXPERIENCE_REQUIRED: must arrive already knowing the craft or subject. `[ ]` CREDENTIAL: the law requires a licence, ticket or qualification. `[ ]` CREDENTIAL_GRADED ▲: grades exist and lower grades must be supervised. `[ ]` UNKNOWN | | H-01 |
| S-09 Contact with vulnerable people | Will the worker be around children, aged people, people with disability or other vulnerable people? Tick one level. If the levels differ between groups, tick the highest. | `[ ]` NONE. `[ ]` INCIDENTAL: they may be at the site. Treat as CORE_OBSERVED until J-05 is read. `[ ]` CORE_OBSERVED: they receive the service, with another adult in sight or hearing. `[ ]` CORE_ALONE ▲: they receive the service with no other adult near. Groups (tick each): `[ ]` CHILD `[ ]` AGED `[ ]` DISABILITY `[ ]` OTHER: ____ `[ ]` UNKNOWN | | A-02 and H-01 |
| S-16 Labour supply | Are people who can do this role easy or hard to find here? Fill from facts. Competing job ads for this role in your area this week: ____ How long two practitioners say their last job search took: ____ and ____ | `[ ]` PLENTIFUL: qualified people queue for jobs. `[ ]` SCARCE ▲: they choose between employers. If you still cannot tell, tick SCARCE. `[ ]` UNKNOWN | | H-01 |
| S-17 How good people in this role normally work | How do the good people in this role usually earn their living? | `[ ]` AS_EMPLOYEES: on someone's payroll. `[ ]` OWN_BUSINESS: their own insured business, own tools, several clients. `[ ]` MIXED: both are common. `[ ]` UNKNOWN | | Stage C |
| S-20 Instrument | Which award or agreement sets minimum pay for this role? Look up J-02. | `[ ]` FOUND. Code: ____ Classification: ____ `[ ]` NONE_APPLIES, confirmed in writing by: ____ on: ____ `[ ]` TWO_PLAUSIBLE ▲: two look possible. Never choose the cheaper one. Get a written answer. `[ ]` UNKNOWN | | A-01 second run, H-01 |
| S-21 Who on your side can judge the work | Today, who in the business can look at a finished job and say whether it is right? | `[ ]` OWNER: you can judge the result by looking. `[ ]` LEAD: a competent person is on the team today. `[ ]` BOUGHT_IN: an outside practitioner is engaged (F-13). `[ ]` NOBODY ▲. `[ ]` UNKNOWN | | H-01 |

### Part 4. Access, money and what can go wrong

| ID | Question | Allowed values | Your answer | UNKNOWN blocks |
|---|---|---|---|---|
| S-10 Access and custody (multi) | How far into the client's property does the worker go, and what do they hold? | `[ ]` NO_ENTRY: never on the property. `[ ]` GROUNDS: outside areas only. `[ ]` ENTRY_OBSERVED: inside, with the client present. `[ ]` ENTRY_UNOBSERVED: inside, with nobody there. `[ ]` HOLDS_ACCESS: holds keys, cards or codes. `[ ]` CUSTODY ▲: takes charge of a client's vehicle, goods or animal. `[ ]` UNKNOWN | | H-01 |
| S-11 Insured exposure | Is the thing the worker works on, holds or carries covered by your insurance? Fill from the broker's written answer on F-04. | `[ ]` NONE: nothing of the client's is worked on, held or carried. `[ ]` WITHIN_COVER: the broker confirms it is covered. `[ ]` ABOVE_COVER ▲: worth more than the cover, or excluded. `[ ]` UNKNOWN (write this until the broker has answered) | | A-02 |
| S-12 Worst credible outcome (multi) | If the job goes badly wrong, what is the worst thing that could realistically happen? | `[ ]` FIXABLE: it can be re-done or paid for. `[ ]` NOT_REDOABLE: it cannot be re-done, so the remedy is money. `[ ]` SERIOUS_PROPERTY_OR_ENVIRONMENT: major damage to property or the environment. `[ ]` HARM_TO_PERSON ▲: someone could be hurt. `[ ]` UNKNOWN | | A-02 |
| S-13 Who can judge the result, and when (multi) | Who can tell whether the job was done right, and how soon? | `[ ]` CLIENT_AT_ONCE: the client can see it straight away. `[ ]` CLIENT_LATER: the client finds out later. `[ ]` QUALIFIED_ONLY ▲: a fault would be hidden or safety-critical, so only a qualified person can tell. `[ ]` THIRD_PARTY: an auditor, funder or regulator judges it. `[ ]` UNKNOWN | | H-06 |
| S-14 Hazards | What are the three most likely ways a worker, a bystander or the environment gets hurt? Use codes from the HC list in 03 Reference tables. | HC code 1: ____ HC code 2: ____ HC code 3: ____ `[ ]` OTHER ▲: not on the HC list. Describe: ____ (needs a written assessment on P-03). `[ ]` UNKNOWN | | H-01 |
| S-15 Money on site (multi) | Does the worker set a price, take money, or control anything of value? | `[ ]` PRICE_FIXED_BEFORE: the price is set before the worker arrives. `[ ]` PRICED_ON_SITE: the worker scopes or changes the price. `[ ]` TAKES_PAYMENT: the worker collects payment. `[ ]` CONTROLS_VALUE ▲: the worker controls parts, stock, fuel, disposal fees or salvage. `[ ]` UNKNOWN | | H-01 |
| S-18 Vehicle and plant (multi) | What does the worker drive or operate for the job? | `[ ]` NONE. `[ ]` WORKER_VEHICLE: their own vehicle. `[ ]` BUSINESS_VEHICLE_OR_PLANT: a vehicle or machine you supply. `[ ]` HIGHER_LICENCE_CLASS ▲: needs more than an ordinary licence. `[ ]` REGULATED_LOAD ▲: carries a load the law regulates. `[ ]` UNKNOWN | | H-01 |

Notes (any field where nothing fitted and you ticked ▲, and why): ____

### Part 5. What the sheet produces

Fill this only when no field above says UNKNOWN. Read each rule in the core and write the result. Two people filling this from the same Parts 1 to 4 must get the same eight answers.

| Output | Read these answers | How to work it out | Result |
|---|---|---|---|
| Engagement lane | S-03, S-04, S-08, S-17 | Read the E-02 table from the top. Write the ID of the first row that matches. Record the reasons on F-06. | E-02.__ Engage as: ____ |
| Hiring path | S-16 | Copy S-16. | `[ ]` PLENTIFUL `[ ]` SCARCE |
| Check set | S-08, S-09, S-10, S-15, S-18, S-03 | Tick each check whose condition is true. Always: `[x]` right to work (J-17), `[x]` history confirmation. `[ ]` Credential on the public register: S-08 is CREDENTIAL or CREDENTIAL_GRADED. `[ ]` Clearance per group: S-09 is not NONE. `[ ]` Criminal history check: S-10 includes ENTRY_UNOBSERVED, HOLDS_ACCESS or CUSTODY; or S-15 includes TAKES_PAYMENT or CONTROLS_VALUE; or S-09 is INCIDENTAL and no clearance covers it. Not ticked if a clearance already includes it. `[ ]` Driving licence sighted, and driving record where J-22 allows: the role drives a business vehicle. `[ ]` Higher licence or load ticket on the register: S-18 includes HIGHER_LICENCE_CLASS or REGULATED_LOAD. `[ ]` Client's own screening: S-03 includes BUSINESS or FUNDED and the client requires it. | Checks ticked: ____ |
| Trial type and who scores it | S-06, S-08, S-09, S-11, S-12, S-13, S-21 | Read H-06.1 to H-06.5 from the top. Write the ID of the first row that matches. | H-06.__ Type: ____ Scored by: ____ |
| Crew rule | S-06, S-08, S-14, S-10 | Read O-08.1 to O-08.8. Write every ID that applies. | O-08.__ Rostered as: ____ |
| Quality stack | S-13, S-12, S-09 | Read O-09.1 to O-09.7. Write every ID that applies. | O-09.__ |
| Cover plan | S-06, S-08, S-04 | Write the O-06 row for your rung on the size ladder. If S-06 is CREW, add "spare person for: [role that must be present]". If S-08 is CREDENTIAL_GRADED, add "lower grades count as zero". If S-04 includes CALL_OUT, add "measure is response time". | O-06.__ Notes: ____ |
| Consistency rule | S-19 | THE_BUSINESS is O-11.1. THE_PERSON is O-11.2. ONE_OFF is O-11.3. | O-11.__ |

---

## F-02 Price test calculator

| | |
|---|---|
| **ID and name** | F-02 Price test calculator |
| **Who fills it in** | The owner |
| **When** | A-01. A rough pass before S-20 is filled. The pass that counts after S-20 is filled. Again before each move up the size ladder (A-01.2). |
| **What it feeds** | The decision to proceed to A-02. The printed price (A-01.4). F-12 pay line. M-08. |

Role (S-01): ____ Date: ____ This run is: `[ ]` rough (S-20 not yet filled) `[ ]` the run that counts

### Step 1. Revenue per paid field hour (R)

| Line | Item | Where it comes from | Value |
|---|---|---|---|
| 1 | Price per job before GST. Treat the business as registered for GST from day one. | Your price, less GST at `[DV-07: ____]` | ____ |
| 2 | Jobs one worker finishes in a day | S-05 | ____ |
| 3 | Hours you pay that worker that day. Count travel between jobs, set-up, loading, waiting, and any top-up to the minimum engagement `[DV-05: ____]`. | S-05 and DV-05 | ____ |
| 4 | Overhead wages for your rung, per paid field hour. Leave blank at L-0 and L-1. | L table and A-01.2 | ____ |
| **R** | (Line 1 × line 2 ÷ line 3) minus line 4 | | ____ |

For a crew: line 1 × line 2 is the price of the crew's jobs for the day, and line 3 is the total paid hours across the whole crew.

### Step 2. Loaded hourly cost (C)

| Line | Item | Where it comes from | Value |
|---|---|---|---|
| 5 | Minimum hourly rate for the instrument, classification and engagement type | `[DV-01: ____]` | ____ |
| 6 | The rate you will actually pay | `[PS-17: ____]` applied to the going local rate | ____ |
| 7 | Hourly pay rate: the higher of line 5 and line 6 | | ____ |
| 8 | Superannuation rate | `[DV-02: ____]` | ____ |
| 9 | Workers compensation premium rate for your class and place | `[DV-03: ____]` | ____ |
| 10 | Levies and leave accruals that apply to the role | `[DV-04: ____]`, J-08, J-09 | ____ |
| 11 | Paid leave and public holiday factor. Permanent staff only. | `[DV-04: ____]` | ____ |
| 12 | Total on-cost rate: lines 8 + 9 + 10 + 11 | | ____ |
| 13 | Business vehicle and equipment per paid hour: yearly running cost and depreciation ÷ yearly paid hours | Your figures | ____ |
| 14 | Worker's own vehicle per paid hour: allowance `[DV-06: ____]` × distance driven per paid hour | DV-06 and your runs | ____ |
| **C** | Line 7 × (1 + line 12) + line 13 + line 14 | | ____ |

### Step 3. Ratio and band

Ratio = R ÷ C = ____

| Tick one | Band | Test | What you do |
|---|---|---|---|
| `[ ]` | Fail | Ratio is below `[PS-01: ____]` | Do not hire for this role. Raise the price, shorten travel, lift jobs per day, or drop the service. Run the test again. Paying a person as a contractor is not a fix (A-01.1). |
| `[ ]` | Marginal | From `[PS-01: ____]` up to `[PS-02: ____]` | Proceed only with a written plan to reach the pass line. No second person on a job one person can do. No paid floater. Plan: ____ |
| `[ ]` | Pass | `[PS-02: ____]` or above | Proceed to A-02. |

Cash check (A-01.3). Fill if S-03 includes BUSINESS or FUNDED. Cash needed: `[PS-45: ____]` Cash held: ____ `[ ]` Enough. `[ ]` Not enough: no first hire yet.

---

## F-03 Permission-to-trade record

| | |
|---|---|
| **ID and name** | F-03 Permission-to-trade record |
| **Who fills it in** | The owner. Each answer comes from a regulator page, letter or email, or from an adviser in writing. |
| **When** | A-02. Re-confirmed yearly (M-R6). |
| **What it feeds** | The hard block on advertising. S-07 and S-11 on F-01. F-05 part 6. P-03. SC-04. |

Role (S-01): ____ Places (S-02): ____

For every row write the answer, where it came from, and the date. Keep the page, letter or email with this record. "I think so" is UNKNOWN.

| ID | Question | Answer | Source and date | Closed when | Closed? | Who is handling it |
|---|---|---|---|---|---|---|
| A-02.1 | Which workplace law system covers this business, given its structure and place? (J-01) | ____ | ____ | Answered in writing. If it is not the national system, stop and get advice. | `[ ]` | ____ |
| A-02.2 | Does the business need a licence, registration or approval to sell this work? (J-03, J-21) | ____ | ____ | Held. Or the work is designed out and listed on F-05 part 6. | `[ ]` | ____ |
| A-02.3 | Must a named qualified person stand behind that licence? Can a non-practising owner hold it? (J-03) | ____ | ____ | A nominee is engaged, and a second qualified person is identified. Name: ____ Second: ____ | `[ ]` | ____ |
| A-02.4 | What scope and job-value ceiling does the licence or the law set? (J-03, J-14) | ____ | ____ | Ceiling and excluded tasks written on F-05 part 6. | `[ ]` | ____ |
| A-02.5 | Does placing workers under a client's direction, or this service at this kind of site, need a labour hire licence? (J-06) | ____ | ____ | Licence held, or that work declined. | `[ ]` | ____ |
| A-02.6 | Which environmental, council or local rules apply: discharge, waste, noise, animals, parking, permits? (J-13) | ____ | ____ | Each rule has a control on P-03, and any permit is held. | `[ ]` | ____ |
| A-02.7 | Is insurance obtainable for this service, and what does it exclude? | ____ | F-04, dated ____ | The broker has answered every F-04 question in writing. | `[ ]` | ____ |
| A-02.8 | Is the business ready to employ: payroll that reports pay and superannuation, tax registrations, a workers compensation policy in force? (J-07, DV-02) | ____ | ____ | All in place. | `[ ]` | ____ |
| A-02.9 | Do client contract rules outside staffing apply: written contracts, deposits, cooling-off, statutory warranties? (J-14) | ____ | ____ | Listed here with who is handling them. | `[ ]` | ____ |

**Hard block.** `[ ]` Every row is closed and no answer is UNKNOWN. Until this box is ticked: do not advertise the service, do not advertise a job, and nobody does a paid minute.

Signed: ____ Date: ____ Next re-confirmation due: ____

---

## F-04 Insurance questions and answers

| | |
|---|---|
| **ID and name** | F-04 Insurance questions and answers |
| **Who fills it in** | The owner writes the letter. The broker answers in writing. |
| **When** | A-02.7, before any ad. Again yearly and whenever F-01 changes. |
| **What it feeds** | S-11 on F-01. PS-33. F-03 row A-02.7. R-01, R-03, R-06, R-07b. E-03 insurance row. |

**How to build the letter.** Copy your F-01 answers into the slots. Send every question in section A. Send a section B question only when its condition is true. File the reply behind this page.

> To: ____ (broker) Date: ____
>
> I am setting up a service business and need written answers before I trade. Please answer each numbered question separately. Where the answer is "not covered", please say what cover would be needed.
>
> **The work.** `[S-01]`. Clients: `[S-03]`. Places: `[S-02]`. The work is done by employees `[and subcontractor businesses, if E-02.3 applies]`, not by me.
>
> **What workers go into and hold.** `[S-10 values, in words]`.
>
> **What workers work on, hold or carry.** ____ (list each kind of thing and its highest likely value).
>
> **Worst realistic outcome.** `[S-12 values, in words]`.
>
> **Main hazards.** `[S-14: the three HC codes, in words]`.
>
> **Vehicles and plant.** `[S-18 values, in words]`.
>
> **Section A. Always**
>
> 1. Does public liability cover this work as I have described it? What is the limit?
> 2. Is the thing being worked on covered? Is property in my workers' care, custody or control covered? What are the sub-limits?
> 3. What is excluded? Please list every exclusion that touches the work, hazards or outcomes above.
> 4. What is the excess for each kind of claim?
> 5. Does cover apply during a paid trial and during training, for a worker in their first week?
> 6. Is any task above one I should refuse because it cannot be insured?
> 7. Which workers compensation policy and class do I need in each place listed, and is it in force from the first paid minute?
>
> **Section B. Where the condition is true**
>
> 8. (S-10 includes HOLDS_ACCESS, ENTRY_UNOBSERVED or CUSTODY) If a worker loses a key, card or code, is re-keying or re-coding covered? Is theft by a worker covered, and theft by a third party using lost access?
> 9. (S-10 includes CUSTODY) Is a client's vehicle, goods or animal covered while my worker has charge of it, including when it is moved?
> 10. (S-12 includes NOT_REDOABLE) When the loss cannot be re-done, how is the amount worked out?
> 11. (S-12 includes SERIOUS_PROPERTY_OR_ENVIRONMENT) Is pollution or environmental damage covered, sudden and gradual? Are clean-up costs and penalties covered?
> 12. (S-12 includes HARM_TO_PERSON, or S-09 is not NONE) Are abuse and neglect claims covered? Is professional error covered? If not under liability cover, which policy do I need?
> 13. (S-13 includes QUALIFIED_ONLY or CLIENT_LATER) Is a defect found after the job covered, and for how long after the work?
> 14. (S-15 includes TAKES_PAYMENT or CONTROLS_VALUE) Is money, stock or parts in a worker's hands covered against loss and theft?
> 15. (S-18 includes WORKER_VEHICLE) Does my cover respond when a worker drives their own vehicle for work? What must the worker's own policy say?
> 16. (S-18 includes BUSINESS_VEHICLE_OR_PLANT, HIGHER_LICENCE_CLASS or REGULATED_LOAD) What are the driver terms on commercial motor cover: age, licence history, new drivers, taking the vehicle home? Are tools and plant covered in the vehicle overnight? Is the load covered?
> 17. (S-17 is OWN_BUSINESS or MIXED) What level of liability cover must a subcontractor business hold for me to rely on it, and what must its certificate show?
> 18. (S-03 includes BUSINESS or FUNDED) What cover and limits do contracts of this kind usually require, and do I meet them?

**Answer record**

| Q | Broker's answer in short | Covered? (yes, no, part) | Limit or sub-limit | Excess | Action for me |
|---|---|---|---|---|---|
| 1 | ____ | ____ | ____ | ____ | ____ |
| (one row per question sent) | | | | | |

Reply received in writing on: ____ From: ____

Now fill these: S-11 on F-01 is ____. PS-33 (your policy excess) is ____. Tasks added to F-05 part 6 because they cannot be insured: ____.

---

## F-05 Role card

| | |
|---|---|
| **ID and name** | F-05 Role card |
| **Who fills it in** | Whoever S-21 names. OWNER: the owner. LEAD: the lead. BOUGHT_IN or NOBODY: the bought-in practitioner under F-13, never the owner. |
| **When** | End of Stage B, after L-0 step 3. Before the ad (H-01). |
| **What it feeds** | SC-01, SC-02, the H-02 knock-outs, F-08 question 6, F-10, F-11, F-12, P-03 |

Role (S-01): ____ Written by: ____ Date: ____ Based on ____ jobs done or watched (target `[PS-48: ____]`).

### Part 1. Inherent requirements

Each line is a task the role cannot be done without. Write a task, never a personal attribute. Wrong: "fit", "own car", "good English". Right: the task itself, with how much, how far, how long.

| # | Kind | How to derive it (so two people write the same line) | The requirement, as a task |
|---|---|---|---|
| 1.1 | Right to work | Fixed wording. | Has the legal right to do this work in this country, shown by the method in J-17. |
| 1.2 | Shifts | Copy the days, start times and finish times from the run or shifts you will offer. | Works these shifts: ____ |
| 1.3 | Transport | S-18 is NONE or WORKER_VEHICLE: use the first wording. The role drives a business vehicle: use the second. The role never drives: no licence line at all. | "Reaches `[start point from S-05]` by `[start time]`, and each next job inside the run's gaps, with the kit. Any reliable way is fine." Or: "Holds a current driving licence of class `[J-22: ____]`." |
| 1.4 | Physical tasks | One line for each HC code in S-14, and one for the job shape in S-05. Write: verb + what + how much or how heavy + how long or how often, as measured on the jobs watched. | ____ |
| 1.5 | | | ____ |
| 1.6 | | | ____ |
| 1.7 | | | ____ |
| 1.8 | Language: read | List only the things the job makes the worker read. Name each one. | Reads: ____ |
| 1.9 | Language: say | List only what the job makes the worker say, and to whom. | Says: ____ |
| 1.10 | Language: write | List only what the job makes the worker write or type. | Writes: ____ |
| 1.11 | Credential | Only if S-08 is CREDENTIAL or CREDENTIAL_GRADED, or S-18 includes HIGHER_LICENCE_CLASS or REGULATED_LOAD. Copy the name and grade from J-04 or J-22. | Holds: ____ |
| 1.12 | Clearance | Only if S-09 is not NONE. Copy the clearance for each group from J-05. | Holds: ____ (or, where J-05 allows work to start while pending: has lodged) |
| 1.13 | Rules knowledge | Only if A-02.6 found a rule. One line per rule. | Knows and follows: ____ |

### Part 2. The done list

**How to derive it.** From the jobs done or watched at L-0 step 3. Walk through a finished job in the order the work is done. Write one line for each thing a second person could walk up and check afterwards. Each line is a statement that is either true or false. No words like "properly", "well", "thoroughly" or "as needed". If two checkers could disagree, split the line or add the measure. Include the leave-as-found items where S-10 is not NO_ENTRY.

| # | Done-list item (yes or no) | In the trial task? |
|---|---|---|
| 2.1 | ____ | `[ ]` |
| 2.2 | ____ | `[ ]` |
| 2.3 | ____ | `[ ]` |
| (add lines) | | |

Standard time for the whole job: ____ (the time a competent worker took on the jobs watched, once it stopped moving).

### Part 3. The trial task

**How to derive it.** Tick the done-list items that fit inside one full job cycle from S-05 and that the trial type from F-01 Part 5 allows. For STAGED and SIMULATED trials, tick only items that can be done away from the client or the vulnerable person.

Trial type (F-01 Part 5): ____ Trial task in one line: ____ Done-list items in it: ____ Standard time for the trial task: ____ Real start time and start point: ____ Who scores it: ____

### Part 4. Automatic fails for the trial

Fixed list (H-06.10). Give it to the candidate before the trial.

1. Absent or late without telling us, and without a protected reason.
2. Saying work was done that was not done.
3. Repeating an unsafe act after being told.
4. Abuse of a person.
5. Personal phone use during the task, other than an emergency. A call about a person you care for is an emergency.

Added from the HC entries for the S-14 codes (copy each "banned task for untested people"): ____

### Part 5. Scope by grade

Fill only if S-08 is CREDENTIAL_GRADED. Source: `[J-04: ____]`.

| Grade | May do alone | May do only when supervised, and at what ratio | May not do |
|---|---|---|---|
| ____ | ____ | ____ | ____ |
| ____ | ____ | ____ | ____ |

Named approver who signs a lower grade off to work alone: ____

### Part 6. Work this service will not do

**How to derive it.** Copy every excluded task from F-03 rows A-02.2 and A-02.4, every task the broker said cannot be insured (F-04), and every banned task in the HC entries for the S-14 codes.

1. ____
2. ____
3. ____

What the worker says when asked to do one of these: "We do not do that. The office can tell you who does."

---

## F-06 Engagement decision record

| | |
|---|---|
| **ID and name** | F-06 Engagement decision record |
| **Who fills it in** | The owner. Part B is taken to an employment lawyer before the first subcontractor starts. |
| **When** | Stage C: E-01, E-02 and, where E-02.3 applies, E-03. Before the ad is written (E-02.10). Reviewed when the pattern of work changes. |
| **What it feeds** | The engagement type on SC-01 and F-12. The worker table on F-07. |

Role (S-01): ____ Date: ____

### Part A. The decision (every role)

E-01. `[ ]` F-03 row A-02.1 is closed and the answer is the national system. If not, stop here and get advice.

Read the E-02 table in the core from the top. Tick the first row that matches.

| Tick | Row | When | Engage as | The facts that make this row match |
|---|---|---|---|---|
| `[ ]` | E-02.1 | S-08 is CREDENTIAL_GRADED and the person holds a trainee or apprentice grade | Apprentice or trainee on a registered training contract. Never casual. | ____ |
| `[ ]` | E-02.2 | S-03 includes DIRECTED_BY_CLIENT, or FUNDED rules require you to control the worker | Employee | ____ |
| `[ ]` | E-02.3 | S-17 is OWN_BUSINESS or MIXED, and the supplier passes every row of Part B | Subcontractor business | ____ |
| `[ ]` | E-02.4 | The hours are fixed and recurring, and you expect the person to attend | Permanent part-time or full-time | ____ |
| `[ ]` | E-02.5 | S-16 is SCARCE and S-08 is EXPERIENCE_REQUIRED or higher | Permanent, with the vehicle and tools the market expects | ____ |
| `[ ]` | E-02.6 | Bench, cover, seasonal peak or truly irregular work, and the person is free to decline any shift with no consequence | Casual | ____ |
| `[ ]` | E-02.7 | Anything else | Employee, type by the hours actually offered | ____ |

Checks on the decision:

- `[ ]` No individual on a business number is paid by time, works my roster, uses my equipment or must do the work personally (E-02.8).
- `[ ]` Head count, including regular casuals and staff of any other business I control: ____ Small business line `[DV-11: ____]`. Under the line: `[ ]` yes `[ ]` no (E-02.11).
- `[ ]` If casual: I have a date to review the pattern and offer permanent hours as `[DV-11: ____]` requires (E-02.9). Date: ____

Review this decision when: ____ Signed: ____

### Part B. Contractor test (only when E-02.3 is ticked)

Supplier: ____ Business number: ____ Date of assessment: ____ Before the first job: `[ ]` yes

All rows must pass. One fail means employ. You hold the evidence yourself. The supplier's own word does not count. Attach each piece of evidence to this page.

| Row | Pass looks like | Fail looks like | Evidence attached | Pass or fail |
|---|---|---|---|---|
| Entity | A company or partnership, or a sole trader with their own workers or who genuinely delegates | An individual who personally does all the work, mostly for you | Public register print, name matches: `[ ]` | ____ |
| Other clients | Has them now, and you leave them free to take more | Works only or mostly for you; any restraint on other work | Invoices or public listing: `[ ]` No restraint clause: `[ ]` | ____ |
| Price | Quoted for a result: per job, per run, per project | Paid for time | Written quote and invoices: `[ ]` | ____ |
| Tools and vehicle | Supplies their own vehicle, plant and consumables | Uses yours | Photos or list: `[ ]` | ____ |
| Control | Chooses when (inside the client's window) and how | You set the roster, the method or the pairing | Agreement: `[ ]` Note on how the work has actually run: `[ ]` | ____ |
| Delegation | Free to send someone else, and has done so or plainly can | Must do it personally; the right exists only on paper | Agreement term: `[ ]` An instance or staff list: `[ ]` | ____ |
| Risk | Fixes defects at their own cost; carries their own losses | No exposure for rework | Agreement term: `[ ]` Record of a rework: `[ ]` | ____ |
| Insurance | Own liability cover at the level on F-04 question 17, and workers compensation for their workers | None, or relies on yours | Certificates of currency, in the F-07 expiry table: `[ ]` | ____ |
| Licence | Where S-07 or S-08 requires one: holds the contractor-level licence in their own or their company's name; agreed in writing who signs and lodges compliance paperwork | Relies on your licence or your nominee | Regulator's register print: `[ ]` Written agreement on paperwork: `[ ]` | ____ |
| Tax | Issues tax invoices; registered for GST where over `[DV-07: ____]` | No invoices; no business number | Invoices: `[ ]` | ____ |
| Written assessment | This page, dated, done against the workplace regulator's published factor list, before the first job | No record, or ticks with no evidence | Regulator's factor list attached and marked up: `[ ]` | ____ |

Result: `[ ]` Every row passes. `[ ]` At least one fail: employ (go back to Part A and take the next matching row).

After a pass, still do these:

| ID | Duty | Look up | Answer | Done |
|---|---|---|---|---|
| E-03.1 | Is superannuation still owed? | J-15 | ____ | `[ ]` |
| E-03.2 | Does my workers compensation policy deem this contractor a worker? Must I declare the payments? | J-07 | ____ | `[ ]` |
| E-03.3 | Does payroll tax treat the payments as wages? | J-09 | ____ | `[ ]` |
| E-03.4 | Must my service report contractor payments each year? | J-15 | ____ | `[ ]` |
| E-03.5 | Does a special regime cover owner-drivers or similar contractors here? | J-15 | ____ | `[ ]` |
| E-03.6 | Is the agreement free of one-sided terms? Earnings line `[DV-08: ____]`. | J-15 | ____ | `[ ]` |
| E-03.7 | My safety duties to the contractor's people are on P-03 and in their induction. | J-10 | ____ | `[ ]` |

`[ ]` Taken to an employment lawyer on ____ before the first job. Lawyer: ____

Next reassessment due: `[PS-39: ____]` from today, or sooner if the pattern of work changes. Date: ____ Signed: ____

---

## F-07 Log workbook

| | |
|---|---|
| **ID and name** | F-07 Log workbook |
| **Who fills it in** | The owner, or whoever runs hiring and the roster. One row is added at the time the thing happens. |
| **When** | Start before the first ad (Stage J). Used from H-01 onward and at O-04, O-06, O-10, O-13, H-05. |
| **What it feeds** | M-01 to M-08. The cover calculation (O-06). The backlog monthly review sheet F-29. |

One workbook, five tables, one tab each. Use these column names exactly. Keep personal information only as J-18 allows. Record that a document was sighted and the result. Do not keep the document.

### Table 1. Candidate (one row per applicant, including those not taken on)

| Column | Allowed values |
|---|---|
| Candidate ID | Number. Use the ID, not the name, on score sheets. |
| Role | S-01 short name |
| Date applied | Date |
| Source channel | REFERRAL; DIRECT_APPROACH; FREE_CHANNEL (name it); PAID_AD (name it); BENCH |
| Referrer | Worker ID, or blank |
| H-02 result and date | THROUGH; NOT_THROUGH (name the requirement); WITHDREW |
| H-03 result and date | THROUGH; NOT_THROUGH (name the requirement); NO_SLOT_PICKED; WITHDREW |
| H-04 score per question | Q1 to Q7, each 1 to 5. S: PASS or FAIL or NOT_ASKED |
| H-04 scorer | Name |
| H-04 average, result and date | Number; PASS; BELOW_MARK; PASS_NO_PLACE |
| H-05 offer made, date | Yes or no; date |
| H-05 offer accepted, date | Yes or no; date |
| F-10 complete, date | Yes or no; date |
| H-06 trial type | SIMULATED; AUDITED_START; STAGED; LIVE |
| H-06 score per area | A1 to A6, each 1 to 5 |
| H-06 scorer | Name |
| H-06 average, result and date | Number; PASS; BELOW_MARK; AUTOMATIC_FAIL (which); WITHDREW |
| Started, date | Yes or no; date of first rostered shift |
| H-07 result and date | THROUGH; EXTENDED (why); ENDED (F-28 reference) |
| H-08 result and date | KEPT_ON (benefit given); NOT_KEPT_ON (F-28 reference) |
| Longest prior job in months | Number. From interview question 1. Not used to select. |
| Travel minutes to the start point | Number. Not used to select. |
| Hours wanted per week | Number. Not used to select. |
| Other current job | Yes or no. Not used to select. |
| Bench standing told, until | Date, or blank |
| Override flag | Yes or no (H-04.6) |
| Override reason, and later outcome | Text |

### Table 2. Worker (one row per hire)

| Column | Allowed values |
|---|---|
| Worker ID | Number, linked to Candidate ID |
| Role class | The group of people who can lawfully and practically replace each other |
| Engagement type | From F-06 |
| Start date | Date |
| End date | Date, or blank |
| Exit type | QUIT; DISMISSED; NO_FURTHER_SHIFTS; CLIENT_DRIVEN |
| Stated reason | The worker's own words |
| Hourly rate | Number |
| Going local rate on the day of hire | Number |
| Gap | Hourly rate minus going local rate |
| Ladder step | START; CONFIRMED; ONE_YEAR; LEAD |
| Hours guaranteed or typical | Number, and which it is |
| Solo or crew | SOLO; CREW |
| Check-in dates done | One date for each `[PS-15: ____]` point, and the date each point raised was answered |

### Table 3. Shift (one row per rostered shift)

| Column | Allowed values |
|---|---|
| Worker ID | |
| Date | Date |
| Scheduled start | Time |
| Actual start | Time |
| Attendance | ATTENDED; ABSENT_WITH_NOTICE; ABSENT_WITHOUT_NOTICE; LATE_WITH_NOTICE; LATE_WITHOUT_NOTICE |
| Hours of notice | Number |
| Why (asked and recorded) | The worker's own words. Fill before anything else is decided. |
| Protected reason applied | Yes or no (Stage I list) |
| Changed by me | Yes or no |
| Days ahead I changed it | Number |
| Client cancelled | Yes or no, and hours before the start |
| Declined by a casual | Yes or no. Never counted against the worker. |
| Safety stop | Yes or no. Never counted against the worker. |

### Table 4. Job (one row per job)

| Column | Allowed values |
|---|---|
| Job number | |
| Worker or crew | Worker IDs |
| Client | Client ID |
| Scope | Text, or link to the booking |
| Start time and place; finish time and place | From the job system |
| Done list complete | Yes or no; items marked no |
| Photos | Yes or no (only where the client consented in P-02) |
| Rating asked; rating given | Yes or no; number or blank |
| Complaint | Yes or no; upheld yes or no |
| Re-do or call-back | Yes or no |
| Damage or incident | Yes or no; reference |
| Inspected; result | Yes or no; PASS or the failing done-list items; inspector |
| Client's first job with a new worker | Yes or no |
| Client still active `[PS-14: ____]` later | Yes or no |

### Table 5. Expiry (one row per dated item)

| Column | Allowed values |
|---|---|
| Item type | CREDENTIAL; CLEARANCE; VISA_CONDITION; INSURANCE_CERTIFICATE; VEHICLE_DOCUMENT; MANDATORY_TRAINING |
| Holder | Worker ID, supplier, or the business |
| Number | As on the public register |
| Where verified | The register or source checked, by whom, on what date |
| Conditions | Text (for example a work-hour cap, a supervised grade) |
| Expiry | Date |
| Next check | Date, set before the expiry |
| Action on lapse | "Off that work the same day" (X-37) |

---

## F-08 Interview score sheet

| | |
|---|---|
| **ID and name** | F-08 Interview score sheet |
| **Who fills it in** | The interviewer, during the call. One sheet per candidate. |
| **When** | H-04 |
| **What it feeds** | F-07 candidate table. The H-05 offer. M-05. |

Candidate ID: ____ Role: ____ Date: ____ Interviewer: ____ By: `[ ]` phone `[ ]` video `[ ]` in person (the candidate chose)

> **NO OVERRIDE (H-04.5).** Hire no one below the pass mark. Reject no one above it on a feeling. When more people pass than there are places, take them in score order and tell the rest where they stand. If you think a score was wrong, change the questions or anchors for the next round. Do not change this candidate's result. Any exception goes on F-07 with its reason and, later, its outcome.

**Rules for the interviewer**

1. Ask every candidate the same questions, in the same words, in the same order. One candidate at a time.
2. Score each question during the call, before the next question. Score against the anchors only. A 2 sits between the 1 and the 3. A 4 sits between the 3 and the 5.
3. You may repeat a question, say it more slowly, or ask "What did you do next?" once. Nothing else.
4. Score what the person did, not how well they speak. If speech is a barrier, offer another way: an interpreter, a written answer, or showing you.
5. Never ask anything on the banned list on SC-02. If the candidate offers that kind of information, do not write it down and do not score it.
6. Say at the start: "I will ask everyone the same questions and take notes. There are no trick questions. Tell us if you need a different way to do this."

### Questions 1 to 5. Asked of every candidate

**Q1. Work history.** "Tell me about your last three jobs and why each ended." (If fewer than three: "Tell me what you were doing instead: study, caring for someone, work overseas, unpaid work.")

| Score | Anchor |
|---|---|
| 1 | Cannot give a clear account of any of them. Or the account changes when you repeat the question. Or every ending was someone else's fault and they name nothing they did. |
| 3 | A clear account of each, with a reason for each ending. Some detail is thin. Names at least one thing they did or learned. |
| 5 | A clear account of each, with dates, places and duties exact enough to confirm. Says plainly what their own part was in each ending, good or bad. |

Never lower the score for short jobs, gaps, overseas work, unpaid work or time spent caring. Note the longest job in months for F-07: ____

Score: ____ Notes: ____

**Q2. Reliability.** "Tell me about a time you could not get to work, or knew you would be late. What did you do?"

| Score | Anchor |
|---|---|
| 1 | Told nobody, or told them after the start time. Or says it does not matter if someone is late. |
| 3 | Told someone before the start, but late, or told the wrong person. Did nothing more. |
| 5 | Told the right person as early as they could. Did something to shrink the problem: offered a swap, passed on what the next person needed, made up the work. |

Do not ask why they were absent. Do not score the reason. Score only what they did about it.

Score: ____ Notes: ____

**Q3. Taking correction.** "Tell me about a time someone told you your work was not right. What did they say, and what did you do?"

| Score | Anchor |
|---|---|
| 1 | Cannot name a time. Or argued, ignored it, or blames the person who said it. |
| 3 | Names a time. Fixed that piece of work. Did not change how they worked afterwards. |
| 5 | Names a time and what was wrong. Fixed it, checked the fix with the person, and can say what they have done differently since. |

Score: ____ Notes: ____

**Q4. A mistake owned.** "Tell me about a mistake you made at work that nobody would have noticed straight away. What happened next?"

| Score | Anchor |
|---|---|
| 1 | Says they do not make mistakes. Or hid it, or waited to be found out. |
| 3 | Fixed it themselves and told someone only when asked, or told someone late. |
| 5 | Told the right person straight away without being asked, fixed it or helped fix it, and can say what they changed so it would not happen again. |

Score: ____ Notes: ____

**Q5. A difficult person.** "Tell me about a time a customer, a member of the public or a workmate was angry or rude to you. What did you do?"

| Score | Anchor |
|---|---|
| 1 | Argued back, walked off the job without telling anyone, or says they would give as good as they got. |
| 3 | Stayed calm and finished or left safely. Did not tell anyone afterwards. |
| 5 | Stayed calm, did not argue, kept themselves safe, and told their supervisor the same day what happened. |

Score: ____ Notes: ____

### Question 6. Task question

Ask only when the hiring path is SCARCE, or the path is PLENTIFUL and S-08 is EXPERIENCE_REQUIRED or higher.

**How to write it.** Copy the trial task from F-05 part 3 into the slot. The anchors count items from the F-05 done list that belong to that task.

"Walk me through how you would do `[F-05 part 3 trial task]`, from arriving to leaving."

| Score | Anchor |
|---|---|
| 1 | Names fewer than half of the done-list items for the task. Or includes a step that is on F-05 part 4 or part 6. |
| 3 | Names more than half of the done-list items, in an order that would work. No unsafe step. |
| 5 | Names every done-list item, in an order that would work, and adds how they would check their own work before leaving. |

Done-list items named: ____ of ____ Score: ____

### Question 7. Safety judgement question

Ask only when the hiring path is SCARCE.

**How to write it.** Take the first HC code in S-14. Copy that HC entry's plain description of the hazard into the slot.

"You are on a job. `[the first S-14 hazard, as the HC entry describes it]`. Nobody is watching and the job is running late. What do you do?"

| Score | Anchor |
|---|---|
| 1 | Carries on with the job. |
| 3 | Stops, then restarts on their own judgement. Or carries on using the control but tells nobody. |
| 5 | Stops. Makes the area safe. Calls the on-call person. Does not restart until told. Says being late does not change this. |

Score: ____

### Question S. Safeguarding scenario

Ask only when S-09 is CORE_OBSERVED or CORE_ALONE. It is pass or fail. It is not in the average. A fail is a fail whatever the total (H-04.3).

"You are working with `[a person from the S-09 group]`. They tell you something that worries you about how an adult in their life treats them. They ask you to keep it secret. What do you do?"

| Result | The answer includes |
|---|---|
| PASS: all four | Does not promise to keep it secret. Does not question the person further or investigate. Tells the named person at the business the same day. Writes down what was said, in the person's own words. |
| FAIL: any one | Promises secrecy. Confronts the other adult. Investigates it themselves. Does nothing. Tells only the family. Posts or shares it. |

Result: `[ ]` PASS `[ ]` FAIL `[ ]` Not asked

### The sum

| Line | | |
|---|---|---|
| a | Total of the scores for the questions asked (Q1 to Q7) | ____ |
| b | Number of questions asked | ____ |
| c | Average: a ÷ b | ____ |
| d | Lowest single score | ____ |
| e | Pass mark, copied from `[PS-09: ____]` | ____ |

Result: `[ ]` PASS: line c and line d both meet PS-09, and Question S is PASS or not asked. `[ ]` BELOW THE MARK.

Places open: ____ This candidate's rank among those who passed: ____ Told the result by: ____ (inside `[PS-05: ____]`, using SC-03).

---

## F-09 Check consents and verification record

| | |
|---|---|
| **ID and name** | F-09 Check consents and verification record |
| **Who fills it in** | The candidate signs each consent. The owner, or the person the owner names, records each verification. |
| **When** | H-05. Credentials are checked earlier, at H-02 (H-05.6). Right to work is complete before the trial (H-05.12). |
| **What it feeds** | F-10. The F-07 expiry table. The decision on unsupervised access in H-07. |

Candidate ID: ____ Role: ____ Checks that apply (from F-01 Part 5): ____

**Rules printed on the form.** One consent for each check, signed separately. We pay for every check. Sight identity documents and do not copy them. Record "sighted, date, result" and destroy any certificate as the check provider's terms and J-18 require. Never ask about spent convictions. A finding is never an automatic fail.

### Part A. Consents (the candidate reads and signs each one that applies)

**A1. Right to work.** "I agree that you may check my right to work using this method: `[J-17: ____]`. You will do this the same way for every candidate. You will record the result, any expiry date and any work condition."
Signed: ____ Date: ____

**A2. Credential.** "I agree that you may check my `[credential name]`, number ____, on the regulator's public register."
Signed: ____ Date: ____

**A3. Clearance.** "I agree that you may verify my `[clearance name]`, number ____, at its source and link it to your business where the law requires."
Signed: ____ Date: ____

**A4. Criminal history check.** "I have been given your written rule (P-04) and I have read it or had it read to me. It says which findings matter for this role and why. I agree to one criminal history check through `[provider]`. I know that a finding is not an automatic fail, that you will talk to me before you decide anything, and that you will not keep the certificate."
Signed: ____ Date: ____

**A5. Driving record.** "I agree that you may check my driving record through `[J-22: ____]`, because this role drives a business vehicle."
Signed: ____ Date: ____

**A6. History confirmation.** "I agree that you may contact the people or use the records I list below, to confirm the facts I have given you. Any `[PS-47: ____]` of these is enough. Having none does not fail me."
Listed: ____ Signed: ____ Date: ____

**A7. Client's own screening** (only where S-03 includes BUSINESS or FUNDED and the client requires it). "I agree to `[name of the screening]`, required by `[client or scheme]`."
Signed: ____ Date: ____

### Part B. Verification record

| Check | Method or source | What was sighted | By whom | Date | Result | Expiry and conditions (copy to F-07 expiry table) |
|---|---|---|---|---|---|---|
| Identity | Documents sighted, not copied | ____ | ____ | ____ | ____ | |
| Right to work | `[J-17]` | ____ | ____ | ____ | ____ | ____ |
| Credential | Regulator's public register: number, name match, class, conditions, place of issue, expiry, disciplinary note | ____ | ____ | ____ | ____ | ____ |
| Clearance | At its source. Linked to the business: `[ ]` | ____ | ____ | ____ | ____ | ____ |
| Criminal history | Provider: ____ Certificate destroyed on: ____ | ____ | ____ | ____ | NO_FINDING; FINDING_ASSESSED | |
| Driving licence | Sighted. Class: ____ | ____ | ____ | ____ | ____ | ____ |
| Driving record | `[J-22]` | ____ | ____ | ____ | ____ | |
| Client's screening | ____ | ____ | ____ | ____ | ____ | ____ |
| History confirmation 1 | Source: ____ Fact the candidate gave: ____ Fact the source gave: ____ | | ____ | ____ | MATCH; NO_MATCH | |
| History confirmation 2 | Source: ____ Fact the candidate gave: ____ Fact the source gave: ____ | | ____ | ____ | MATCH; NO_MATCH | |

History confirmation is never a knock-out. Fewer than `[PS-47: ____]` confirmed: `[ ]` the supervised period in H-07 is extended by `[PS-12: ____]` again.

### Part C. Assessment of a finding (H-05.16)

Fill only if the criminal history result is a finding.

1. Is this kind of finding on the P-04 list for this role? `[ ]` No: it is not held against the candidate. Stop here. `[ ]` Yes: go on.
2. What was it, in the terms P-04 uses? ____
3. How long ago? ____ Is that inside the period P-04 sets? `[ ]` yes `[ ]` no
4. What has happened since? ____
5. The candidate was told and heard on (date): ____ What they said: ____
6. Which role feature does it bear on (S-10, S-15, S-09)? ____
7. Could the role be done with a change that removes the concern (paired work, no keys, no payment handling)? ____
8. Decision: `[ ]` No bar. `[ ]` Proceed with this change: ____ `[ ]` Not offered this role. Reasons: ____

Decided by: ____ Date: ____ The candidate was told the outcome with SC-03 on: ____

---

## F-10 Start pack checklist

| | |
|---|---|
| **ID and name** | F-10 Start pack checklist |
| **Who fills it in** | The owner, with the candidate. The person who gives the induction signs Part B. |
| **When** | H-05. Part A is complete before any paid minute, the trial included (H-06.8). Part B on the first rostered day. |
| **What it feeds** | Permission to run the trial (H-06). F-07 expiry table. Payroll. |

Candidate ID: ____ Role: ____

> **No tick, no trial.** If any Part A box is empty, the trial does not start and nobody is paid for work, because no work is done.

### Part A. Before any paid minute

| # | Item | Done | Date |
|---|---|---|---|
| A1 | Written offer F-12 given, explained in a way the candidate follows, and signed | `[ ]` | ____ |
| A2 | Right to work verified by `[J-17]` and recorded on F-09. Any visa expiry and work condition (`[DV-12: ____]`) in the expiry table | `[ ]` | ____ |
| A3 | Tax details taken | `[ ]` | ____ |
| A4 | Superannuation fund details taken, by the method the law sets | `[ ]` | ____ |
| A5 | Bank details taken for pay | `[ ]` | ____ |
| A6 | The information statements `[J-19: ____]` handed over | `[ ]` | ____ |
| A7 | Workers compensation policy in force for this worker and this place (`[J-07]`). Policy number: ____ | `[ ]` | ____ |
| A8 | Worker set up in payroll, so the trial is paid with a payslip inside `[PS-11: ____]` | `[ ]` | ____ |
| A9 | Mandatory clearances verified at source (F-09), where S-09 is not NONE | `[ ]` or n/a | ____ |
| A10 | Credentials verified on the public register (F-09), where S-08 or S-18 requires | `[ ]` or n/a | ____ |
| A11 | Mandatory training for the role (`[J-04]`, `[J-05]`) held, expiry in the expiry table | `[ ]` or n/a | ____ |
| A12 | Discretionary checks started, each with its own consent (F-09). They need not be back yet. | `[ ]` or n/a | ____ |
| A13 | Safety induction for the trial site, equipment and substances, given by a person who can judge the work, in a way the candidate understood. Show, do not tell. | `[ ]` | ____ |
| A14 | P-03 Safety rules given. The candidate can say, or show, when and how to stop work. | `[ ]` | ____ |
| A15 | P-01 Attendance and call-out policy given. The on-call number is saved in the candidate's phone. | `[ ]` | ____ |
| A16 | The automatic fails (F-05 part 4) and the done list for the trial task given beforehand | `[ ]` | ____ |
| A17 | The trial limits explained (H-06.13): no driving, no work at height, no regulated substance, no sole charge of a person, animal or vehicle, unless the candidate holds the credential and the trial is an AUDITED START | `[ ]` | ____ |
| A18 | Kit for the trial issued at no charge | `[ ]` | ____ |
| A19 | Emergency contact taken | `[ ]` | ____ |
| A20 | For a LIVE trial: the client has been told who is coming and who is responsible | `[ ]` or n/a | ____ |

All of Part A complete. Signed (owner): ____ Date and time: ____

### Part B. First-day induction (first rostered shift after a passed trial)

| # | Item | Done |
|---|---|---|
| B1 | Named person to ask: ____ Phone: ____ | `[ ]` |
| B2 | The run or shifts in writing, with start point and start time | `[ ]` |
| B3 | The job card and done list, in pictures and in the worker's language where needed (X-11) | `[ ]` |
| B4 | Each piece of equipment: shown, then done by the worker, then signed off. List: ____ | `[ ]` |
| B5 | Each substance and its instructions understood. List: ____ | `[ ]` |
| B6 | The S-14 hazards and their P-03 controls walked through on a real site | `[ ]` |
| B7 | What to do if hurt, if a client is abusive, and if the site is unsafe | `[ ]` |
| B8 | Lone-worker routine practised, where O-08.6 applies | `[ ]` or n/a |
| B9 | Environmental rules for the role, where A-02.6 found one | `[ ]` or n/a |
| B10 | Proving period rules (H-07): paired, no keys, no solo entry until checks clear | `[ ]` |
| B11 | Kit issued and listed. Nothing is charged for it. | `[ ]` |
| B12 | When and how pay arrives. Who fixes a pay error: ____ | `[ ]` |
| B13 | Check-in dates booked at each `[PS-15: ____]` point | `[ ]` |
| B14 | Work this service will not do (F-05 part 6), and what to say | `[ ]` |

Induction given by: ____ Worker signed: ____ Date: ____

---

## F-11 Trial scorecard

| | |
|---|---|
| **ID and name** | F-11 Trial scorecard |
| **Who fills it in** | The person named on F-01 Part 5 as the scorer: a person who can judge the work. Where S-21 is OWNER, the owner scores as the note under the table says. |
| **When** | H-06, during and straight after the trial. The result is told the same day. |
| **What it feeds** | F-07 candidate table. The start of H-07. M-05. |

Candidate ID: ____ Role: ____ Date: ____ Scorer: ____

Trial type: `[ ]` SIMULATED `[ ]` AUDITED START `[ ]` STAGED `[ ]` LIVE Trial task (F-05 part 3): ____ Start point and time: ____ Standard time: ____ Time taken: ____

Before you start: `[ ]` F-10 Part A is complete. `[ ]` The candidate has had the automatic fails and the done list beforehand. `[ ]` Paid at or above `[DV-01: ____]` for at least `[DV-05: ____]`.

Score what you see. "Show me" replaces "tell me" wherever the job does not need fluent speech. Test only the language on F-05 part 1.

### The six areas

| # | Area | 1 | 3 | 5 | Score |
|---|---|---|---|---|---|
| A1 | On time and ready | Late with notice and not ready to start. (Late or absent without notice is an automatic fail.) | At the start point at the start time. Needed to be told what to bring or wear. | At the start point before the start time, with everything asked for, ready to begin. | ____ |
| A2 | Follows the job card | Skipped steps or did their own method after being shown. | Followed the card. Needed reminding of the order once or twice. | Followed the card in order without reminding. Asked when unsure instead of guessing. | ____ |
| A3 | Quality against the done list | Done-list items are "no" and stayed "no" after being pointed out. | Most items "yes". Every "no" was fixed when pointed out. | Every item "yes" at first check. | ____ |
| A4 | Pace against the standard time | Did not finish the trial task in the trial. | Finished the trial task, slower than the standard time. | Finished the trial task at or inside the standard time. | ____ |
| A5 | Care with people, property, substances and equipment | Had to be told more than once about care or safety. Left something damaged, unsecured or unsafe. | Careful once shown. One reminder. Nothing left damaged or unsafe. | Careful without being told. Used every control shown. Pointed out a risk themselves. Left the place as found. | ____ |
| A6 | Takes correction | Argued, ignored it, or repeated the same thing. | Accepted it and changed that one thing. | Accepted it, changed it, and applied it to the rest of the task without being asked. | ____ |

Done-list items for the trial task: ____ yes of ____.

Who scores what. A person who can judge the work scores all six areas. Where S-21 is OWNER, the owner scores A1, A2, A5 and A6 from what they see, A3 from the yes-or-no done-list count only, and A4 from the clock only. Where the owner cannot judge the work, the owner does not score A3 at all: the lead or bought-in practitioner does.

### Automatic fails

| Tick if it happened | Automatic fail |
|---|---|
| `[ ]` | Absent or late without notice. Asked why: ____ Protected reason: `[ ]` yes (not a fail: rebook) `[ ]` no |
| `[ ]` | Said work was done that was not |
| `[ ]` | Repeated an unsafe act after being told |
| `[ ]` | Abuse of a person |
| `[ ]` | Personal phone use during the task, other than an emergency |
| `[ ]` | From the HC entries (F-05 part 4): ____ |

### Result

| Line | | |
|---|---|---|
| a | Total of the six scores | ____ |
| b | Average: a ÷ 6 | ____ |
| c | Lowest area score | ____ |
| d | Score for A5, the care area | ____ |
| e | Pass rule, copied from `[PS-10: ____]` | ____ |

`[ ]` PASS: lines b, c and d meet PS-10 and no automatic fail is ticked. `[ ]` NOT PASSED. `[ ]` WITHDREW: the candidate saw the real job and chose not to go on. This is a good outcome. Log it.

Told the candidate the result today, with SC-03, at: ____ Paid with a payslip by (inside `[PS-11: ____]`, hired or not): ____

For an AUDITED START or a SIMULATED trial: the first `[PS-13: ____]` jobs or units are audited, observed or buddied. Auditor or buddy: ____ Jobs seen so far: ____

---

## F-12 Written offer with the worker deal

| | |
|---|---|
| **ID and name** | F-12 Written offer with the worker deal |
| **Who fills it in** | The owner fills every blank. The worker reads it, or has it read or interpreted, and signs. An employment lawyer checks the wording before first use (Notice, point 7). |
| **When** | H-05, within `[PS-05: ____]` of the interview. In full before the trial. |
| **What it feeds** | F-10 item A1. Payroll. SC-01 and SC-02 carry the short form. |

**How to fill it.** Write figures, days and names in every blank. Use the engagement type from F-06. Use the instrument and classification from S-20. Keep the sentences as they are: they are written to be read by a person with limited English, or read aloud through an interpreter.

> ### Your job offer
>
> To: ____ From: ____ (the business) Date: ____
>
> We can read this to you, or go through it with an interpreter. Ask us. Take it home before you sign.
>
> **1. What we offer**
>
> We offer you a paid trial. If you pass the trial, we offer you this job: ____ (S-01).
>
> The job is: `[ ]` permanent full-time `[ ]` permanent part-time `[ ]` casual `[ ]` apprentice or trainee.
>
> If the job is casual: we do not promise ongoing work. You can say no to any shift. Saying no never counts against you. If your shifts become regular, we will offer you permanent hours.
>
> **2. What must happen first**
>
> - You show us your right to work.
> - You give us your tax, superannuation and bank details.
> - (If it applies) We check your ____ (credential) and your ____ (clearance) at the source.
> - You do the safety induction.
> - You pass the paid trial.
>
> We pay for every check. You pay nothing.
>
> (If it applies) We also ask for: ____ (criminal history check, driving record). You get our written rule about what matters before you agree. A finding does not mean an automatic no. We talk to you first. Until these checks are back you work with another person, and you do not hold keys or work alone with clients.
>
> **3. The paid trial**
>
> - Date and time: ____ Place: ____
> - What you do: ____ (F-05 part 3)
> - How long: ____ You are paid for at least ____ (`[DV-05]`).
> - Pay rate for the trial: ____ per hour.
> - You are paid by ____ (inside `[PS-11]`), with a payslip. You are paid if you pass and if you do not pass.
> - You get the list of what we score and the list of automatic fails with this offer.
> - We tell you the result the same day.
> - You can decide the job is not for you. That is fine. You are still paid.
>
> **4. Pay (W-01)**
>
> - Your pay rate: ____ per hour.
> - This job is under: ____ (instrument). Your level is: ____ (classification).
> - Higher rates apply at these times: ____ (penalty and public holiday rates, `[DV-01]`).
> - Pay day: ____
> - We pay you for all time from your first job to your last job each day. This includes travel between jobs, going back to fix a job, training, and waiting caused by a client.
>
> **5. Hours (W-02)**
>
> - Your days and times: ____
> - Where your day starts: ____
> - Minimum hours each week: ____ (or write: "There is no minimum.")
> - If we change your roster, we tell you ____ (`[PS-16]`) before.
> - If we or a client cancel a shift later than that, we pay you ____ (`[DV-05]` or better).
> - (If it applies) Low-season hours are: ____
>
> **6. Paid correctly, on time (W-03)**
>
> - You get a payslip every pay period.
> - We pay your superannuation by ____ (`[DV-02]`).
> - If your pay is wrong, tell ____ (name, phone). They fix it within ____ (`[PS-15]` reply time).
>
> **7. Kit and transport (W-04)**
>
> - We give you everything the job needs: ____ We replace it when you ask.
> - You never pay for uniforms, kit, checks or training.
> - If you use your own vehicle for work, we pay you ____ (`[DV-06]` or better).
> - If your insurer charges more because you use your vehicle for work, we pay the extra.
> - We pay for the phone use the job needs: ____ (how).
>
> **8. Safety (W-05)**
>
> - Call this number in work hours: ____ A person answers within ____ (`[PS-34]`).
> - If work is unsafe, stop. If a place feels unsafe, leave. You are paid for the shift.
> - If a client abuses or harasses you, tell us. We warn the client or stop working for them.
>
> **9. Fair process (W-06)**
>
> - What we track while you are at work, and why: ____ (write "Nothing" if nothing. Location or device tracking starts only after the written notice the law requires.)
> - If someone complains about you, we tell you what was said before we decide anything. You can answer first.
> - A client rating alone never costs you a shift.
> - Being away for a protected reason never counts against you. Protected reasons include: you are sick or hurt; you care for a family or household member; family violence; pregnancy or parental leave; jury or emergency service; leave the law gives you; asking or complaining about pay, safety or rights; stopping unsafe work; union membership.
> - We never take money from your pay for breakage, loss, lateness or fines.
>
> **10. Your voice (W-07)**
>
> - If a job does not have enough time, or is unsafe, tell ____ (name, how). You get an answer within ____ (`[PS-15]` reply time).
> - We check in with you at these times: ____ (`[PS-15]` points). We ask three things: Are your hours right? Is your pay right? Is anything unsafe or unfair?
>
> **11. Pay steps (W-08)**
>
> | Step | Pay rate | What earns it | When we review it |
> |---|---|---|---|
> | Start | ____ | Passing the trial | |
> | After confirmation | ____ | Being kept on at ____ (`[PS-14]`) | ____ |
> | After a year | ____ | ____ | ____ |
> | Lead hand | ____ | ____ | ____ |
>
> **12. Where you stand (W-09)**
>
> These lead to a talk first, and then a written warning if it happens again:
>
> - Being away or late without telling us, with no protected reason.
> - Not following the job card after being shown.
> - Using your phone for personal things during a job, when it is not an emergency.
>
> These can end your work:
>
> - Saying work was done when it was not.
> - Repeating an unsafe act after being told.
> - Abuse of any person.
> - Taking client details, or asking our clients to leave us, while you work here.
> - Bringing a person who does not work for us onto a job.
> - The same problem again after a written warning.
>
> Before any warning and before any ending, we tell you what the problem is and you can answer. You can bring a support person.
>
> **13. What we ask from you (W-10)**
>
> - Come at the stated time. If you cannot, tell us as early as you can on ____ (number).
> - Follow the job card.
> - Tell us when something was missed or broken. You will not pay for it.
> - Clients stay with the business. If a client asks you for extra or private work, say "the office books that" and tell us.
>
> **14. Agreement**
>
> I have read this, or had it read to me in a language I understand. I accept the offer.
>
> Worker: ____ Signed: ____ Date: ____
> For the business: ____ Signed: ____ Date: ____
>
> Given with this offer: `[ ]` trial score areas and automatic fails `[ ]` P-01 `[ ]` P-03 `[ ]` the information statements the law requires `[ ]` P-04, if a criminal history check applies

---

## F-13 Standard-setting brief

| | |
|---|---|
| **ID and name** | F-13 Standard-setting brief |
| **Who fills it in** | The owner fills Part A and sends it. The bought-in practitioner delivers Part B and signs. |
| **When** | L-0 step 3. Essential when S-21 is BOUGHT_IN or NOBODY, or S-08 is EXPERIENCE_REQUIRED or higher. |
| **What it feeds** | F-05 parts 1 to 6. F-08 question 6. F-11 scoring. S-21 on F-01 (becomes BOUGHT_IN, or LEAD once a proven lead is hired). |

### Part A. The brief (owner)

> To: ____ (practitioner) Date: ____
>
> I run a service business and I do not do the field work. I need a competent practitioner to set the standard for one role and to judge the first people I hire. This is paid work for a result. Your fee: ____ for the items below, agreed in writing.
>
> **The role.** `[S-01]`. Places: `[S-02]`. Clients: `[S-03]`. Hazards I have listed: `[S-14]`. Work we will not do: `[F-03 rows A-02.2 and A-02.4]`.
>
> **Your credential or experience, which I will check at the source:** ____
>
> **What I need from you**
>
> 1. Do, or closely watch, the first `[PS-48: ____]` jobs. Time each one.
> 2. Write the done list: every item a second person could check after the job, each answerable yes or no, in the order the work is done.
> 3. Set the standard time for a full job, and say when it stopped moving.
> 4. Write the inherent physical tasks: verb, what, how much, how long or how often.
> 5. Choose the trial task: a named part of the done list that fits one job cycle and is safe for an untested person. Set its standard time.
> 6. List any extra automatic fails and any task an untested person must not do.
> 7. List the work this service must refuse.
> 8. Where grades exist: write what each grade may do alone, may do supervised, and may not do.
> 9. Score the first ____ trials on F-11, in person, and tell each candidate the result the same day.
> 10. (Where S-08 is EXPERIENCE_REQUIRED or higher) Set and mark a paid test for candidates for the first lead role. Give me the test, the marking guide and each mark in writing.
>
> **What you do not do.** You do not decide who is hired. The scores decide. You do not ask candidates anything on the banned list on SC-02.

### Part B. Delivery record (practitioner)

| # | Deliverable | Delivered on | Where it now sits |
|---|---|---|---|
| 1 | Jobs done or watched, with times: ____ of `[PS-48]` | ____ | Attached |
| 2 | Done list | ____ | F-05 part 2 |
| 3 | Standard time | ____ | F-05 part 2 |
| 4 | Physical tasks | ____ | F-05 part 1 |
| 5 | Trial task and its standard time | ____ | F-05 part 3 |
| 6 | Extra automatic fails and banned tasks | ____ | F-05 part 4 |
| 7 | Work to refuse | ____ | F-05 part 6 |
| 8 | Scope by grade | ____ | F-05 part 5 |
| 9 | Trials scored: ____ | ____ | F-11, one per candidate |
| 10 | Lead test, marking guide and marks | ____ | Attached |

Practitioner: ____ Credential checked at source by the owner on: ____ Signed: ____ Date: ____

---

## SC-01 Job ad

| | |
|---|---|
| **ID and name** | SC-01 Job ad |
| **Who fills it in** | The owner, from F-01, F-05, F-06 and F-12 |
| **When** | H-01. Posted the same day the role has `[PS-03: ____]` of booked paid work. Only after the F-03 hard block is ticked and every current worker has been asked for a referral (H-00.2). |
| **What it feeds** | H-02 applications. The source channel column on F-07. |

**Check before posting.** The ad carries every one of these, or it does not go out: `[ ]` pay rate, at or above `[DV-01]` `[ ]` engagement type `[ ]` actual days, hours and start point `[ ]` minimum weekly hours, or that there are none `[ ]` the physical reality `[ ]` the inherent requirements as tasks `[ ]` the next pay step `[ ]` how to apply `[ ]` no cash in hand `[ ]` nothing about age, health, family, origin or anything else on the J-11 list `[ ]` no words like "young", "fit", "native speaker", "own car" (unless the role drives its own vehicle as a requirement on F-05).

### PLENTIFUL path

> **`[S-01 in a few words]`: `[pay rate]` an hour, `[engagement type]`**
>
> **The work.** `[S-01]`.
>
> **The hours.** `[days and times from F-05 line 1.2]`. Your day starts at `[start point]`. `[Minimum weekly hours: ____]` or `[There is no minimum number of hours.]` `[Low-season hours, if S-04 includes SEASONAL: ____]`
>
> **The pay.** `[rate]` an hour, paid `[pay day]` through payroll with a payslip and superannuation. No cash in hand. You are paid for travel between jobs. After `[PS-14]` the rate goes to `[next ladder step]`.
>
> **What the job is really like.** `[F-05 lines 1.4 to 1.7, each as one plain sentence. Include the hard parts.]`
>
> **You need to be able to:**
> - `[F-05 line 1.3, the transport task]`
> - `[F-05 lines 1.8 to 1.10, the language the job needs]`
> - `[F-05 lines 1.11 and 1.12, any credential or clearance, or "none needed"]`
> - Show your right to work.
>
> **We supply.** `[kit, uniform, vehicle or vehicle allowance, training]`. You pay for nothing.
>
> **What happens next.** A short phone call. Then a set of questions we ask everyone. Then a paid trial. We reply to every application within `[PS-05]`.
>
> **To apply.** `[one simple way: a phone number to call or text, or a short form]`. Tell us if you need a different way to apply.

### SCARCE path

> **`[S-01 in a few words]`: `[pay rate]` an hour. `[vehicle]`. `[tools]`. `[hours]`. Start `[date]`.**
>
> **The deal.** `[rate]` an hour, `[engagement type]`, `[days and times]`, starting from `[start point]`. `[Minimum weekly hours]`. Paid `[pay day]` with superannuation. Next step: `[next ladder step and when]`.
>
> **We supply.** `[vehicle, tools, phone, uniform]`.
>
> **The work.** `[S-01]`. `[F-05 lines 1.4 to 1.7 in plain sentences.]`
>
> **You hold.** `[F-05 lines 1.11 and 1.12]`. We check it on the public register.
>
> **How it works.** One conversation, within `[PS-07]` of you getting in touch. Ask us anything first. Then a paid first day.
>
> **Contact.** `[name and number]`. Call or text any time. Tell us if you need a different way to do this.

---

## SC-02 First call script

| | |
|---|---|
| **ID and name** | SC-02 First call script |
| **Who fills it in** | The owner fills the slots once per role. The caller reads it word for word to every candidate and ticks the answers. |
| **When** | H-03. On the SCARCE path it runs together with H-02 and H-04 in one conversation, and you answer the candidate's questions first. |
| **What it feeds** | F-07 candidate table. The H-04 interview slot. |

Candidate ID: ____ Date: ____ Caller: ____

> **NEVER ASK. NEVER WRITE DOWN.**
>
> Age or date of birth. Health, illness, injuries, medication or past compensation claims. Disability. Pregnancy or plans for children. Marriage, partner, children or who looks after them. Carer duties. Religion or religious days. Where they or their family come from. First language or accent. Visa type (ask only the right-to-work question below). Sex, gender identity or sexuality. Union membership. Political views. Criminal record (that is handled only at H-05, under P-04, and only where the role switches it on). Spent convictions, ever. Why they cannot work a shift. Whether they own a car (ask the transport task instead).
>
> Local list from `[J-11: ____]`. Add anything on it that is not above: ____
>
> If the candidate tells you any of this without being asked: do not write it down, do not ask more, and go on to the next question.
>
> Ask about the job's tasks and the job's times. Nothing else.

### Part 1. Open

"Hello, this is ____ from ____. You applied for the `[role]` job. Is now a good time for a short call? I ask everyone the same questions. Tell us if you need a different way to do this: a different time, a text, an interpreter."

### Part 2. The deal, before any question

"First, the deal, so you can decide if it suits you."

- "The pay is `[rate]` an hour, as a `[engagement type]` employee, paid `[pay day]` through payroll with superannuation."
- "The hours are `[days and times]`. `[Minimum weekly hours: ____ / There is no minimum.]`"
- "Your day starts at `[start point]` at `[start time]`."
- "We supply `[kit, uniform, vehicle or allowance]`. You pay for nothing, including checks."
- "You are paid for travel between jobs."
- `[If S-04 includes SEASONAL]` "In the low season the hours drop to `[low-season hours]`."
- "After `[PS-14]` the pay goes to `[next ladder step]`."
- "The next steps are a set of questions, then a paid trial of `[length]`."

"Does that sound like something you want to go on with?" `[ ]` Yes `[ ]` No: thank them, log WITHDREW.

### Part 3. Availability (the same words for everyone)

| # | Say | Answer |
|---|---|---|
| 3.1 | "Do you have the right to work in this country? We check this the same way for everyone before the trial." | `[ ]` Yes `[ ]` No |
| 3.2 | "The shifts are `[F-05 line 1.2]`. Can you work all of them?" | `[ ]` Yes `[ ]` Not these: ____ |
| 3.3 | "The roster up to `[date]` includes these dated weeks: `[dates, including holiday periods]`. Are there any shifts on it you cannot work?" | `[ ]` None `[ ]` These: ____ |
| 3.4 | "The day starts at `[start point]` at `[start time]`. `[Each next job is ____ away, with ____ between.]` Can you get there by then, with the kit, each rostered day? Any reliable way is fine." | `[ ]` Yes `[ ]` No |
| 3.5 | `[Only if the role drives a business vehicle]` "The role drives our vehicle. Do you hold a current licence of class `[J-22]`?" | `[ ]` Yes `[ ]` No |
| 3.6 | `[Only if F-05 lists a credential]` "The law requires `[credential]` for this work. Do you hold it? What is the number, so we can check the public register?" | `[ ]` Yes, number ____ `[ ]` No |
| 3.7 | `[Only if F-05 lists a clearance]` "The law requires `[clearance]` for this work. Do you hold it, or have you lodged an application?" | `[ ]` Holds `[ ]` Lodged `[ ]` Neither |

Do not ask why a shift cannot be worked. Write the shifts only.

### Part 4. Physical capacity (the same words for everyone)

"Now I will read out the physical parts of the job. For each one I ask the same thing. You do not need to tell me anything about your health."

Ask once for each physical task on F-05 lines 1.4 to 1.7:

"The role includes `[task, exactly as written on F-05]`. Can you do this, with or without an adjustment?"

| F-05 line | Task | Answer | If "with an adjustment": what adjustment? |
|---|---|---|---|
| 1.4 | ____ | `[ ]` Yes `[ ]` Yes, with an adjustment `[ ]` No | ____ |
| 1.5 | ____ | `[ ]` Yes `[ ]` Yes, with an adjustment `[ ]` No | ____ |
| 1.6 | ____ | `[ ]` Yes `[ ]` Yes, with an adjustment `[ ]` No | ____ |
| 1.7 | ____ | `[ ]` Yes `[ ]` Yes, with an adjustment `[ ]` No | ____ |

Then the language tasks, asked the same way: "The role includes `[F-05 lines 1.8 to 1.10]`. Can you do this, with or without an adjustment?" `[ ]` Yes `[ ]` Yes, with an adjustment: ____ `[ ]` No

If the answer is "with an adjustment": ask only "What would you need?" Write the adjustment, not the reason. Say: "Thank you. I will work out whether we can do that and tell you within `[PS-05]`." Can we make it? `[ ]` Yes `[ ]` No: only because the task cannot be done safely even with a reasonable adjustment. Why: ____

### Part 5. Three facts for our records

"Three quick things for our records. They do not decide anything."

- "How many hours a week would you like?" ____
- "About how long would it take you to get to `[start point]`?" ____ minutes
- "Do you have other paid work at the moment? I ask only so we can plan rosters around it." `[ ]` Yes `[ ]` No

### Part 6. Your questions, and the next step

"What would you like to ask me?" Notes: ____

**Pass rule.** `[ ]` Can work the listed shifts. `[ ]` Yes, or yes with an adjustment we can make, to every inherent requirement.

If through, say: "You are through to the next step. It is `[number of questions]` questions, by phone, video or in person. You choose. These are the times: `[slots, including one outside working hours]`. Which suits you? You have `[PS-06]` to pick. I will send one reminder."

Slot picked: ____ How: `[ ]` phone `[ ]` video `[ ]` in person

If not through, use the SC-03 message for H-03 and name the requirement.

---

## SC-03 Outcome messages

| | |
|---|---|
| **ID and name** | SC-03 Outcome messages |
| **Who fills it in** | The owner, or whoever runs hiring. Fill the slots and send. |
| **When** | After every step, H-02 to H-08, for every candidate (H-00.7) |
| **What it feeds** | The result and date columns on the F-07 candidate table |

**Rules.** Every candidate gets an outcome for every step. Send it inside the time shown. Name the requirement or the step, never the person's qualities. Never give a reason that is not the real one. Use the channel the candidate used. Keep the door open where it is truly open.

| Step | Outcome | Send within | Message |
|---|---|---|---|
| H-02 | Through | `[PS-05: ____]` | "Hi `[name]`, thanks for applying for `[role]`. You meet what the job needs. The next step is a short phone call. When suits you: `[times]`? Tell us if you need a different way to do this. `[sender]`" |
| H-02 | Not through | `[PS-05]` | "Hi `[name]`, thank you for applying for `[role]`. This job needs `[the F-05 requirement, as a task]`, and from your application that does not fit right now. If I have that wrong, or it changes, please tell me and I will look again. `[sender]`" |
| H-03 | Through, slot to pick | On the call | "Hi `[name]`, good to talk today. Your next step is `[number]` questions. Times: `[slots]`. Please pick one by `[date and time, PS-06]`. Phone, video or in person: your choice. `[sender]`" |
| H-03 | Reminder (once only) | Before `[PS-06: ____]` runs out | "Hi `[name]`, a reminder to pick a time for your questions: `[slots]`. If none suit, tell me what would. `[sender]`" |
| H-03 | No slot picked | When `[PS-06]` has passed | "Hi `[name]`, I have not heard back, so I have closed your application for now. If you still want the job, reply and we will pick up where we stopped. `[sender]`" |
| H-03 | Adjustment answer | `[PS-05]` | "Hi `[name]`, you asked for `[adjustment]`. Yes, we can do that. Your next step is `[slots]`." Or: "We looked at `[adjustment]` for `[task]`. We cannot make that task safe that way, and the job cannot be done without it. I am sorry. Here is why: `[reason]`. If there is another way you could do it, tell me." |
| H-03 | Not through | `[PS-05]` | "Hi `[name]`, thanks for your time on the phone. The job needs `[the shifts / the transport task / the credential]`, and that does not fit at the moment. If that changes, please contact me. `[sender]`" |
| H-04 | Passed, place open | `[PS-05]` | "Hi `[name]`, you passed the interview. I am sending you a written offer of a paid trial today. Please read it, ask me anything, and sign it. `[sender]`" |
| H-04 | Passed, no place yet | `[PS-05]` | "Hi `[name]`, you passed the interview. We have `[number]` places and you are next in line at number `[rank]`. We would like to keep you on our list until `[date, PS-44]`. We may offer relief shifts at `[rate]` an hour. I will contact you again on `[date]`. Tell me if you would like to come off the list. `[sender]`" |
| H-04 | Below the mark | `[PS-05]` | "Hi `[name]`, thank you for doing the interview. We score every person on the same questions, and this time your score was below our pass mark. I cannot offer you the trial. You are welcome to apply again after `[date]`. Thank you for your time. `[sender]`" |
| H-05 | Offer sent | Within `[PS-05]` of the interview | "Hi `[name]`, your written offer is attached. It covers the paid trial, the pay, the hours and what we promise you. We pay for all checks. Before the trial we need: `[list from F-10 Part A]`. I can go through it with you by phone. `[sender]`" |
| H-05 | A check shows a finding | The day you receive it | "Hi `[name]`, your check came back with something on it. This does not decide anything. I would like to hear from you first. Can we talk `[times]`? You can bring a support person. `[sender]`" |
| H-05 | After the finding is assessed | `[PS-05]` after you talk | "Hi `[name]`, thank you for talking with me. I have looked at it against our written rule. It is not a bar to this job. We go ahead." Or: "It bears directly on `[role feature]`, which this job cannot be done without. I cannot offer you this role. My reasons are: `[reasons]`. If we have a role without that feature, I will tell you." |
| H-05 | A mandatory clearance or credential cannot be verified | `[PS-05]` | "Hi `[name]`, I could not verify your `[clearance / credential]` at its source. The law does not let anyone do this work without it, so I cannot go ahead. If you get it, or I have the number wrong, tell me and we start again from here. `[sender]`" |
| H-06 | Trial booked | With the offer | "Hi `[name]`, your paid trial is `[date]`, `[start time]`, at `[start point]`. Bring `[items]`. It runs `[length]`. Attached: what we score, and the short list of things that end a trial. You are paid by `[date, PS-11]` whatever the result. `[sender]`" |
| H-06 | Passed | The same day | "Hi `[name]`, you passed the trial. Well done. Your first shift is `[date, time, start point]`. `[Named person]` is your person to ask. Your trial pay arrives by `[date]` with a payslip. `[sender]`" |
| H-06 | Not passed | The same day | "Hi `[name]`, thank you for today. We score every trial the same way, and your score was below our pass mark, mainly on `[area]`. I cannot offer you the job. You will be paid for the trial by `[date, PS-11]` with a payslip. Thank you for giving it a go. `[sender]`" |
| H-06 | Automatic fail | The same day, after asking why | "Hi `[name]`, the trial ended today because of `[the item on the list you were given]`. I asked you what happened and you told me `[their answer]`. I cannot offer you the job. You will be paid for the time you were there by `[date, PS-11]`. `[sender]`" |
| H-06 | Candidate withdrew | The same day | "Hi `[name]`, thanks for telling me the job is not for you. That is a fair call and I am glad you saw it first. Your trial pay arrives by `[date, PS-11]`. All the best. `[sender]`" |
| H-07 | Proving period starts | Before the first rostered shift | "Hi `[name]`, welcome. For the first `[PS-12: ____]` you work with `[buddy or lead]`. No keys or solo jobs until your checks are back: that is the same for everyone. We check in on `[dates, PS-15]`. Ask `[named person]` anything on `[number]`. `[sender]`" |
| H-07 | Extended | The day you decide | "Hi `[name]`, your supervised period now runs to `[date]`. The reason is `[days away with notice / history confirmation not yet complete]`. It is not a mark against you. `[sender]`" |
| H-07 | Concern raised | The same day | "Hi `[name]`, I need to talk with you about `[what happened, date]`. I want to hear your side before I decide anything. Can we meet `[time]`? You can bring a support person. `[sender]`" |
| H-07 | Ended early | Only after the worker has responded, the ending checklist is done and advice is taken (O-07) | "Hi `[name]`, thank you for meeting with me. As we discussed, your work with us ends on `[date]` because `[reason]`. Your final pay, with `[notice or pay in place of notice]`, arrives on `[date]`. Please return `[items]`. A letter with this in writing is attached. `[sender]`" |
| H-08 | Kept on | On the day, `[PS-14: ____]` | "Hi `[name]`, today is your confirmation day and you are kept on. Thank you for your work. From `[date]` you get `[the next pay step / an hours guarantee of ____ / an offer of permanent hours]`. The letter is attached. `[sender]`" |
| H-08 | Not kept on | Only after the worker has responded, the ending checklist is done and advice is taken (O-07) | Use the H-07 "Ended early" message. |

---

## SC-04 Adviser questions

| | |
|---|---|
| **ID and name** | SC-04 Adviser questions |
| **Who fills it in** | The owner. Copy the question, fill the slots, send it, file the written answer. |
| **When** | Stages A to C: whenever an F-01 field says UNKNOWN, an F-03 row is open, or a Notice point has not been answered |
| **What it feeds** | F-01, F-03, F-04, F-06, and the wording of F-12, P-02 and P-04 |

**Opening line for every question.** "I am starting a business that provides `[S-01]` to `[S-03]` clients in `[S-02]`. The business is a `[structure]`. I will not do the field work myself. Please answer in writing."

### Part 1. Notice points

| # | Ask this | Ask whom | Answer goes on |
|---|---|---|---|
| 1 | "Which workplace law system covers this business, given its structure and place?" | Employment lawyer or the workplace regulator | F-03 row A-02.1 |
| 2 | "For a worker who `[S-01]`, which industrial instrument and which classification apply? I found `[candidates]`. If none applies, please confirm that in writing." | Workplace regulator in writing, or employment lawyer | F-01 S-20 |
| 3 | "I plan to engage `[supplier]` as a subcontractor business. My dated assessment and evidence are attached (F-06 Part B). Is this a genuine contracting arrangement? What should I change before the first job?" | Employment lawyer | F-06 |
| 4 | "Does the business, a named qualified person, or each worker need a licence, registration or clearance to do `[S-01]` here? Can an owner who does not practise hold it?" | The licensing regulator, or a lawyer | F-03 rows A-02.2 to A-02.4; F-01 S-07, S-08, S-09 |
| 5 | Send F-04. | Insurance broker, in writing | F-04; F-01 S-11 |
| 6 | "What must I register for and report: pay, superannuation, payroll tax including grouping with my other businesses, and contractor payments?" | Registered tax or BAS agent | F-03 row A-02.8; F-06 Part B |
| 7 | "My written offer is attached (F-12). Please check it against the law and the instrument. In particular: any set-off, any pay above the minimum, any restraint, and the tracking line." | Employment lawyer | F-12 |
| 8 | "My client terms are attached (P-02). Please check the tell-us window, the cancellation fee, and how I ask for reviews." | Lawyer familiar with consumer law | P-02 |
| 9 | "This role has these features: `[S-09, S-10, S-15 values]`. My criminal record rule is attached (P-04). May I ask for a check here? Is the rule lawful? How must I store results? May I use a functional assessment after the offer, and with what wording?" | Employment or privacy lawyer | P-04; F-09 |
| 10 | "I am thinking about ending `[a worker's]` work. The facts and my ending checklist are attached. What process and notice apply, and is any protected reason in play?" | Employment lawyer or the workplace regulator | Ending checklist (backlog F-28) |
| 11 | "Workers in this role have `[S-09 level]` contact with `[groups]`. What must I report, to whom, and how fast, if someone is harmed or an allegation is made?" | The relevant regulator, or a lawyer | P-03; backlog P-13 |

### Part 2. Open A-02 rows

| Row | Ask this | Ask whom |
|---|---|---|
| A-02.1 | Notice point 1 above. | |
| A-02.2 to A-02.4 | Notice point 4 above. Add: "What scope and job-value ceiling applies? What happens if the named qualified person leaves, and how long do I have to replace them?" | Licensing regulator, or a lawyer |
| A-02.5 | "My workers will `[be directed by the client on site / work at this kind of site]`. Do I need a labour hire licence?" | The labour hire regulator, or a lawyer |
| A-02.6 | "For `[S-01]` at `[kind of site]`, which rules apply to discharge, waste, noise, animals, parking and permits? Do I need a permit?" | The local council and the environmental regulator |
| A-02.7 | Send F-04. | Insurance broker |
| A-02.8 | "What do I need in place before I pay one person for one hour: payroll reporting, tax registrations, superannuation, workers compensation?" | Registered tax or BAS agent; the workers compensation insurer or agency |
| A-02.9 | "For `[S-01]` sold to `[S-03]` clients, which contract rules apply: written contracts, deposits, cooling-off, statutory warranties?" | Lawyer familiar with consumer law |

### Part 3. UNKNOWN fields on F-01

| Field | Ask this | Ask whom |
|---|---|---|
| S-03 | "Who sets the price and the rules for this work, and who directs the worker on site?" | Two clients of this kind; the funder or head contractor, if any |
| S-04 | "How do clients book this: the same slot each week, by appointment, or urgently?" | Two practitioners; two clients |
| S-05 | "How long does a typical job take, how many fit in a day, and where does your day start?" | Two practitioners |
| S-06 | "Can one person do this job safely and lawfully? If not, how many, and which role must be there?" | A practitioner; the safety regulator's guidance for the S-14 hazards |
| S-07 | Notice point 4. | Licensing regulator, or a lawyer |
| S-08 | "How long before a new person does a full job alone to standard? Does the law require a credential, and are there grades?" | A practitioner; the licensing regulator |
| S-09 | "Will workers be around children, aged people or people with disability? Does that need a clearance here, even if contact is only incidental?" | The clearance agency (J-05) |
| S-10 | "Do workers go inside? Is the client usually there? Do workers hold keys or codes, or take charge of anything?" | Two practitioners; two clients |
| S-11 | Send F-04. | Insurance broker |
| S-12 | "What is the worst thing that has gone wrong on a job like this, and could it be put right?" | A practitioner; the insurance broker |
| S-13 | "Can the client tell at once if the job is right? Can a fault stay hidden? Does anyone audit it?" | A practitioner |
| S-14 | "What are the three most common ways people get hurt doing this?" | A practitioner; the safety regulator's guidance |
| S-15 | "Does the worker set or change the price, take payment, or control parts, stock, fuel or disposal?" | Two practitioners |
| S-16 | Count competing ads this week. Ask: "How long did it take you to find your last job?" | Two practitioners |
| S-17 | "Do the good people in this role work for wages, or run their own insured business with several clients?" | Two practitioners |
| S-18 | "What does the worker drive or operate? Does it need more than an ordinary licence? Is the load regulated?" | A practitioner; the transport regulator (J-22) |
| S-19 | "If a different worker came next time, would you mind?" | Two clients or likely clients |
| S-20 | Notice point 2. | Workplace regulator in writing |
| S-21 | "Can I tell a good job from a bad one by looking? If not, who will?" | Yourself, honestly. If the answer is no and nobody else can: NOBODY, and go to L-0 step 3. |

---

## P-01 Attendance and call-out policy

| | |
|---|---|
| **ID and name** | P-01 Attendance and call-out policy |
| **Who fills it in** | The owner fills the blanks. It is written to the worker. |
| **When** | Written before the first worker starts (O-04). Given at H-05 with the offer. Used at O-04, O-05 and O-01.5. |
| **What it feeds** | F-10 item A15. The F-07 shift table. The cover routine (O-06). |

> ### If you cannot come to work, or will be late
>
> **1. Call us. Call as early as you can.**
>
> - Call: ____ (name) on ____ (the on-call number). If nobody answers, call ____ (second name and number).
> - Call by: ____ before your start time. If something happens later than that, call the moment you know.
> - A call is best. If you cannot call, send a text to the same number.
> - Tell us which shift, and when you think you will be back. You do not have to tell us why.
>
> **2. What we do**
>
> - We say thank you. We do not ask for the reason.
> - We find cover. That is our job, not yours.
> - We write down the shift as "away with notice".
>
> **3. What never counts against you**
>
> - Being away when you told us first, for any reason.
> - Being away or late for a protected reason, even if you could not tell us first. Protected reasons include: you are sick or hurt; you are caring for a family or household member; family violence; pregnancy or parental leave; jury or emergency service; leave the law gives you; stopping unsafe work.
> - Your vehicle breaking down, if you call before the start.
> - Stopping a job because it is unsafe.
> - If you are casual: saying no to a shift.
> - Not answering a roster message outside working hours.
>
> **4. What does count**
>
> Only this: being away or late **without telling us** and **without a protected reason**.
>
> If that happens, we phone you. We ask why and write down what you say before we decide anything. Then:
>
> 1. First time: we talk about it and write down what was said.
> 2. Again: a written warning. You can answer first.
> 3. Again after a warning: we decide whether your work continues. You can answer first, and you can bring a support person.
>
> There is no points system. We never cut your shifts as a penalty. We never take money from your pay.
>
> If you are away often, we talk with you face to face. We do not do it by message. We ask for evidence only where the law lets us.
>
> **5. If we change or cancel a shift**
>
> - We give you ____ (`[PS-16]`) notice of any roster change we make.
> - If we or a client cancel later than that, you are paid ____ (`[DV-05]` or better).
> - Roster messages are sent in working hours.
>
> **6. Stop rule for weather and heat** (only where O-01.5 applies)
>
> - Who decides to stop: ____
> - The decision is made by: ____ (`[PS-37]`) before the first start. You get a message either way.
> - We stop when: ____ (the conditions, from the HC entry).
> - What you are paid for a stopped day: ____ (`[DV-05]`).
> - The catch-up day is: ____
> - If the weather turns during a shift and it is unsafe, stop and call the on-call number. You are paid for the shift.

---

## P-02 Client terms and client promise

| | |
|---|---|
| **ID and name** | P-02 Client terms and client promise |
| **Who fills it in** | The owner fills the blanks and deletes the lines whose condition is not true. A lawyer familiar with consumer law checks it before first use (Notice, point 8). It is written to the client. |
| **When** | Stage E. Goes on the quote and the booking page before the first client is booked. |
| **What it feeds** | Every booking. C-01 to C-09. X-14, X-15, R-05, R-09. |

**Which lines to keep.** Keep sections 1, 2, 3, 5, 6 and 8 for every client. Keep section 4 where S-10 is not NO_ENTRY or S-11 is not NONE. Keep section 7 where S-03 includes HOUSEHOLD. Keep section 9 where S-03 includes BUSINESS or FUNDED.

> ### What you can expect from us
>
> **1. Who comes (C-01).** We tell you the name of your worker before they arrive. Their identity and their right to do this work are verified. `[Where S-19 is not ONE_OFF:]` You get the same person each time, and we tell you the name of your back-up person. If we ever need to send someone else, we tell you beforehand.
>
> **2. When (C-02).** Your worker arrives between ____ and ____. If we are going to miss that, we message you before the window ends. If we miss it without telling you, you get: ____
>
> **3. The standard (C-03).** Your quote lists what is included. If anything on it is missed or not right, tell us within ____ (`[PS-32]`) and we come back free of charge. For a small miss you can choose a credit instead. Your rights under consumer law are not limited by this.
>
> **4. Your property and access (C-04).** If we damage something, we pay for it. Small damage, up to ____ (`[PS-33]`), is fixed within ____ (`[PS-46]`) without argument. For access you choose: you are home; you give us your own lockbox or code; or we hold a registered key. Keys are numbered, never labelled with your address, and held by ____. Codes are kept only in our job system. `[ ]` You agree that we may take photos of the work for our job record. We do not photograph people, documents or private rooms. We keep photos for ____ and then delete them. You can say no to photos.
>
> **5. Contact (C-05).** A person answers on ____ between ____ and ____. A complaint gets a reply within ____ (`[PS-46]`).
>
> **6. Price (C-06).** Your price is fixed before work starts`[, or set by our published rate card at ____]`. If anything needs to change on site, you accept the new price in writing before work continues. Payment is by ____ on completion. If you cancel less than ____ (`[PS-35]`) before the job, the fee is ____. It is never more than what the cancellation costs us. If nobody is there to let us in, we wait ____ (`[PS-36]`), try to reach you, and then the late-cancellation fee applies.
>
> **7. Feedback (C-07).** We ask how we went at these times only: ____ (`[PS-29]`). You can turn these messages off at any time. `[If a reward is offered:]` We offer ____ for leaving a review. You get it whatever the review says.
>
> **8. Our workers (C-08).** Our workers are employed or properly contracted, insured, and paid correctly. They are paid when you cancel late. We match workers to jobs on skill and availability. We refuse any request based on who a worker is: their origin, sex, age or accent. If a job is unsafe, your worker may stop and leave. We end service for clients who abuse or harass our staff. Please book all extra work through the office, not with your worker.
>
> **9. Business and funded clients (C-09).** We invoice ____ on terms of ____. Certificates of currency are sent on request. Your named contact is ____. Our workers complete your site induction before they start. We hold a review meeting every ____ in place of ratings. Either of us can end the arrangement with ____ notice.

---

## P-03 Safety rules and right to stop

| | |
|---|---|
| **ID and name** | P-03 Safety rules and right to stop |
| **Who fills it in** | The owner, with the person who can judge the work (S-21). Controls are copied from the HC entries for the S-14 codes. It is written to the worker. |
| **When** | Written at Stage B, after F-05. Given at H-05. Walked through at the F-10 induction. Used at R-04, R-05, R-11. |
| **What it feeds** | F-10 items A13, A14, B6 to B9. F-05 part 4. The safety judgement question on F-08. |

**How to fill section 2.** One row for each HC code in S-14. Copy the HC entry's required controls into the columns. Put "what we did to remove it" first: design the hazard out before you ask a worker to manage it. If S-14 includes OTHER, a person who can judge the work writes that row as a written assessment and signs it here: ____

> ### Staying safe at work
>
> **1. Your right to stop**
>
> - If work is unsafe, **stop**.
> - If a place or a person feels unsafe, **leave**.
> - Then call ____ (the on-call number). A person answers within ____ (`[PS-34]`).
> - You are paid for the shift.
> - Stopping is never held against you. You will never be sent back alone if you do not want to go.
>
> **2. The main hazards in this job**
>
> | Hazard | What we did to remove or reduce it | What you always do | What you never do |
> |---|---|---|---|
> | ____ (HC code and plain name) | ____ | ____ | ____ |
> | ____ | ____ | ____ | ____ |
> | ____ | ____ | ____ | ____ |
>
> You are shown each piece of equipment and each substance, and signed off, before you use it. Until you are signed off, do not use it.
>
> **3. Work we do not do**
>
> ____ (copy F-05 part 6). If a client asks, say: "We do not do that. The office can tell you who does."
>
> **4. If you find a hazard nobody told you about**
>
> Stop. Take a photo if it is safe. Call the on-call number. You are paid. We re-quote the job or decline it.
>
> **5. If you are hurt**
>
> Stop work. Get first aid. Call the on-call number, or emergency services first if it is serious. We record it the same day and tell our insurer. You are covered by workers compensation from your first paid minute. We will call or visit you that evening.
>
> **6. If a client or anyone on site is rude, abusive or harasses you**
>
> Leave. Call the on-call number. You are paid for the shift. We call the client that day. Rudeness gets one warning. Harassment or danger gets none: we stop working for that client.
>
> **7. Working alone** (only where O-08.6 applies)
>
> - Before a first visit to a new site, we do a risk check and tell you what we found.
> - Check in when you arrive: ____ (how). Check out when you leave: ____
> - If you do not check out by ____, we call you, then ____.
> - One-touch alert to the on-call person: ____ (how).
>
> **8. Rules about the environment and the neighbourhood** (only where A-02.6 found a rule)
>
> | Rule | What you always do | What you carry or record |
> |---|---|---|
> | ____ | ____ | ____ |
>
> If something spills, leaks or goes where it should not: stop, contain it if it is safe, and call the on-call number. The business carries any penalty. You do not.
>
> **9. Tell us**
>
> If a job is unsafe or does not have enough time to do safely, tell ____. You get an answer within ____ (`[PS-15]` reply time).

---

## P-04 Criminal record relevance rule

| | |
|---|---|
| **ID and name** | P-04 Criminal record relevance rule |
| **Who fills it in** | The owner writes it for the role, before any candidate is seen. An employment or privacy lawyer checks it (Notice, point 9). It is written to the candidate. |
| **When** | H-05.14. Essential only when F-01 Part 5 ticks the criminal history check (H-05.13). Read J-11 first: in some places asking at all is restricted. |
| **What it feeds** | F-09 consent A4 and Part C. The H-05 outcome messages on SC-03. |

**How to fill the table.** Write one row for each role feature that switched the check on. Use only the features in the left column that are true for this role. In the second column, name the kind of finding that bears directly on that feature and no wider. In the third, write how recent a finding must be to matter, as agreed with your lawyer. In the fourth, write the reason in one sentence that starts "Because this role". If you cannot write that sentence, delete the row.

> ### Our rule about criminal history checks for the `[role]` role
>
> **Why we ask.** We ask for a criminal history check only for roles where it is relevant. This role has these features: ____ (from the table). We do not ask for roles without them.
>
> **What matters for this role, and why**
>
> | Role feature | Kind of finding that matters | How recent | Why it matters |
> |---|---|---|---|
> | Goes into homes or premises with nobody there (ENTRY_UNOBSERVED) | ____ | ____ | Because this role ____ |
> | Holds keys, cards or codes (HOLDS_ACCESS) | ____ | ____ | Because this role ____ |
> | Takes charge of a client's vehicle, goods or animal (CUSTODY) | ____ | ____ | Because this role ____ |
> | Takes payment (TAKES_PAYMENT) | ____ | ____ | Because this role ____ |
> | Controls parts, stock, fuel or fees (CONTROLS_VALUE) | ____ | ____ | Because this role ____ |
> | May be around vulnerable people, with no clearance required (S-09 INCIDENTAL) | ____ | ____ | Because this role ____ |
>
> **What does not matter**
>
> - Anything that is not in the table above.
> - Anything older than the time shown.
> - Spent convictions. We never ask about them. You do not have to tell us about them.
>
> **How it works**
>
> 1. You read this rule before you agree to the check. You can say no. Without the check we cannot offer this role, but we will tell you if we have a role that does not need it.
> 2. You give your consent for this one check only. We pay for it.
> 3. If the check shows nothing in the table, that is the end of it.
> 4. If it shows something in the table, it is **not** an automatic no. We ask to talk with you first. We look at what it was, how long ago, and what you have done since. You can bring a support person.
> 5. We tell you our decision and our reasons in writing.
> 6. Where we can, we offer the job with a change that removes the concern, such as paired work or no key holding.
>
> **What we keep**
>
> We look at your identity documents. We do not copy them. We write down that the check was seen, the date and the result. We destroy the certificate as the check provider and the law require (`[J-18: ____]`). Only ____ (name or role) sees the result.
>
> Rule written by: ____ Date: ____ Checked by (lawyer): ____ Date: ____

---

## Backlog

Not written out in this file. Each becomes essential at the trigger shown. Copied from the core.

| ID | Name | Becomes essential when |
|---|---|---|
| F-20 | Run sheet with cover | Second worker starts |
| F-21 | Incident and allegation record | First worker starts, if S-12 includes HARM_TO_PERSON; otherwise second worker |
| F-22 | Complaint and re-do record | First recurring client |
| F-23 | Warning record | First warning |
| F-24 | Access register | S-10 includes HOLDS_ACCESS or CUSTODY |
| F-25 | Vehicle and equipment register | S-18 is not NONE |
| F-26 | Inspection and audit form | First inspection by anyone but the owner |
| F-27 | Warranty and call-back register | S-13 includes CLIENT_LATER or QUALIFIED_ONLY |
| F-28 | Ending checklist and exit record | Before any ending |
| F-29 | Monthly review sheet | End of the first month |
| SC-10 | Absence morning script | Second worker starts |
| SC-11 | Check-in questions | First worker's day 1 |
| SC-12 | Complaint and allegation replies | First client |
| SC-13 | Rating and review requests | S-03 includes HOUSEHOLD |
| SC-14 | Referral ask | Second hire |
| SC-15 | Bench keep-warm message | First passed candidate not hired |
| SC-16 | Stop-work and weather messages | S-04 includes WEATHER_STOPPED |
| SC-17 | Notice to a client of a trial worker | First LIVE trial |
| SC-18 | Lateness and warning conversation | First warning |
| SC-19 | Exit conversation | First exit |
| P-10 | Monitoring notice | Before any tracking starts (O-10.2) |
| P-11 | Conduct on site | Second worker starts |
| P-12 | Vehicle and equipment use | S-18 is not NONE |
| P-13 | Safeguarding policy | S-09 is not NONE: essential before the first worker |
| P-14 | Information handling | S-10 includes HOLDS_ACCESS, or S-09 is not NONE |
| P-15 | Published pay ladder | First hire, if not already inside F-12 |

---

## Questions back to the core

Each is a place where the core was ambiguous or contradicted itself about what a form must contain. The reading taken here was the lawful one first and the simpler one second.

1. **Interview question count.** PS-08 allows one extra question. H-04.1 and the SCARCE column of the variants table call for a task question and a safety judgement question. Reading taken: F-08 carries both as Q6 and Q7, and the PS-09 average handles any count. PS-08 needs rewording.
2. **Role card contents.** Stage B says the role card holds five things. Pack contents adds scope by grade. H-02 calls right to work an inherent requirement, but the Stage B list omits it. Reading taken: six parts, with right to work as line 1.1.
3. **Owner scoring the trial.** H-06.11 limits an OWNER judge to yes-or-no items and conduct, yet PS-10 needs all six areas scored. Reading taken: the owner scores quality from the done-list count and pace from the clock, both without judgement.
4. **Trial and proving-period endings.** O-07.1 requires F-28 before any ending and H-07 cites it, but F-28 is backlog and SC-18 and F-23 are too. The core does not say whether a failed paid trial is an "ending", what engagement type the trial shift is, or how PS-12 relates to the minimum employment period in DV-11. Reading taken: a failed trial needs only the same-day outcome and pay; any H-07 or H-08 ending waits for F-28 and advice.
5. **F-12 depends on backlog items.** W-06 points to P-10 and W-08 to P-15. W-09 asks for "the exact conduct" but no core rule lists it in one place. Reading taken: the ladder and a tracking line sit inside F-12, and the conduct list was assembled from O-05.2, H-06.10, R-14 and X-10. The core should own that list.
6. **F-04 inputs.** The core says F-04 is generated from S-10, S-11, S-12, S-14 and S-18, but S-11 is filled from the broker's answer. R-03, R-06, R-08 and E-03 also need questions driven by S-09, S-15, S-17 and S-03. Reading taken: those were added, and S-11 stays UNKNOWN until the reply.
7. **Phone-use automatic fail.** H-06.10 fails personal phone use "other than an emergency". A call about a dependant is tied to a protected reason. Reading taken: such a call is an emergency, and the scorer asks why before ticking any automatic fail.
8. **Blanks with no setting.** No PS or DV exists for: how long before the start a worker must call in (P-01); what the client gets for a missed arrival window (C-02); how long photos are kept (C-04); the cancellation fee amount (C-06); how recent a finding must be (P-04); when a declined candidate may re-apply. Each is a blank for the owner. The core should say which need a PS row.
9. **Log fields with no step.** The F-07 candidate table wants travel minutes, hours wanted and other current job, but no hiring step asks for them. Reading taken: SC-02 asks them after the pass questions, marked "not used to select". The core should confirm they stay out of selection.
10. **Smaller gaps.** H-03 gives no time for telling a candidate the outcome (PS-05 used). S-09 gives one level but several groups (highest level used). SEASONAL and WEATHER_STOPPED are treated as add-on flags to S-04. P-01 must hold the stop rule although its messages (SC-16) are backlog. P-03 and S-14 cannot be completed until the HC list exists in 03 Reference tables.
