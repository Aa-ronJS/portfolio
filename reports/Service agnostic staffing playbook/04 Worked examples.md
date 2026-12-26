# Service-agnostic staffing playbook: 04 Worked examples

Eight services run through 01 Core playbook, one after another, by following its rules as written. The purpose is two things at once: to give a buyer filled examples to learn from, and to test the claim that the core is agnostic. Every place the core was silent, unclear, contradictory or gave a wrong result is recorded as a defect (D-01 to D-50) in the last section.

## How these examples were made

- **Only the core was used.** Where the core has a hole, the hole is recorded. It was not filled from outside knowledge.
- **Files 02 and 03 were not in the folder when this run started (26 December 2026).** They arrived while it was under way. The examples were derived from the core alone. No J sheet, DV row, form or script was opened, so each lookup is shown as "pending" and S-02 reads "one State, J sheet pending". After the run, the HC table in file 03 was read once, only to put codes on the S-14 rows. What that late read changes is set out in the note below and in defect D-01.
- **Late note on the HC table.** The outputs below were derived before the HC codes were known. Three things would move on a re-run. First, HC-16 (roof and floor spaces) requires a second person, so pest control would roster two under O-08.3 for those jobs, or leave them out on F-05. Second, HC-20 (harm to a person in the worker's care) was not among the three hazards chosen for tutoring or care; if listed, it requires a second person until an observable setting is arranged. Third, nearly every HC entry names a task an untested person may not do, so H-06.4 (STAGED) may match in services 2, 5 and 6 as well, where this file shows LIVE.
- **UNKNOWN is used the way a real owner would use it** on the first fill: awards, licences and insurance answers are not known without a lookup. Each UNKNOWN shows the gate it blocks.
- **Where a block would stop the example dead**, the outputs carry on under a stated assumption, marked "ASSUMED". Do not read an assumption as a legal answer.
- **All money figures are ILLUSTRATIVE.** They are round numbers chosen to show the arithmetic. They are not award rates, market prices or funder prices. Real values live in the DV table.
- **Illustrative constants used in every price test:** on-costs of 0.32 on pay for a permanent employee (superannuation, workers compensation, leave and public holiday factor together); own-vehicle allowance of $0.95 a km. Fail line 1.3 (PS-01) and pass line 1.5 (PS-02) are the core's own settings.
- **The owner in every example** is at L-0, has no staff, has never done the work, and trades in one State.

Reading the sheets: the "Why" column is the owner's reason for the value. A value in capitals is one of the core's allowed values.

---

## Service 1. Solo lawn mowing round for households

One field role: the mower operator. The owner quotes from photos in the office, so there is no on-site pricing role (S-R1).

### Service sheet (F-01)

| ID | Value | Why |
|---|---|---|
| S-01 | Mows, edges and blows down household lawns on a fixed round, alone, and takes the clippings away | One sentence, one worker |
| S-02 | One State, J sheet pending | Owner trades in one place |
| S-03 | HOUSEHOLD | Home owners and tenants pay |
| S-04 | FIXED_RECURRING; SEASONAL; WEATHER_STOPPED | Fortnightly round; slow in winter; rain stops it |
| S-05 | 0.9 paid hours a job with travel; 9 jobs a day; 8.0 paid hours; start DEPOT | Ute and trailer are kept at the owner's shed |
| S-06 | SOLO | One person can do it safely |
| S-07 | NONE | Owner knows of no licence. Weed spraying is left out of the service so the question does not arise (A-02.2, F-05 part 5) |
| S-08 | TRAIN_SHORT | A new person can mow alone to standard inside a week (PS-04) |
| S-09 | INCIDENTAL (CHILD, AGED) | People may be in the yard or at the door |
| S-10 | GROUNDS; HOLDS_ACCESS | Works in the yard; holds side-gate keys and codes for clients who are out |
| S-11 | UNKNOWN | Needs the broker's written answer on lawns, garden beds, windows and cars near the work |
| S-12 | FIXABLE; HARM_TO_PERSON | A scalped lawn is fixable. A stone thrown by a trimmer can hit a person |
| S-13 | CLIENT_AT_ONCE | The client sees the lawn the same day |
| S-14 | Powered cutting equipment; heat and sun; lifting and loading. HC-07, HC-09, HC-01 | The three most likely. Lone work and towing a trailer came fourth and fifth |
| S-15 | PRICE_FIXED_BEFORE; CONTROLS_VALUE | Price set at booking. Worker holds a fuel card and pays tip fees for green waste |
| S-16 | PLENTIFUL | ILLUSTRATIVE count: few competing ads, both practitioners asked found work in under a fortnight |
| S-17 | MIXED | Many good operators run their own round; others are employed |
| S-18 | BUSINESS_VEHICLE_OR_PLANT | Business ute, trailer and mowers |
| S-19 | THE_BUSINESS | The client wants the lawn done |
| S-20 | UNKNOWN | Owner cannot name the instrument or classification |
| S-21 | OWNER | A cut lawn, clean edges and a clear path can be judged by looking |

**UNKNOWN and what it blocks**

| Field | Blocks | Question goes to (SC-04) |
|---|---|---|
| S-11 | A-02 (row A-02.7) | Broker, with F-04 |
| S-20 | A-01 second run; H-01 (no ad) | Workplace regulator in writing (Notice point 2, J-02) |

### What the core derives

| Output | Result | Rule |
|---|---|---|
| Price test | ILLUSTRATIVE. Price $60 before GST, 9 jobs, 8.0 paid hours: R = 540 ÷ 8 = $67.50. Pay $32 × 1.32 = $42.24, plus ute, trailer and mowers $9 = C $51.24. Ratio 1.32. **Marginal.** Written plan to reach 1.5 needed. No second person, no floater | A-01, PS-01, PS-02 |
| Permission to trade | A-02.1 pending J-01. A-02.2 none, source still to be saved; spraying listed as excluded work. A-02.3 and A-02.4 not applicable. A-02.5 pending J-06. A-02.6 pending J-13: noise hours, green waste, parking a trailer. A-02.7 open until the broker answers. A-02.8 payroll, registrations and workers compensation to set up. A-02.9 pending J-14. **Hard block stands**: no service ad, no job ad | A-02 |
| Engagement | E-02.1 no. E-02.2 no. E-02.3 is live because S-17 is MIXED: a mowing business with its own staff could pass E-03; a solo operator fails the Entity row. Otherwise E-02.4: a fixed round is **permanent part-time**. Casual only for bench and the spring peak (E-02.6) | E-02, E-03 |
| Hiring path | PLENTIFUL. Referrals (none yet), free channels, then one paid ad. H-02 to H-04 are separate steps. Conduct questions only | H-00.3, variants table |
| Step variants | H-02 knock-outs: right to work, the listed days, reach the depot by start time, a licence of the class in J-22 to drive the ute. Criminal history check is ON (HOLDS_ACCESS, CONTROLS_VALUE), so P-04 is written first. Driving record check where J-22 allows. Clearance: pending J-05 | H-05.13, H-05.14, transport table, R-07b |
| Trial | Until J-05 is read, INCIDENTAL counts as CORE_OBSERVED, so H-06.2 matches first: SIMULATED, then "the client or family meets and accepts the worker", then 10 observed jobs. Once J-05 is read and no clearance is needed: H-06.4 STAGED, because S-12 includes HARM_TO_PERSON. The candidate mows the owner's own lawn on the business's equipment, then does a live job beside the owner. Owner scores yes-or-no items and conduct. The candidate does not drive | H-06.2, H-06.4, H-06.11, H-06.13 |
| Worker deal items that change | W-01: paid from the depot, travel between jobs included. W-02: the round in writing, and the winter hours stated at the first call. W-04: ute, mowers, fuel and protective gear supplied. W-05: the heat and rain stop rule, paid as DV-05 sets | W, O-01.4, O-01.5 |
| Client promise items that change | C-04 ON (gate keys and codes). C-07 ON. C-09 OFF. The weather rule is told at booking | C, O-01.5 |
| Operating rules ON | O-01.1 fixed run. O-01.4 staff to winter. O-01.5 stop rule. O-06.1 cover from the owner. O-06.7 spare mower or hire account. O-08.4 paired with no keys until the criminal history check clears. O-08.5 solo after that. O-08.8 no extra person. O-09.1 and O-09.7. O-11.1, with no ceiling possible at L-1. O-12.4 reconciling fuel and tip dockets | Stage F |
| Operating rules OFF | O-01.2, O-01.3, O-08.1 to O-08.3, O-08.6, O-08.7, O-09.2 to O-09.4, O-09.6, O-11.2, O-11.3, O-12.2, O-12.3. O-12.1 is also off, by its own wording (see findings) | Stage F |
| Risk controls | Always: R-01, R-04, R-05, R-09, R-13. Switched on: R-02, R-03, R-06, R-07b, R-08, R-11, R-14 (client leaves with the worker). Off: R-07a, R-10, R-12 | Stage G |
| Extra pack items | P-04, P-13, P-14, F-24, F-25, P-12, SC-16. F-21 from the first worker | Pack contents |
| Cover | One worker, absence 10 in 100 in the first 90 days: a short day 1 day in 10. That is above PS-19. The only cover is the owner | O-06, PS-19, PS-20 |
| Size ladder | Starts L-0. Cold start row "S-21 is OWNER": the owner does or closely watches the first 20 jobs. Then L-1 | L-0 step 3 |

### What the owner does in the first two weeks

1. Day 1. Write S-01 and S-02 on F-01.
2. Day 1. Rough price test on F-02 with the going local pay rate. Result marginal. Write the plan to reach 1.5 on F-02 (tighter round, price step).
3. Day 1 to 2. Fill the rest of F-01. Mark S-11 and S-20 UNKNOWN.
4. Day 2. Run SC-04. Send the instrument question to the workplace regulator in writing. Send F-04 to a broker.
5. Day 2 to 5. Work down F-03, rows A-02.1 to A-02.9. Save each source. Write "no weed spraying" on F-05 part 5.
6. Day 3. Count competing job ads and ask two practitioners. Record S-16 on F-01.
7. Week 1. Set up payroll, tax registrations and a workers compensation policy. Close A-02.8 on F-03.
8. Week 1. Write P-01 (with the stop rule), P-02, P-03, P-04, P-13 and P-12. Open F-25 for the ute and mowers. Open a hire account for a spare mower (O-06.7).
9. When the regulator answers. Set S-20 to FOUND. Second run on F-02. Only now may a price be printed (A-01.4).
10. Record the engagement decision on F-06.
11. Start the F-07 log.
12. When every A-02 row is closed. Start selling in a small area until 15 hours a week are booked (L-0 step 1, PS-03).
13. Do or watch the first 20 jobs. Time them. Write F-05.
14. End of week 2, realistic position: waiting on the regulator and the broker. SC-01 has not gone out.

### Where the core struggled

- **Stage A opening line, A-01.** The price test needs S-05 and S-18, and A-02 reads S-03, S-07, S-09, S-11 and S-12, but only S-01 and S-02 may be written before Stage A. (D-02)
- **A-01 Step 2.** Fuel, trimmer line, blades and tip fees appear nowhere in C or in the list of what the gap must pay for. (D-09)
- **S-09 note with H-06.2, H-04.3, O-09.5.** "Treat INCIDENTAL as CORE_OBSERVED until J-05 is read" gives a mowing round a simulated trial, a safeguarding interview scenario and family check-ins. H-06.2 also names a lead or bought-in practitioner as scorer, and there is neither. (D-04)
- **O-10.4 against O-08.5 and R-06.** Photos are "off" because S-09 is not NONE, yet leave-as-found photos are compulsory for a solo worker. (D-05)
- **S-12 and R-03.** "Worst credible" has no test. Ticking HARM_TO_PERSON for a thrown stone switches on R-03, whose controls are about abuse: clearances, a safeguarding policy, taking the worker off contact with "that group". (D-30, D-19)
- **S-14.** The field takes three hazards. Lone work came fourth, so O-08.6 (lone-worker routine) stays off for a person who works alone all day. (D-08)
- **E-02.3 with E-02.10.** The decision must be recorded before the ad, but E-02.3 turns on whether "the supplier" passes E-03. No supplier exists yet. (D-38)
- **L-0 step 3.** "Do or closely watch the first 20 jobs yourself." With no worker there is nobody to watch. An owner who does not do field work must do twenty lawns. (D-17)
- **O-06.** The calculation asks for cover the business cannot have at one worker. (D-10)
- **O-12.1.** It applies when S-15 is "PRICE_FIXED_BEFORE only". This sheet also ticks CONTROLS_VALUE, so the rule that workers do not quote or take payment drops out. (D-22)
- **O-08.8 against PS-04.** In the marginal band no second person is allowed beyond O-08.1 to O-08.4, yet TRAIN_SHORT is defined by five supervised jobs. (D-27)
- **H-06.13.** The candidate may not drive on trial, so the owner drives the ute and trailer. (D-18)
- **S-10.** GROUNDS with the client out is unobserved access, but only ENTRY_UNOBSERVED switches rules. (D-29)

---

## Service 2. Two-person house cleaning for households

One field role: the cleaner. Both people do the same work for the same pay, so S-R1 gives one sheet. S-R1 does not say whether "the one who drives and holds the keys" is a second role (D-37).

### Service sheet (F-01)

| ID | Value | Why |
|---|---|---|
| S-01 | Cleans the inside of a household's home to a set list on a weekly or fortnightly visit | One sentence |
| S-02 | One State, J sheet pending | |
| S-03 | HOUSEHOLD | |
| S-04 | FIXED_RECURRING; BOOKED | Regular visits, plus one-off deep cleans |
| S-05 | As sold: a pair, 1.75 hours on site a job, 4 jobs a day, 7.5 paid hours each. Start FIRST_JOB | Each worker goes straight to the first house |
| S-06 | SOLO | The honest answer to "smallest safe crew". The business sells a pair, and the field has no value for that |
| S-07 | NONE | Owner knows of no licence |
| S-08 | TRAIN_SHORT | Competent alone within a week |
| S-09 | INCIDENTAL (CHILD, AGED, DISABILITY) | Household members may be home |
| S-10 | ENTRY_OBSERVED; ENTRY_UNOBSERVED; HOLDS_ACCESS | Some clients are home, most are out; keys and codes held |
| S-11 | UNKNOWN | Broker's answer on contents, surfaces and keys |
| S-12 | FIXABLE; NOT_REDOABLE | A missed room is fixable. A broken keepsake is not |
| S-13 | CLIENT_AT_ONCE | Seen on walking in |
| S-14 | Cleaning chemicals; slips on wet floors; repetitive strain and lifting. HC-05, HC-02, HC-01 | Lone work and client aggression came next |
| S-15 | PRICE_FIXED_BEFORE | Priced at booking, paid online |
| S-16 | PLENTIFUL | ILLUSTRATIVE count |
| S-17 | MIXED | Employed cleaners and sole traders both common |
| S-18 | WORKER_VEHICLE | Own car, with the kit |
| S-19 | THE_BUSINESS | Chosen with doubt: many clients attach to their cleaner |
| S-20 | UNKNOWN | |
| S-21 | OWNER | The done list is yes-or-no and visible |

**UNKNOWN and what it blocks:** S-11 blocks A-02. S-20 blocks the A-01 second run and H-01.

### What the core derives

| Output | Result | Rule |
|---|---|---|
| Price test, as sold (pair) | ILLUSTRATIVE. $180 a house, 4 houses, 15 crew paid hours: R = 720 ÷ 15 = $48.00. Pay $30 × 1.32 = $39.60, plus allowance 40 km × $0.95 ÷ 15 = $2.53: C $42.13. Ratio 1.14. **Fail.** Do not hire | A-01 |
| Price test, re-run | Price lifted to $215. Pair: 860 ÷ 15 = $57.33, ratio 1.36, marginal. Solo (2 houses, 7.0 paid hours, 25 km): R = 430 ÷ 7 = $61.43, C = $39.60 + $3.39 = $42.99, ratio 1.43, marginal. In the marginal band "no second person on a job that one person can do" | A-01 band table |
| What that does to the service | S-06 is SOLO, so O-08.5 says solo. The core turns a two-person service into a solo one. The pair survives only during O-08.4 | O-08.5, O-08.8 |
| Permission to trade | A-02.1 pending J-01. A-02.2 none, source to save. A-02.5 pending J-06. A-02.6 pending J-13 (chemical disposal, parking). A-02.7 open: F-04 must ask the lost-key question (R-06). A-02.8 to set up. A-02.9 pending J-14. Hard block stands | A-02 |
| Engagement | E-02.3 is live (MIXED): an individual cleaner fails the Entity and Delegation rows, so employ. E-02.4: fixed visits are **permanent part-time** | E-02, E-03 |
| Hiring path | PLENTIFUL, separate steps, conduct questions only | Variants table |
| Step variants | Transport: "reach the first house by the start time with the kit", any reliable way. Criminal history check ON (ENTRY_UNOBSERVED, HOLDS_ACCESS); P-04 first. Own-vehicle papers sighted (R-07a). Clearance pending J-05 | H-05.13, transport table |
| Trial | Until J-05 is read: H-06.2 SIMULATED, which here means cleaning the owner's own home, then the client meets and accepts the worker. After: H-06.5 LIVE, a real job beside the owner, with SC-17 sent to the client. Owner scores | H-06.2, H-06.5 |
| Worker deal items that change | W-01 travel between houses paid. W-04 kit and products supplied, own-car use paid at DV-06, extra insurance premium covered | W |
| Client promise items that change | C-01 same cleaner plus a named back-up. C-04 ON with key handling. C-07 ON. C-09 OFF | C |
| Operating rules ON | O-01.1, O-01.2. O-08.4 paired, no keys, no solo entry until the check clears. Then O-08.5 solo with O-08.6 lone-worker routine (ENTRY_UNOBSERVED). O-08.8. O-09.1, O-09.6 (condition record before work), O-09.7. O-11.1. O-12.1 | Stage F |
| Operating rules OFF | O-01.3 to O-01.5, O-06.7, O-08.1 to O-08.3, O-08.7, O-09.2 to O-09.4, O-11.2, O-11.3, O-12.2 to O-12.4 | Stage F |
| Risk controls | Always: R-01, R-04, R-05 (stronger: solo, inside homes), R-09, R-13. On: R-02, R-03, R-06, R-07a, R-14. Off: R-07b, R-08, R-10, R-11 unless A-02.6 finds a rule, R-12 | Stage G |
| Extra pack items | P-04, P-13, P-14, F-24, F-25, P-12 | Pack contents |
| Cover | Two solo workers in their first 90 days: a short day about 1 day in 5 with no cover, 1 in 100 with one unit of cover. The unit is the owner | O-06 |
| Size ladder | L-0, cold start row "S-21 is OWNER", then L-1 | L-0 |

### What the owner does in the first two weeks

1. Day 1. S-01 and S-02 on F-01.
2. Day 1. Rough price test on F-02 as a pair. Fail. Stop and re-price.
3. Day 1 to 2. Re-run on F-02 at a higher price, as a pair and solo. Both marginal. Write the plan to reach 1.5. Decide to sell a solo visit.
4. Day 2. Fill the rest of F-01 from the blank (S-R6: the service changed). Mark S-11 and S-20 UNKNOWN.
5. Day 2. SC-04: instrument question to the workplace regulator; F-04 to a broker, with the lost-key question.
6. Day 2 to 5. F-03, rows A-02.1 to A-02.9.
7. Day 3. Job-ad count and two practitioners. S-16 on F-01.
8. Week 1. Payroll, registrations, workers compensation. Close A-02.8.
9. Week 1. Write P-01, P-02 (key options, photo consent), P-03 (with the lone-worker routine), P-04, P-13, P-14. Open F-24.
10. On the regulator's answer: second run on F-02. Price may be printed.
11. F-06 engagement record. Start F-07.
12. When A-02 is closed: sell to 15 booked hours. Clean or watch the first 20 homes. Write F-05.
13. End of week 2: waiting on written answers. No ad yet.

### Where the core struggled

- **S-06 with O-08.5 and the O-08 heading.** "Smallest safe crew" cannot hold a crew chosen for speed, for the client promise or for security in a home. The honest value is SOLO, and the core then removes the second person. The service named in the brief cannot be configured. (D-11)
- **S-09 note, O-10.4.** Same as service 1. O-09.6 also orders a photo condition record before work while O-10.4 turns photos off. (D-04, D-05)
- **S-19.** One value only. House cleaning clients are partly buying the person. The field forces a guess. (D-35)
- **S-R1.** A pair where one drives and carries the keys: one role or two? Not stated. (D-37)
- **A-01.** The formula takes one pay rate. A pair on two rates has no rule. (D-09)
- **L-0 step 3.** Owner does or watches 20 home cleans with no worker to watch. (D-17)
- **H-06 "one full job cycle".** One house, or one day of houses? H-06.7 points to S-05, which holds both. (D-39)
- **O-06.** Cover target can only be met by the owner cleaning. (D-10)

---

## Service 3. Pest control treatments

One field role: the technician. The same person inspects and treats.

### Service sheet (F-01)

| ID | Value | Why |
|---|---|---|
| S-01 | Inspects household premises and treats them for common pests with regulated chemicals, alone | |
| S-02 | One State, J sheet pending | |
| S-03 | HOUSEHOLD | |
| S-04 | BOOKED; SEASONAL | Appointments; summer peak |
| S-05 | 1.6 paid hours a job with travel; 5 jobs a day; 8.0 paid hours; start HOME | The technician keeps the vehicle at home |
| S-06 | SOLO | |
| S-07 | UNKNOWN | Owner does not know whether the business needs a licence, or a nominee |
| S-08 | CREDENTIAL | Owner knows technicians hold a licence. Whether grades exist is pending J-04 |
| S-09 | INCIDENTAL (CHILD, AGED) | People may be home before and after treatment |
| S-10 | ENTRY_OBSERVED | Client lets the technician in |
| S-11 | UNKNOWN | Broker's answer on the building, contents, pets, and chemical damage |
| S-12 | SERIOUS_PROPERTY_OR_ENVIRONMENT; HARM_TO_PERSON | Chemical on a person or in a drain |
| S-13 | CLIENT_LATER | The client knows in weeks whether the pests are gone |
| S-14 | Regulated chemicals; hot and tight roof and under-floor spaces; falls from ladders. HC-05, HC-16, HC-03 | |
| S-15 | PRICE_FIXED_BEFORE | Fixed menu price |
| S-16 | SCARCE | ILLUSTRATIVE count: many competing ads; both practitioners had offers within days |
| S-17 | AS_EMPLOYEES | Owner's reading of local practice |
| S-18 | BUSINESS_VEHICLE_OR_PLANT | Business vehicle and spray gear |
| S-19 | ONE_OFF | Most jobs are single treatments |
| S-20 | UNKNOWN | |
| S-21 | NOBODY | Owner cannot judge a treatment |

**UNKNOWN and what it blocks**

| Field | Blocks | Question goes to (SC-04) |
|---|---|---|
| S-07 | A-02 (rows A-02.2 to A-02.4) | Licensing regulator or a lawyer (Notice point 4, J-03) |
| S-11 | A-02 (row A-02.7) | Broker, F-04 |
| S-20 | A-01 second run; H-01 | Workplace regulator (J-02) |

S-21 NOBODY is not UNKNOWN, but it stops the role card and the trial until L-0 step 3 is done.

### What the core derives

Outputs below are ASSUMED on the branch "J-03 answers LICENCE_WITH_NOMINEE and J-04 shows no grade below full licence". That is an assumption to show the rules, not a finding about the law.

| Output | Result | Rule |
|---|---|---|
| Price test | ILLUSTRATIVE. $250 a treatment, 5 jobs, 8.0 paid hours: R = 1,250 ÷ 8 = $156.25. Pay $42 × 1.32 = $55.44, plus vehicle and gear $12: C $67.44. Ratio 2.32. **Pass.** At a lead rate of $50 the ratio is 2.00, still a pass. Chemicals are not in C | A-01 |
| Permission to trade | A-02.2 to A-02.4 BLOCKED on S-07. ASSUMED branch: licence held by the business, a nominee engaged, a second qualified person identified, scope written on F-05. A-02.5 pending J-06. A-02.6 pending J-13: chemical storage, carriage, disposal, discharge. A-02.7 open. A-02.8 to set up. A-02.9 pending J-14. Hard block stands | A-02 |
| Engagement | E-02.1 only for a trainee grade. E-02.2 no. E-02.3 not live (AS_EMPLOYEES). E-02.4 reached through O-01.2 (fixed shifts for booked work), or E-02.5 (SCARCE and a credential): **permanent, with vehicle and tools** | E-02 |
| Hiring path | SCARCE. Referral and direct approach first. H-02 to H-04 in one conversation inside 2 working days. Conduct, task and judgement questions | Variants table, PS-07 |
| Step variants | Credential checked on the public register at H-02 (H-05.6); scope on F-05 (H-05.7); expiry logged (H-05.9). Licence to drive the business vehicle (J-22), driving record. Criminal history check ON, through "S-09 is INCIDENTAL and no clearance covers it". Clearance pending J-05; on this path "holds the clearance" is a knock-out | H-05.5, H-05.6, H-05.13 |
| Trial | Until J-05 is read: H-06.2 SIMULATED. After: H-06.3 AUDITED START, because the candidate holds a credential the owner does not. First 10 jobs each audited by a credential holder; call-backs tracked. Scored by the nominee or a paid outside assessor | H-06.2, H-06.3, PS-13 |
| Worker deal items that change | W-01 with the instrument once found. W-04 vehicle, spray gear, chemicals and protective gear supplied. W-08 starts at the lead rate for the first hire | W, L-0 step 3 |
| Client promise items that change | C-01 named worker, no same-person promise (ONE_OFF). C-03 tell-us window of 72 hours. C-04 ON. C-07 ON. C-09 OFF | C |
| Operating rules ON | O-01.2 fixed shifts. O-01.4 staff to the low season. O-06.7 spare gear or hire account. O-08.4 paired until the criminal history check clears. O-08.5 solo. O-09.2 follow-up contact and call-back rate. O-11.3 control the lead, invoice, stock and vehicle. O-12.1 | Stage F |
| Operating rules OFF | O-01.1, O-01.3, O-01.5 unless the HC list has a heat class for roof spaces, O-08.1 to O-08.3, O-08.6, O-08.7, O-09.1, O-09.3, O-09.4, O-09.6, O-09.7, O-11.1, O-11.2, O-12.2 to O-12.4 | Stage F |
| Risk controls | Always: R-01 (stronger), R-04, R-05, R-09, R-13. On: R-03, R-07b, R-10 with the F-27 register, R-11, R-12, R-14 (side jobs). Off: R-02, R-06, R-07a, R-08 | Stage G |
| Extra pack items | F-13, P-04, P-13, P-14, F-25, P-12, F-27. F-21 from the first worker | Pack contents |
| Cover | One technician. The owner cannot lawfully do the work. Cover is the nominee or a bought-in practitioner, then rescheduling | O-06.1 |
| Size ladder | L-0. Cold start rows that match: "S-08 is EXPERIENCE_REQUIRED or higher" (first hire is a proven lead, picked on outside evidence and a paid test marked under F-13) and "S-07 is LICENCE_WITH_NOMINEE" (first engagement is the nominee; R-12 the same day) | L-0 step 3 |

### What the owner does in the first two weeks

1. Day 1. S-01 and S-02 on F-01.
2. Day 1. Rough price test on F-02. Pass.
3. Day 1 to 2. Fill F-01. S-07, S-11, S-20 UNKNOWN. S-21 NOBODY.
4. Day 2. SC-04. To the licensing regulator: does the business need a licence, must a nominee stand behind it, can a non-practising owner hold it, what scope, what grades and supervision ratios (J-03, J-04). To the broker: F-04. To the workplace regulator: the instrument.
5. Day 2 to 5. F-03 rows. For A-02.6, list each chemical rule and its control for P-03.
6. Day 3. Job-ad count and two practitioners. S-16.
7. Week 1. Payroll, registrations, workers compensation (A-02.8).
8. Week 1. Write the F-13 brief and find an outside licensed practitioner to set and mark the paid test.
9. Week 1 to 2. If the regulator says a nominee is needed: identify a nominee and a second qualified person (A-02.3, R-12). The owner cannot go further here (see findings).
10. Write P-01, P-02, P-03, P-04, P-13, P-12. Open F-25 and F-27.
11. F-06 engagement record. Start F-07.
12. End of week 2: blocked on S-07. Nothing sold, nothing advertised.

### Where the core struggled

- **A-02.3, H-00.1, L-0 steps 1 to 3.** The service may not be advertised until a nominee is engaged. Nobody may be hired until 15 hours are booked. Bookings need advertising. The nominee's cost before any sale is in no formula. (D-03)
- **H-06 table, "take the first row that matches".** H-06.2 matches first while INCIDENTAL counts as CORE_OBSERVED, so the audited start in H-06.3 never happens, and a chemical service gets the trial designed for tutoring. (D-06, D-04)
- **H-06.3.** If S-13 includes QUALIFIED_ONLY, a trainee with no licence also lands in H-06.3, whose first step is "credential verified". The "lacks a credential" clause in H-06.4 is never reached. (D-06)
- **S-08.** "EXPERIENCE_REQUIRED or higher" assumes a ladder. A credential is not "more" experience. Any credentialed role forces E-02.5 and the proven-lead row. (D-26)
- **A-01.** The test is run at the base rate, but L-0 step 3 pays the first hire the lead rate. Chemical cost, audit fees and the nominee are absent. (D-09)
- **C-03 with O-09.2 and R-10.** The client promise gives 72 hours to report a problem. The result of a treatment shows weeks later. (D-12)
- **R-03.** Fires on HARM_TO_PERSON and answers a chemical exposure with safeguarding controls. (D-19)
- **S-19.** One-off treatments and yearly repeat visits both exist. One value only. (D-35)
- **L-0 step 3 table.** Two rows match and there is no order between them. (D-40)
- **O-06.** With one credentialed worker the cover target cannot be met by anyone on the payroll. (D-10)
- Service 3 is filled a second time in the two-filler test below.

---

## Service 4. In-home tutoring of school children

One field role: the tutor.

### Service sheet (F-01)

| ID | Value | Why |
|---|---|---|
| S-01 | Teaches one school child at a time, in the child's home, weekly, in an agreed subject | |
| S-02 | One State, J sheet pending | |
| S-03 | HOUSEHOLD | Parents pay |
| S-04 | FIXED_RECURRING; SEASONAL | Same slot each week; nothing in school holidays |
| S-05 | 1.0 hour a session plus travel; 3 sessions an afternoon; 4.0 paid hours; start FIRST_JOB | |
| S-06 | SOLO | |
| S-07 | NONE | Owner knows of no business licence; to confirm at A-02.2 |
| S-08 | EXPERIENCE_REQUIRED | The tutor must arrive knowing the subject |
| S-09 | CORE_ALONE (CHILD) | A parent is home but often in another room. Most restrictive value taken (S-R4) |
| S-10 | ENTRY_OBSERVED | |
| S-11 | NONE | Nothing is worked on, held or carried |
| S-12 | HARM_TO_PERSON; NOT_REDOABLE | Harm to a child; a lost term cannot be re-done |
| S-13 | CLIENT_LATER | Parents see results over a term |
| S-14 | Allegation or aggression in a private home; driving between homes; lone work. HC-12, HC-08, HC-10 | |
| S-15 | PRICE_FIXED_BEFORE | |
| S-16 | PLENTIFUL | ILLUSTRATIVE count |
| S-17 | MIXED | Many tutors work for themselves |
| S-18 | WORKER_VEHICLE | |
| S-19 | THE_PERSON | The family is buying this tutor |
| S-20 | UNKNOWN | |
| S-21 | NOBODY | Owner cannot judge teaching by looking |

**UNKNOWN and what it blocks:** S-20 blocks the A-01 second run and H-01. S-21 NOBODY stops the role card and any trial until L-0 step 3.

### What the core derives

| Output | Result | Rule |
|---|---|---|
| Price test | ILLUSTRATIVE. $70 a session, 3 sessions, 4.0 paid hours: R = 210 ÷ 4 = $52.50. Pay $45 × 1.32 = $59.40, plus allowance 30 km × $0.95 ÷ 4 = $7.13: C $66.53. Ratio 0.79. **Fail. Do not hire for this role.** At $130 a session the ratio is 1.47, marginal | A-01 |
| What the fail means | Raise the price, shorten travel, lift sessions per shift, or drop the service. The fail is never fixed by engaging tutors as contractors | A-01 band table, A-01.1 |
| Permission to trade | A-02.1 pending J-01. A-02.2 pending J-03 (any registration for a business that works with children). A-02.5 pending J-06. A-02.7: S-11 is NONE, but F-04 must still ask about abuse claims and professional error (R-03). A-02.8 to set up. A-02.9 pending J-14 | A-02 |
| Engagement | E-02.3 is live (MIXED) and fails: one tutor doing the work personally fails Entity and Delegation. E-02.4: a fixed weekly slot is **permanent part-time** | E-02, E-03 |
| Hiring path | PLENTIFUL, separate steps. The task question is added (EXPERIENCE_REQUIRED). The safeguarding scenario is added and a wrong answer fails whatever the total | Variants table, H-04.3 |
| Step variants | Clearance for CHILD from J-05: "holds or has lodged" passes H-02; no client contact without it, trial included; verified at source; expiry logged. No separate criminal history check (H-05.18). Own-vehicle papers (R-07a) | H-05.1 to H-05.5, H-05.18 |
| Trial | H-06.1: S-21 is NOBODY, so no trial can run. L-0 step 3: the first hire is a proven lead, chosen on a confirmed work history and a paid test set and marked by an outside practitioner (F-13). S-21 becomes LEAD. Later hires: H-06.2 SIMULATED lesson to the lead with no child present; the family meets and accepts the tutor; the first 10 sessions observed or buddied | H-06.1, H-06.2, L-0 step 3 |
| Worker deal items that change | W-01 travel between homes paid. W-02 must state term-time hours and holiday hours. W-04 own-car use paid. W-05 leave any home that feels unsafe, paid | W |
| Client promise items that change | C-01 same tutor plus a back-up the family has met. C-04 ON. C-07 ON. P-02 needs a term the core does not list: an adult stays home with the door open (O-08.7) | C, O-08.7 |
| Operating rules ON | O-01.1, O-01.4. O-08.5 solo, O-08.6 lone-worker routine, O-08.7 observable setting. O-09.2 follow-up, O-09.5 family check-ins and incident log, O-09.6 condition record. O-10.4 photos off. O-11.2 no rotation, client-match step. O-12.1 | Stage F |
| Operating rules OFF | O-01.2, O-01.3, O-01.5, O-06.7, O-08.1 to O-08.4, O-09.1, O-09.3, O-09.4, O-09.7, O-11.1, O-11.3, O-12.2 to O-12.4 | Stage F |
| Risk controls | Always: R-01, R-04, R-05 (stronger), R-09, R-13. On: R-03 in full, R-07a, R-10 with F-27, R-14 (THE_PERSON). Off: R-02, R-06, R-07b, R-08, R-11, R-12 | Stage G |
| Extra pack items | F-13, P-13 and P-14 before the first worker, F-21 from the first worker, F-25, F-27 | Pack contents |
| Cover | The owner cannot cover. A missed session is rescheduled. The back-up must already be known to the family (O-11.2) | O-06.1 |
| Size ladder | L-0, cold start row "S-08 is EXPERIENCE_REQUIRED or higher" | L-0 step 3 |

### What the owner does in the first two weeks

1. Day 1. S-01 and S-02 on F-01.
2. Day 1. Rough price test on F-02. Fail. The core says stop.
3. Day 1 to 3. Re-work price and run density on F-02 until the ratio reaches 1.3, with a written plan to 1.5. If it cannot, drop the service here.
4. If marginal: fill F-01. S-20 UNKNOWN, S-21 NOBODY.
5. SC-04. To the workplace regulator: the instrument. To the body in J-05: which clearance, how it is verified, whether work may start while it is pending. To a lawyer or regulator: reporting duties (Notice point 11, J-16). To the broker: F-04 with the abuse and professional error questions.
6. F-03, rows A-02.1 to A-02.9.
7. Job-ad count and two practitioners. S-16.
8. Payroll, registrations, workers compensation (A-02.8).
9. Write F-13 and engage an outside teacher to set and mark the paid test for the first hire.
10. Write P-13 and P-14 first, then P-01, P-02, P-03. Add the safeguarding scenario to F-08. Have F-21 ready.
11. F-06 engagement record. Start F-07.
12. End of week 2: no sale and no ad. The price test and the clearance answers decide whether there is a business.

### Where the core struggled

- **E-02.4 against O-01.4.** Fixed weekly sessions mean permanent hours. SEASONAL says "staff to the low season", and the low season is zero. The core gives no pattern for term-time work. (D-20)
- **C-03, O-09.2, R-10, F-27.** "We return free of charge", "a paid call-back attached to a run" and a "warranty register" have no meaning for a lesson. (D-12)
- **H-06.9, O-10.6, the term "Standard".** "Pace against the standard time" assumes a job whose length varies. A session is sold by the hour. (D-12)
- **S-09 with O-08.7.** If a parent is arranged to be in hearing, the value is CORE_OBSERVED by definition. If not, O-08.7 demands it. The field does not say whether it describes the service before or after the control. (D-14)
- **S-13.** No value fits "nobody can judge a single lesson cleanly". CLIENT_LATER was the nearest. (D-32)
- **S-11.** NONE is right on the wording, yet the real insured exposure (abuse claims, professional error) sits only in R-03. (D-31)
- **H-06.2, O-09.1.** Ten observed or buddied sessions in a family's home need the family's consent. No C item covers it. (D-44)
- **L-0 step 3.** The proven lead "writes the standard and scores later trials". Nothing says how the lead goes through H-01 to H-08 when H-06.1 says no trial can run. (D-40)
- **A-01.** A session shorter than the minimum engagement is topped up (DV-05), but a week with unsold slots is not counted. (D-09)

---

## Service 5. Night office cleaning for business clients

One field role: the site cleaner.

### Service sheet (F-01)

| ID | Value | Why |
|---|---|---|
| S-01 | Cleans a business client's office after hours, alone, to a set list, five nights a week | |
| S-02 | One State, J sheet pending | |
| S-03 | BUSINESS | The owner contracts with the tenant directly and directs the cleaner |
| S-04 | FIXED_RECURRING | Same sites, same nights |
| S-05 | 2.5 hours a site; 2 sites a night; 5.25 paid hours with travel; start CLIENT_SITE | Same first site every night |
| S-06 | SOLO | |
| S-07 | NONE | Owner knows of no licence for the work. Labour hire is a separate row (A-02.5) |
| S-08 | TRAIN_SHORT | |
| S-09 | NONE | Ordinary offices, empty at night |
| S-10 | ENTRY_UNOBSERVED; HOLDS_ACCESS | Keys, swipe cards and alarm codes |
| S-11 | UNKNOWN | Broker's answer on fit-out, equipment, keys and an unlocked door |
| S-12 | FIXABLE | A missed floor is re-done |
| S-13 | CLIENT_AT_ONCE | The client sees it next morning |
| S-14 | Night work; lone work; cleaning chemicals. HC-11, HC-10, HC-05 | Slips came fourth |
| S-15 | PRICE_FIXED_BEFORE | Monthly contract |
| S-16 | PLENTIFUL | ILLUSTRATIVE count |
| S-17 | MIXED | Cleaning companies subcontract widely |
| S-18 | WORKER_VEHICLE | |
| S-19 | THE_BUSINESS | |
| S-20 | UNKNOWN | |
| S-21 | OWNER | Visible done list |

**UNKNOWN and what it blocks:** S-11 blocks A-02. S-20 blocks the A-01 second run and H-01.

### What the core derives

| Output | Result | Rule |
|---|---|---|
| Price test | ILLUSTRATIVE. The monthly contract is converted to $170 a site a night. 2 sites, 5.25 paid hours: R = 340 ÷ 5.25 = $64.76. Pay $36 (a night rate) × 1.32 = $47.52, plus allowance 10 km × $0.95 ÷ 5.25 = $1.81: C $49.33. Ratio 1.31. **Marginal.** Written plan needed | A-01, Known gaps |
| Cash check | S-03 includes BUSINESS. Hold payroll for the client's payment terms plus 2 weeks before the first hire. ILLUSTRATIVE: 30-day terms means about six weeks of wages and on-costs | A-01.3, PS-45 |
| Permission to trade | A-02.1 pending J-01. A-02.2 none. A-02.5 pending J-06: does this service at this kind of site need a labour hire licence? A-02.6 pending J-13. A-02.7 open, with the lost-key question. A-02.8 to set up. A-02.9 pending J-14. Hard block stands | A-02 |
| Engagement | E-02.3 is live (MIXED): a cleaning company with its own staff, insurance and a per-site price can pass E-03. Otherwise E-02.4: **permanent part-time**, about 26 hours a week | E-02, E-03 |
| Hiring path | PLENTIFUL, separate steps, conduct questions | Variants table |
| Step variants | Knock-outs: the night shifts as listed, and reaching the site by start time by any reliable way. Criminal history check ON (ENTRY_UNOBSERVED, HOLDS_ACCESS); P-04 first. The client's own screening is added to F-09. Site induction completed | H-05.13, H-05.19, C-09 |
| Trial | H-06.5 LIVE: a real night, at the real start time, beside the owner. SC-17 to the client first. Owner scores yes-or-no items and conduct | H-06.5, H-06.11 |
| Worker deal items that change | W-01 night penalty rates and paid travel between sites. W-05 an answered number through every rostered hour | W |
| Client promise items that change | C-04 ON. C-07 OFF. C-09 ON: invoices and terms, certificates of currency, one named contact, site induction, a review meeting in place of ratings, notice both ways | C |
| Operating rules ON | O-01.1. O-08.4 paired, no keys, no solo entry until the check clears. Then O-08.5 solo with O-08.6 lone-worker routine. O-08.8. O-09.1, O-09.7. O-10.2 notice before check-in tracking. O-11.1. O-12.1. O-14 on-call through the night | Stage F |
| Operating rules OFF | O-01.2 to O-01.5, O-06.7, O-08.1 to O-08.3, O-08.7, O-09.2 to O-09.6, O-11.2, O-11.3, O-12.2 to O-12.4 | Stage F |
| Risk controls | Always: R-01, R-04, R-05 (stronger), R-09 (disputed invoices through the named contact), R-13. On: R-02, R-06, R-07a, R-14. Off: R-03, R-07b, R-08, R-10, R-11 unless A-02.6 finds a rule, R-12 | Stage G |
| Extra pack items | P-04, P-10, P-14, F-24, F-25, P-12 | Pack contents |
| Cover | One cleaner. The owner is the cover, at night | O-06.1 |
| Size ladder | L-0, cold start row "S-21 is OWNER", then L-1 | L-0 |

### What the owner does in the first two weeks

1. Day 1. S-01 and S-02 on F-01.
2. Day 1. Convert the contract price to a price per site per night. Rough price test on F-02. Marginal. Write the plan to 1.5.
3. Day 1 to 2. Fill F-01. S-11 and S-20 UNKNOWN.
4. Day 2. SC-04: instrument to the workplace regulator; labour hire question to the J-06 regulator; F-04 to a broker with the lost-key question.
5. Day 2 to 5. F-03, rows A-02.1 to A-02.9.
6. Day 3. Check cash against PS-45 and note it on F-02.
7. Day 3. Job-ad count and two practitioners. S-16.
8. Week 1. Payroll, registrations, workers compensation (A-02.8).
9. Week 1. Write P-01, P-02 in the business variant, P-03 with the lone-worker routine, P-04, P-10, P-14. Open F-24.
10. F-06: record the E-02.3 test on any cleaning company quoted, or the E-02.4 decision.
11. Name the on-call person and a second person (O-14). Start F-07.
12. When A-02 is closed: tender for work. The owner cleans or watches the first 20 nights and writes F-05.
13. End of week 2: waiting on written answers.

### Where the core struggled

- **A-01 Step 2.** "Hourly pay rate" does not say which hour. Every hour of this role is a penalty hour. An owner who uses the day rate gets a false pass. (D-09)
- **A-01, Known gaps.** Contract work "fits only after converting to a price per job". The conversion method is not given. (D-09)
- **O-09.1 against C-09.** The quality stack for CLIENT_AT_ONCE asks for rating requests. The business client promise replaces ratings with a review meeting. (D-23)
- **O-10.2 against O-08.5 and O-08.6.** A solo worker must leave a time-and-place record and use check-in and check-out from the first solo shift. No tracking may start until the DV-13 notice period has run. P-10 is not on F-10. (D-15)
- **H-00.1.** A contract starts on the client's date. Hiring and the criminal history check take longer than a client will wait. The core does not say who cleans meanwhile. Under O-08.4 it is the owner, every night. (D-16)
- **O-14 and the L table.** A named person answers inside 10 minutes through every rostered hour. At L-1 that is the owner, all night, five nights a week. The owner-hours estimate does not change. (D-45)
- **S-05.** FIRST_JOB and CLIENT_SITE are both allowed and not told apart. (D-43)
- **S-13.** "At once" or "later" when the client sees the work eight hours on? (D-32)

---

## Service 6. Mobile car detailing at the client's home or workplace

One field role: the detailer.

### Service sheet (F-01)

| ID | Value | Why |
|---|---|---|
| S-01 | Washes, cleans and polishes a client's car where it is parked, at home or at work, from a business van, alone | |
| S-02 | One State, J sheet pending | |
| S-03 | HOUSEHOLD | The car owner books and pays, even at a workplace |
| S-04 | BOOKED | |
| S-05 | 2.3 hours a job; 3 jobs a day; 8.0 paid hours with travel and set-up; start DEPOT | |
| S-06 | SOLO | |
| S-07 | NONE | Owner knows of no licence; wash-water rules sit in A-02.6 |
| S-08 | TRAIN_SHORT | A standard detail can be taught in a week |
| S-09 | INCIDENTAL (CHILD) | Children may be around at a home |
| S-10 | GROUNDS; HOLDS_ACCESS | Works on the driveway; holds the car key |
| S-11 | UNKNOWN | Broker's answer on the car while it is being worked on |
| S-12 | FIXABLE | Marks can be re-done or paid for |
| S-13 | CLIENT_AT_ONCE | |
| S-14 | Cleaning chemicals; water near powered tools; bending and reaching. HC-05, HC-04, HC-01 | |
| S-15 | PRICE_FIXED_BEFORE | Menu price |
| S-16 | PLENTIFUL | ILLUSTRATIVE count |
| S-17 | AS_EMPLOYEES | Owner's reading |
| S-18 | BUSINESS_VEHICLE_OR_PLANT | Van, water tank, washer, polisher |
| S-19 | THE_BUSINESS | |
| S-20 | UNKNOWN | |
| S-21 | OWNER | A clean car can be judged by looking |

**UNKNOWN and what it blocks:** S-11 blocks A-02, and decides the trial type. S-20 blocks the A-01 second run and H-01.

### What the core derives

| Output | Result | Rule |
|---|---|---|
| Price test | ILLUSTRATIVE. $220 a detail, 3 jobs, 8.0 paid hours: R = 660 ÷ 8 = $82.50. Pay $31 × 1.32 = $40.92, plus van and gear $10: C $50.92. Ratio 1.62. **Pass** | A-01 |
| Permission to trade | A-02.1 pending J-01. A-02.2 none. A-02.5 pending J-06. A-02.6 pending J-13 and it matters most here: wash water and drains, noise, parking. Each rule gets a control on P-03. A-02.7 open. A-02.8 to set up. A-02.9 pending J-14. Hard block stands | A-02 |
| Engagement | E-02.3 not live. O-01.2 gives fixed shifts for booked work, so E-02.4: **permanent** | E-02, O-01.2 |
| Hiring path | PLENTIFUL, separate steps, conduct questions | Variants table |
| Step variants | Licence of the class in J-22 for the van; driving record. Criminal history check ON (HOLDS_ACCESS); P-04 first. Clearance pending J-05 | H-05.13, R-07b |
| Trial | Until J-05 is read: H-06.2 SIMULATED, on the owner's own car. After: H-06.5 LIVE if the broker's answer makes S-11 WITHIN_COVER; H-06.4 STAGED first if it is ABOVE_COVER. The candidate does not drive the van and is not left in sole charge of the client's car | H-06.2, H-06.4, H-06.5, H-06.13 |
| Worker deal items that change | W-01 paid from the depot. W-02 fixed shifts with jobs slotted in. W-04 van, gear and products supplied | W |
| Client promise items that change | C-01 same person by default plus a back-up. C-04 ON. C-07 ON. C-09 OFF | C |
| Operating rules ON | O-01.2. O-06.7 spare gear or hire account. O-08.4 paired with no keys until the check clears. O-08.5 solo. O-09.1, O-09.7. O-11.1. O-12.1 | Stage F |
| Operating rules OFF | O-01.1, O-01.3 to O-01.5, O-08.1 to O-08.3, O-08.6, O-08.7, O-09.2 to O-09.6, O-11.2, O-11.3, O-12.2 to O-12.4 | Stage F |
| Risk controls | Always: R-01, R-04, R-05, R-09, R-13. On: R-02, R-03 (S-09 is not NONE), R-06, R-07b, R-11 once A-02.6 finds a rule, R-14. Off: R-07a, R-08, R-10, R-12 | Stage G |
| Extra pack items | P-04, P-13, P-14, F-24, F-25, P-12 | Pack contents |
| Cover | One detailer; the owner is the cover | O-06.1 |
| Size ladder | L-0, cold start row "S-21 is OWNER", then L-1 | L-0 |

### What the owner does in the first two weeks

1. Day 1. S-01 and S-02 on F-01.
2. Day 1. Rough price test on F-02. Pass.
3. Day 1 to 2. Fill F-01. S-11 and S-20 UNKNOWN.
4. Day 2. SC-04: instrument to the workplace regulator; wash-water, noise and parking questions to the bodies in J-13; F-04 to a broker, naming the car, the key and the van.
5. Day 2 to 5. F-03, rows A-02.1 to A-02.9. Each J-13 rule gets a control on P-03.
6. Day 3. Job-ad count and two practitioners. S-16.
7. Week 1. Payroll, registrations, workers compensation (A-02.8). Commercial motor cover with driver terms on F-04 (R-07b).
8. Week 1. P-01, P-02, P-03, P-04, P-12, P-13. Open F-24 and F-25. Hire account for spare gear (O-06.7).
9. On the regulator's answer: second run on F-02. Price may be printed.
10. F-06. Start F-07.
11. When A-02 is closed: sell to 15 booked hours. Detail or watch the first 20 cars. Write F-05.
12. End of week 2: waiting on written answers.

### Where the core struggled

- **S-03.** A car park at the client's workplace belongs to someone who is not the client. No value covers "a third party controls the site". Permission to work there and site induction fall through. (D-36)
- **S-10.** Holding the car key: HOLDS_ACCESS, or CUSTODY of a vehicle? The detailer works on the car where it sits but can drive it away. (D-29)
- **S-11.** The value depends on which car turns up. A sheet has one value. The core does not say what to do with a job above cover. (D-31)
- **H-06.2 via the S-09 note.** A car wash gets the safeguarding trial until J-05 is read. (D-04)
- **O-10.4.** Photos off because S-09 is not NONE, against condition photos in R-01. (D-05)
- **H-06.13 with L-0.** The candidate cannot drive on trial, so the owner drives the van to every trial job. (D-18)
- **S-08.** TRAIN_SHORT or TRAIN_LONG changes no rule. (D-27)
- Service 6 is filled a second time in the two-filler test below.

---

## Service 7. Two-person removalist truck crew

Two field roles under S-R1: the **driver**, who drives the truck, leads the load and deals with the client; and the **offsider**, who carries. Two sheets, shown side by side.

### Service sheets (F-01)

| ID | Driver | Offsider | Why |
|---|---|---|---|
| S-01 | Drives the truck, leads the loading and unloading of a household's goods, and signs the client's paperwork | Loads, carries and unloads household goods under the driver's direction | Different duties and pay |
| S-02 | One State, J sheet pending | Same | Moves across the border are left out (F-05 part 5) |
| S-03 | HOUSEHOLD | HOUSEHOLD | |
| S-04 | BOOKED | BOOKED | One-off jobs |
| S-05 | 4 billed hours a job; 2 jobs a day; 9 paid hours; start DEPOT | Same | Truck leaves from the depot |
| S-06 | CREW of 2; the driver must be present | CREW of 2; the driver must be present | Furniture cannot be carried by one person |
| S-07 | NONE | NONE | Owner knows of no licence; to confirm |
| S-08 | EXPERIENCE_REQUIRED | TRAIN_SHORT | The driver must already know how to load and tie down |
| S-09 | INCIDENTAL (CHILD, AGED) | Same | Family is present on moving day |
| S-10 | ENTRY_OBSERVED; CUSTODY | ENTRY_OBSERVED; CUSTODY | The goods are in the crew's charge on the road |
| S-11 | UNKNOWN | UNKNOWN | Broker's answer on goods carried |
| S-12 | NOT_REDOABLE; SERIOUS_PROPERTY_OR_ENVIRONMENT; HARM_TO_PERSON | NOT_REDOABLE; HARM_TO_PERSON | Broken goods; a truck into a building; a dropped wardrobe |
| S-13 | CLIENT_AT_ONCE; CLIENT_LATER | Same | Some damage is found on unpacking |
| S-14 | Driving a truck; heavy lifting on stairs; tailgate and ramp. HC-08, HC-01, HC-07 | Heavy lifting on stairs; tailgate and ramp; trips while carrying. HC-01, HC-07, HC-02 | |
| S-15 | PRICE_FIXED_BEFORE; TAKES_PAYMENT; CONTROLS_VALUE | PRICE_FIXED_BEFORE | Hourly rate card; payment on completion; fuel card and packing stock |
| S-16 | SCARCE | PLENTIFUL | ILLUSTRATIVE counts |
| S-17 | MIXED | AS_EMPLOYEES | Owner-drivers are common |
| S-18 | BUSINESS_VEHICLE_OR_PLANT; HIGHER_LICENCE_CLASS | NONE | The truck's licence class is pending J-22; most restrictive taken |
| S-19 | ONE_OFF | ONE_OFF | |
| S-20 | UNKNOWN | UNKNOWN | |
| S-21 | OWNER | OWNER | On time, nothing broken, nothing left behind |

**UNKNOWN and what it blocks:** S-11 blocks A-02 for both. S-20 blocks the A-01 second run and H-01 for both. The truck's licence class (J-22) is needed before the driver's F-05 can be written.

### What the core derives

| Output | Driver | Offsider | Rule |
|---|---|---|---|
| Price test (one test for the crew) | ILLUSTRATIVE. $200 an hour for truck and two, 8 billed hours, 18 crew paid hours: R = 1,600 ÷ 18 = $88.89. Pay averaged at $33 × 1.32 = $43.56, plus truck $250 a day ÷ 18 = $13.89: C $57.45. Ratio 1.55. **Pass on a full day.** On a one-job day (4 billed hours, 12 paid hours) R is $66.67, C is $64.39, ratio 1.04: fail | Same test | A-01 |
| Permission to trade | A-02.1 pending J-01. A-02.2 pending J-03. A-02.5 pending J-06. A-02.6 pending J-13 (parking, permits, noise). A-02.7 open. A-02.8 to set up. A-02.9 pending J-14 (written contracts, deposits). Hard block stands | Same | A-02 |
| Engagement | E-02.3 is live (MIXED): an owner-driver business with its own truck can be tested under E-03, with the special-regime check in E-03.5. If any row fails: E-02.4 through O-01.2, or E-02.5: **permanent** | E-02.4 through O-01.2: **permanent part-time**. Casual for bench and peak days only (E-02.6) | E-02, E-03 |
| Hiring path | SCARCE: direct approach, one conversation, task and judgement questions | PLENTIFUL: separate steps, conduct questions | Variants table |
| Step variants | Licence class treated as a credential: checked at source at H-02, expiry logged. Driving record. Criminal history check ON (CUSTODY, TAKES_PAYMENT, CONTROLS_VALUE) | No licence requirement at all (never drives). Reaches the depot any reliable way. Criminal history check ON (CUSTODY) | Transport table, H-05.6, H-05.13 |
| Trial | Until J-05 is read: H-06.2 SIMULATED. After: H-06.3 AUDITED START, because the candidate holds a credential the owner does not. Ten jobs audited by "a credential holder" | Until J-05 is read: H-06.2 SIMULATED. After: H-06.4 STAGED at the depot with test furniture, then live beside the driver | H-06.2 to H-06.4 |
| Worker deal items that change | W-01 paid from the depot to return. W-04 truck, trolleys, blankets, straps supplied | W-01 same. W-04 gloves and boots supplied | W |
| Client promise items that change | C-01 named crew, no same-person promise. C-03 as written. C-04 ON. C-06 rate card and written acceptance of any change. C-07 ON, asked once (PS-29). C-09 OFF | Same | C |
| Operating rules ON | O-01.2. O-06.7 spare truck or hire account. O-08.1 roster two, driver named. O-08.3 if the HC entry for heavy lifting needs a second person. O-09.1, O-09.2, O-09.6 condition record before work, O-09.7. O-11.3. O-12.3 payment by link or terminal. O-12.4 fuel and stock reconciliation | O-01.2, O-08.1, O-08.3, O-09.1, O-09.2, O-09.6, O-09.7, O-11.3, O-12.1 | Stage F |
| Operating rules OFF | O-01.1, O-01.3 to O-01.5, O-08.5 to O-08.7, O-09.3 to O-09.5, O-11.1, O-11.2, O-12.1, O-12.2 | O-01.1, O-01.3 to O-01.5, O-06.7, O-08.5 to O-08.7, O-11.1, O-11.2, O-12.2 to O-12.4 | Stage F |
| Risk controls | Always: R-01 (stronger), R-04, R-05, R-09, R-13. On: R-02, R-03, R-06, R-07b, R-08, R-10 with F-27, R-11, R-12 (the only licence in its class), R-14 (side jobs on the truck) | Always the same. On: R-02, R-03, R-06, R-10, R-14 | Stage G |
| Extra pack items | F-13, P-04, P-13, P-14, F-24, F-25, P-12, F-27. F-21 from the first worker | P-04, P-13, P-14, F-24, F-27, F-21 | Pack contents |
| Cover | One absence stops the crew: chance short = 1 minus 0.9 × 0.9 = 19 in 100 in the first 90 days. Cover is "a spare person per role that must be present": a spare driver | Covered only by rescheduling | O-06 step 4 |
| Size ladder | L-0, then L-1 with two heads | Same | L table |

### What the owner does in the first two weeks

1. Day 1. S-01 and S-02 on two F-01 sheets, one per role.
2. Day 1. One rough price test on F-02 for the crew, on a full day and on a one-job day.
3. Day 1 to 2. Fill both sheets from the blank (S-R5). S-11 and S-20 UNKNOWN on both.
4. Day 2. SC-04: instrument and classification for each role; the truck's licence class and load rules (J-22); owner-driver rules (J-15) if a subcontract driver is in view; F-04 to a broker, naming goods carried and the truck.
5. Day 2 to 5. F-03, rows A-02.1 to A-02.9. Note who handles the client contract rules in A-02.9.
6. Day 3. Job-ad counts and two practitioners, for each role. S-16 on each sheet.
7. Week 1. Payroll, registrations, workers compensation (A-02.8).
8. Week 1. Truck: commercial motor cover with driver terms, hire account for a spare, F-25, P-12.
9. Week 1. P-01, P-02, P-03, P-04, P-13. Open F-24 and F-27.
10. Write F-13 and find an outside practitioner to set and mark the driver's paid test.
11. Two F-06 records: the E-03 test for any owner-driver, the E-02 row for each role.
12. Start F-07. When A-02 is closed, start taking bookings.
13. End of week 2: waiting on written answers.

### Where the core struggled

- **H-06.3.** "The candidate holds a credential the owner does not" fires on a truck licence. The result is ten jobs "audited by a credential holder", meaning another truck licence holder. The same wording fires on any ticket a candidate happens to hold. (D-07)
- **S-08 with the transport table.** The table says a higher licence class "is a credential". S-08 is then CREDENTIAL, or it stays EXPERIENCE_REQUIRED with the licence living in S-18. The two readings give different trials. (D-26)
- **H-06.13.** Nobody drives on trial unless H-06.3 applies. With an ordinary-licence truck the driver's main task could never be trialled. (D-18)
- **H-00.1, PS-03.** "15 hours a week of booked paid work waiting" cannot be held for one-off jobs. Per role or per crew is not said. Movers booked for next Saturday cannot wait for a hire. (D-16)
- **A-01.** One pay rate in the formula, two in the crew. The test is per day; guaranteed shifts on quiet weekdays are not counted. (D-09)
- **L-0 step 3.** Two rows match the driver (S-21 OWNER, and S-08 EXPERIENCE_REQUIRED). The owner cannot "do or watch the first 20 jobs" with no crew and no truck licence. (D-40, D-17)
- **R-06.** It switches on for CUSTODY, but every control in it is about keys and codes. Nothing covers an inventory, a condition record at hand-over, or who holds the load overnight. (D-21)
- **C-03, O-09.** "We return free of charge" is not a remedy for a move. O-09.6 gets it right; C-03 is not switched. (D-12)
- **S-15.** The bill is the rate times the hours the crew records. No value covers "the worker's time record sets the price". (D-33)
- **O-06 step 4.** A spare per role that must be present means a second driver on the payroll for one truck. (D-10)
- **O-10.4 against O-09.6.** The condition record before work needs photos; photos are off. (D-05)

---

## Service 8. In-home support for older people or people with disability, funded by a government scheme

One field role: the support worker. S-R1 would also make the person who visits to assess a new client a role; the owner does that here, and the core does not say whether the owner needs a sheet (D-37).

### Service sheet (F-01)

| ID | Value | Why |
|---|---|---|
| S-01 | Supports an older person or a person with disability at home with daily living tasks, alone with the person, paid from the person's government funding | |
| S-02 | One State, J sheet pending | |
| S-03 | HOUSEHOLD; FUNDED; DIRECTED_BY_CLIENT | A person at home; the funder sets price and rules; the person chooses and directs the tasks. The last value is ticked on S-R4 because the boundary is unclear |
| S-04 | FIXED_RECURRING; BOOKED | Regular visits, plus extra visits by appointment |
| S-05 | 2 hours a visit; 3 visits a day; 7.0 paid hours with travel; start FIRST_JOB | |
| S-06 | SOLO | Two-person lifts are left out of the service (F-05 part 5) |
| S-07 | UNKNOWN | Whether the scheme requires provider registration (J-21) |
| S-08 | UNKNOWN | Whether the law or the scheme requires a qualification or set training (J-04, J-21) |
| S-09 | CORE_ALONE (AGED, DISABILITY) | Alone with the person |
| S-10 | ENTRY_OBSERVED; HOLDS_ACCESS | The person is home; key-safe codes held |
| S-11 | UNKNOWN | The field asks about "the thing worked on". Here that is a person |
| S-12 | HARM_TO_PERSON; NOT_REDOABLE | |
| S-13 | THIRD_PARTY; QUALIFIED_ONLY | The scheme audits; the person may be unable to say when care is poor |
| S-14 | Moving and lifting a person; aggression; infection. HC-19, HC-12, HC-14 | Lone work and driving came next |
| S-15 | PRICE_FIXED_BEFORE; CONTROLS_VALUE | Funder's price. The worker handles the person's own money on shopping trips; most restrictive taken (S-R4) |
| S-16 | SCARCE | ILLUSTRATIVE count |
| S-17 | MIXED | Employed workers and independent workers both exist |
| S-18 | WORKER_VEHICLE | Own car, sometimes with the person as passenger |
| S-19 | THE_PERSON | |
| S-20 | UNKNOWN | |
| S-21 | NOBODY | Owner cannot judge care |

**UNKNOWN and what it blocks**

| Field | Blocks | Question goes to (SC-04) |
|---|---|---|
| S-07 | A-02 | The scheme's regulator (Notice point 4, J-21) |
| S-08 | H-01, and the choice of cold start row in L-0 step 3 | The scheme's regulator (J-04, J-21) |
| S-11 | A-02 | Broker, F-04 |
| S-20 | A-01 second run; H-01 | Workplace regulator (J-02) |

### What the core derives

Outputs below are ASSUMED on the branch "registration is required and obtainable; no legal qualification, but set training is mandatory, so S-08 becomes TRAIN_LONG". An assumption to show the rules, not a finding.

| Output | Result | Rule |
|---|---|---|
| Price test | ILLUSTRATIVE. Funder's price $68 an hour, 3 visits of 2 hours, 7.0 paid hours: R = 408 ÷ 7 = $58.29. Pay $36 × 1.32 = $47.52, plus allowance 30 km × $0.95 ÷ 7 = $4.07: C $51.59. Ratio 1.13. **Fail.** The price cannot be raised. With no travel at all the ratio is 1.43, marginal at best | A-01 |
| Cash check | FUNDED: hold payroll for the funder's payment terms plus 2 weeks | A-01.3, PS-45 |
| Permission to trade | A-02.1 pending J-01. A-02.2 BLOCKED on S-07. A-02.5 pending J-06 (DIRECTED_BY_CLIENT). A-02.7 open: abuse claims and professional error must be asked. A-02.8 to set up. A-02.9 pending J-14. Notice point 11: reporting duties (J-16). Hard block stands | A-02 |
| Engagement | E-02.2 matches first: **employee**. No subcontract lane. The row gives no type; reading on, fixed visits are permanent part-time | E-02.2, E-02.4 |
| Hiring path | SCARCE: one conversation; task and judgement questions; the safeguarding scenario, where a wrong answer fails | Variants table, H-04.3 |
| Step variants | Clearance for AGED and DISABILITY and any scheme screening from J-05: "holds the clearance" is a knock-out at H-02; verified at source; linked to the business where required; expiry logged. The funder's screening is added to F-09. Mandatory training on F-10 with expiry. If the clearance includes a criminal history assessment, no second check (H-05.18). Own-vehicle papers | H-05.1 to H-05.5, H-05.10, H-05.18, H-05.19 |
| Trial | H-06.1: S-21 is NOBODY. L-0 step 3 (ASSUMED TRAIN_LONG): buy a practitioner's time with F-13; S-21 becomes BOUGHT_IN. Then H-06.2 SIMULATED to the practitioner with no client present; the person or family meets and accepts the worker; the first 10 visits observed or buddied. Practitioner scores; owner scores conduct | H-06.1, H-06.2, L-0 step 3 |
| Worker deal items that change | W-01 travel between visits paid. W-04 own-car use paid, extra insurance covered. W-05 leave any home that feels unsafe, paid | W |
| Client promise items that change | C-01 same worker, back-up the person has met. C-04 ON. C-07 ON because S-03 includes HOUSEHOLD. C-09 ON because S-03 includes FUNDED. C-08: a request based on who the worker is, is refused | C |
| Operating rules ON | O-01.1, O-01.2. O-08.5 solo with O-08.6 lone-worker routine (aggression class) and O-08.7 observable setting. O-09.3 process record and audit, O-09.4 audit results per worker, O-09.5 family check-ins and incident log, O-09.6 condition record. O-10.4 photos off. O-11.2 no rotation, client-match. O-12.4 reconciliation | Stage F |
| Operating rules OFF | O-01.3 to O-01.5, O-06.7, O-08.1 to O-08.4, O-09.1, O-09.2, O-09.7, O-11.1, O-11.3, O-12.1 to O-12.3 | Stage F |
| Risk controls | Always: R-01, R-04, R-05 (stronger), R-09 (through the named contact), R-13. On: R-02, R-03 in full with its response that is not neutral, R-06, R-07a, R-08, R-10 with F-27, R-14 (THE_PERSON). Off: R-07b, R-11, R-12 | Stage G |
| Extra pack items | F-13; P-13 and P-14 before the first worker; F-21 from the first worker; F-24, F-25, F-27 | Pack contents |
| Cover | The owner cannot cover. The practitioner, then rescheduling by the written client order (O-06.5) | O-06.1 |
| Size ladder | L-0. Cold start row cannot be chosen while S-08 is UNKNOWN | L-0 step 3 |

### What the owner does in the first two weeks

1. Day 1. S-01 and S-02 on F-01.
2. Day 1. Rough price test on F-02 at the funder's price. Fail. The core says do not hire.
3. Day 1 to 3. Re-run on F-02 with a tighter area and longer visits. If the ratio cannot reach 1.3, drop the service here.
4. If marginal: fill F-01. S-07, S-08, S-11, S-20 UNKNOWN. S-21 NOBODY.
5. SC-04. To the scheme's regulator: registration, price limits, audits, worker screening, required training, whether the provider must control the worker (J-21). To the J-05 body: clearances and pending rules. To a lawyer or regulator: reporting duties and time limits (J-16, DV-16). To the J-06 regulator: labour hire. To the workplace regulator: the instrument. To the broker: F-04.
6. F-03, rows A-02.1 to A-02.9.
7. Check cash against PS-45. Note on F-02.
8. Job-ad count and two practitioners. S-16.
9. Payroll, registrations, workers compensation (A-02.8).
10. Write F-13 and find an outside practitioner.
11. Write P-13 and P-14 first, then P-01, P-02 in the funded variant, P-03 with the lone-worker routine. Have F-21 and F-24 ready. Add the safeguarding scenario to F-08.
12. F-06 with row E-02.2. Start F-07.
13. End of week 2: blocked on S-07 and S-08. Nothing sold, nothing advertised.

### Where the core struggled

- **C-08 and X-08 against O-11.2 and H-06.2.** The person "meets and accepts the worker", with no reason asked. A request based on who the worker is (sex is named) must be refused. For help with showering, the core as written refuses a request for a carer of the same sex and offers no lookup. (D-13)
- **O-08.7.** The work "happens only in an observable setting where one can be arranged: another adult on the premises with a door open, or a recorded session". A person who lives alone has neither. The rule does not say what happens then. (D-14)
- **O-09.6 against O-10.4.** A "condition record before work (photos, notes, client sign-off)" of a person. Photos are off. (D-24, D-05)
- **O-09.3.** "Audit by a credential holder" where the role may have no credential. (D-24)
- **C-07.** Rating and review requests go to care clients because S-03 includes HOUSEHOLD, in the same sheet where O-09.5 says the person may be unable to complain. X-36 says a household pays on completion and a funded client pays on terms; this sheet is both. (D-23, D-36)
- **E-02.2.** "Employee", with no type, and the table stops at the first match. The row's test, "FUNDED rules require you to control the worker", is a lookup with no rule for when it is not known. (D-38)
- **O-06, PS-19.** One short day in 20 is the same target for a lawn and for a visit to someone who cannot get out of bed alone. "Reschedule" is the last cover step for both. (D-10)
- **S-11.** The field does not fit work done to a person. (D-31)
- **S-15.** No value for handling the person's own money, or for hours claimed from a funder on the worker's record. (D-33)
- **S-10.** "Observed" assumes the observer can observe and report. (D-29)
- **S-09.** Two groups, one value. A household can hold a CORE_ALONE adult and an INCIDENTAL child. (D-28)
- **R-10, F-27, C-03.** A warranty register and a free return visit, for care. (D-12)
- **L-0 step 3.** The row cannot be picked while S-08 is UNKNOWN, and the UNKNOWN column for S-08 names only H-01. (D-40)
- **A-01.** A fail whose first remedy, "raise the price", is not available. The core's answer is honest: tighten the run or drop the service. PS-01 and PS-02 were set from nine costed services; nothing says they hold where a funder caps the price. (D-09)

---

# Cross-service section

## One system, different switches

Each column is one service. Each row is a rule family. Values come straight from the sections above. "pre" means before J-05 is read; "post" means after, if J-05 asks for no clearance.

| Rule family | 1 Mowing | 2 House clean | 3 Pest | 4 Tutoring | 5 Office clean | 6 Detailing | 7 Removals | 8 Care |
|---|---|---|---|---|---|---|---|---|
| Client type (S-03) | HOUSEHOLD | HOUSEHOLD | HOUSEHOLD | HOUSEHOLD | BUSINESS | HOUSEHOLD | HOUSEHOLD | HOUSEHOLD, FUNDED, DIRECTED |
| Price band (ILLUSTRATIVE) | Marginal 1.32 | Fail 1.14, then marginal 1.43 solo | Pass 2.32 | Fail 0.79 | Marginal 1.31 | Pass 1.62 | Pass 1.55 full day, fail 1.04 thin day | Fail 1.13, price capped |
| Cash check (A-01.3) | Off | Off | Off | Off | On | Off | Off | On |
| Business authority (S-07) | NONE | NONE | UNKNOWN, blocks | NONE | NONE | NONE | NONE | UNKNOWN, blocks |
| Engagement row | E-02.3 test, else E-02.4 | E-02.3 test, else E-02.4 | E-02.4 or E-02.5 | E-02.3 fails, E-02.4 | E-02.3 test, else E-02.4 | E-02.4 | Driver E-02.3 test, else E-02.4 or E-02.5. Offsider E-02.4 | E-02.2 |
| Hiring path | PLENTIFUL | PLENTIFUL | SCARCE | PLENTIFUL | PLENTIFUL | PLENTIFUL | Driver SCARCE. Offsider PLENTIFUL | SCARCE |
| Mandatory clearance | Pending J-05 | Pending J-05 | Pending J-05 | Yes, CHILD | None | Pending J-05 | Pending J-05 | Yes, plus scheme screening |
| Criminal history check (H-05.13) | On | On | On | Off (H-05.18) | On | On | On | Off if the clearance covers it |
| Credential check at source | No | No | Yes | No | No | No | Driver: licence class | Blocked on S-08 |
| Trial, pre | SIMULATED | SIMULATED | SIMULATED | None, then SIMULATED | LIVE | SIMULATED | SIMULATED | None, then SIMULATED |
| Trial, post | STAGED then live | LIVE | AUDITED START | Same | LIVE | LIVE, or STAGED if above cover | Driver AUDITED START. Offsider STAGED | Same |
| Who scores | Owner, yes-or-no and conduct | Owner | Credential holder | Outside practitioner, then lead | Owner | Owner | Driver: credential holder. Offsider: owner | Bought-in practitioner |
| Cold start row (L-0 step 3) | Owner does 20 jobs | Owner does 20 jobs | Proven lead, and nominee if needed | Proven lead | Owner does 20 nights | Owner does 20 jobs | Two rows match the driver | Cannot be chosen |
| Hours rule | O-01.1, .4, .5 | O-01.1, .2 | O-01.2, .4 | O-01.1, .4 | O-01.1 | O-01.2 | O-01.2 | O-01.1, .2 |
| Crew rule | O-08.4 then .5 | O-08.4 then .5, .6 | O-08.4 then .5 | O-08.5, .6, .7 | O-08.4 then .5, .6 | O-08.4 then .5 | O-08.1, .3 | O-08.5, .6, .7 |
| Quality stack | O-09.1, .7 | O-09.1, .6, .7 | O-09.2 | O-09.2, .5, .6 | O-09.1, .7 | O-09.1, .7 | O-09.1, .2, .6, .7 | O-09.3, .4, .5, .6 |
| Consistency | O-11.1 | O-11.1 | O-11.3 | O-11.2 | O-11.1 | O-11.1 | O-11.3 | O-11.2 |
| Money on site | O-12.4 | O-12.1 | O-12.1 | O-12.1 | O-12.1 | O-12.1 | Driver O-12.3, .4. Offsider O-12.1 | O-12.4 |
| Client promise variants | C-04, C-07 | C-04, C-07 | C-04, C-07 | C-04, C-07 | C-04, C-09 | C-04, C-07 | C-04, C-07 | C-04, C-07, C-09 |
| R-02 theft allegation | On | On | Off | Off | On | On | On | On |
| R-03 harm to a person | On | On | On | On | Off | On | On | On |
| R-06 access | On | On | Off | Off | On | On | On | On |
| R-07 vehicle | b | a | b | a | a | b | b | a |
| R-08 cash and quoting | On | Off | Off | Off | Off | Off | On (driver) | On |
| R-10 hidden defects | Off | Off | On | On | Off | Off | On | On |
| R-11 environment | On | If J-13 finds a rule | On | Off | If J-13 finds a rule | On | On | Off |
| R-12 licence holder | Off | Off | On | Off | Off | Off | On (driver) | Off |
| R-14 poaching form | Client leaves with worker | Same | Side jobs | Client follows the person | Client leaves with worker | Same | Side jobs | Client follows the person |
| Extra essential items | P-04, P-13, F-24, F-21 | P-04, P-13, F-24 | F-13, P-04, P-13, F-27, F-21 | F-13, P-13, F-27, F-21 | P-04, P-10, F-24 | P-04, P-13, F-24 | F-13, P-04, P-13, F-24, F-27, F-21 | F-13, P-13, F-24, F-27, F-21 |
| Cover at L-1 | Owner | Owner | Nominee or practitioner | Reschedule | Owner, at night | Owner | Spare driver, else reschedule | Practitioner, else reschedule |

What the matrix shows. No two columns are the same. No rule had to be rewritten to get from one column to the next: every difference traces to a field value. That part of the claim holds. What it also shows: five of eight services share "SIMULATED, pre", which is the S-09 note leaking into services it was not written for (D-04).

## Two-filler test (acceptance check 6)

Each of services 3 and 6 was filled a second time as a more cautious person would. The second filler did not see the first sheet. "Changes an outcome" means one of the eight outputs in "What the sheet produces", or a gate.

### Service 3, pest control

| Field | First filler | Cautious filler | Changes an outcome? |
|---|---|---|---|
| S-03 | HOUSEHOLD | HOUSEHOLD; BUSINESS (shops and cafes ring too) | Yes. A-01.3 cash check, C-09, client screening on F-09 |
| S-04 | BOOKED; SEASONAL | Adds CALL_OUT (urgent jobs) | Yes. Cover plan: paid on-call roster (O-01.3), cover measured by response time (O-06.4) |
| S-07 | UNKNOWN | LICENCE_WITH_NOMINEE, taken as "most restrictive" under S-R4 | Yes. The first filler is blocked at A-02. The second carries on |
| S-08 | CREDENTIAL | CREDENTIAL_GRADED | Yes. Engagement: E-02.1 opens for a trainee. Crew rule: O-08.2. Cover: a lower grade counts as zero |
| S-10 | ENTRY_OBSERVED | Adds ENTRY_UNOBSERVED; HOLDS_ACCESS (clients leave during treatment) | Yes. Crew rule: O-08.6. R-02 and R-06 switch on. F-24 |
| S-11 | UNKNOWN | ABOVE_COVER, taken under S-R4 | Yes. Gate: no block. Trial row H-06.4 becomes live |
| S-12 | SERIOUS; HARM | Adds NOT_REDOABLE (a missed infestation) | Yes. Quality stack: O-09.6 |
| S-13 | CLIENT_LATER | Adds QUALIFIED_ONLY | Yes. Quality stack: O-09.3, inspection rate doubled |
| S-14 | Chemicals; roof and under-floor spaces; falls | Chemicals; falls; lone work | Yes. Crew rule: O-08.6 on. O-01.5 no longer in question |
| S-15 | PRICE_FIXED_BEFORE | Adds PRICED_ON_SITE; CONTROLS_VALUE (re-quotes on site; chemical stock) | Yes. O-12.2 and O-12.4, R-08 |
| S-17 | AS_EMPLOYEES | MIXED | Yes. Engagement: E-02.3 is tested first |
| S-18 | BUSINESS_VEHICLE_OR_PLANT | Adds REGULATED_LOAD | Yes. Check set: a ticket handled as a credential |
| S-19 | ONE_OFF | THE_PERSON, taken under S-R4 because jobs are both one-off and yearly | Yes. Consistency: O-11.3 becomes O-11.2, with a client-match step before a pest treatment |
| S-20 | UNKNOWN | TWO_PLAUSIBLE | Yes. Gate: UNKNOWN blocks H-01; TWO_PLAUSIBLE has no stated block |

Same on both sheets: S-01, S-02, S-05, S-06, S-09, S-16, S-21. A less cautious third reading is also reasonable on two of those: S-09 NONE ("people leave during treatment") and S-21 OWNER ("I can see whether the pests are gone"). Either would change the trial.

**Result: 14 of 21 fields differ. 6 of the 8 outputs differ** (engagement lane, check set, crew rule, quality stack, cover plan, consistency rule). Hiring path and trial type match, the second only by accident: H-06.3 catches both sheets through "a credential the owner does not hold".

### Service 6, mobile car detailing

| Field | First filler | Cautious filler | Changes an outcome? |
|---|---|---|---|
| S-03 | HOUSEHOLD | HOUSEHOLD; BUSINESS (workplace car parks, small fleets) | Yes. A-01.3, C-09 |
| S-04 | BOOKED | Adds WEATHER_STOPPED | Yes. O-01.5 stop rule, SC-16 |
| S-07 | NONE | UNKNOWN (unsure about wash-water approvals) | Yes. Gate: blocks A-02 |
| S-08 | TRAIN_SHORT | TRAIN_LONG (machine polishing takes weeks) | No. No rule reads the difference |
| S-10 | GROUNDS; HOLDS_ACCESS | Adds CUSTODY | No change to the check set. F-24 either way |
| S-11 | UNKNOWN | ABOVE_COVER under S-R4 | Yes. Gate and trial: STAGED |
| S-12 | FIXABLE | Adds SERIOUS_PROPERTY_OR_ENVIRONMENT (run-off to a drain; paint on a costly car) | Yes. Trial: STAGED. R-11 on. R-01 stronger |
| S-13 | CLIENT_AT_ONCE | Adds CLIENT_LATER (swirl marks show in sun days later) | Yes. Quality stack: O-09.2, F-27 |
| S-14 | Chemicals; water near tools; bending | Moving cars in car parks; heat; lone work | Yes. Crew rule: O-08.6. O-01.5 |
| S-15 | PRICE_FIXED_BEFORE | Adds PRICED_ON_SITE; TAKES_PAYMENT; CONTROLS_VALUE (dirty cars are re-priced; fuel card) | Yes. O-12.2 to O-12.4, R-08 |
| S-16 | PLENTIFUL | SCARCE ("if you still cannot tell") | Yes. Hiring path |
| S-17 | AS_EMPLOYEES | MIXED | Yes. Engagement: E-02.3 tested first |
| S-19 | THE_BUSINESS | THE_PERSON under S-R4 (one-off and regular clients) | Yes. Consistency: O-11.2 |
| S-21 | OWNER | NOBODY (cannot judge machine polishing) | Yes. Trial: H-06.1, no trial until a practitioner is bought in |

Same on both sheets: S-01, S-02, S-05, S-06, S-09, S-18, S-20. A less cautious reading of S-09 as NONE is reasonable ("I work on a car, outside") and would remove the simulated trial, R-03, P-13 and the photo ban.

**Result: 14 of 21 fields differ. 6 of the 8 outputs differ** (engagement lane, hiring path, trial type, crew rule, quality stack, consistency rule).

### What the test found

1. **The core fails its own check 6 on both services.** The spread comes from a small set of causes, each fixable.
2. **S-R4 is the largest single cause.** A cautious filler reads "if no value fits, take the most restrictive and carry on" as licence to replace UNKNOWN with ▲. That removes a block the first filler honoured (S-07, S-11) and produces absurd outputs elsewhere (S-19). (D-25)
3. **Multi fields have no threshold.** S-10, S-12, S-13 and S-15 each ask "does this ever happen?" with no test for how often or how badly. (D-29, D-30, D-32, D-33)
4. **S-14 is a ranking, and rankings differ.** (D-08)
5. **S-19 forces one value on a mixed book.** (D-35)
6. **S-08 TRAIN_SHORT against TRAIN_LONG is a harmless disagreement,** because nothing reads it. That is its own defect. (D-27)
7. **Only five fields were stable in both tests**: S-01, S-02, S-05, S-06 and S-09. Two more held in each test, but not the same two.

## Consolidated defect list

Ranked by severity. Fixes are one line each and are proposals.

### Blocks use (2)

| ID | Where | Defect | Fix |
|---|---|---|---|
| D-02 | Stage A opening line; A-01; A-02; UNKNOWN column of S-03, S-05, S-07, S-09, S-11, S-12, S-20 | Stage A reads at least nine fields that are not filled until Stage B. "Work through the stages in order" cannot be obeyed | Make the sheet the first stage. State that A-01 and A-02 run after the first fill and again after each UNKNOWN closes |
| D-03 | A-02 hard block; A-02.3; A-01.4; H-00.1; L-0 steps 1 to 3 | L-0 says sell first, then close Stages A to C. A-02 forbids advertising the service until every row is closed. Where a nominee is needed, the nominee must be engaged before any sale, and nobody may be hired before 15 booked hours | Reorder L-0: close A-01 and A-02, then sell, then hire. Exempt the nominee and the first lead from H-00.1 and put their pre-revenue cost on F-02 |

### Wrong result (23)

| ID | Where | Defect | Fix |
|---|---|---|---|
| D-01 | H-06.4 and O-08.3 against the HC table in file 03 | Nearly every HC entry names a task untested people may not do, so "an HC entry bars untested people from the task" matches almost always and the LIVE trial in H-06.5 is rarely reachable. HC-16 and HC-20 require a second person, which overrides a SOLO sheet with no warning at S-06. This file was not re-run against files 02 and 03, so other clashes are likely | In H-06.4, read the HC ban as "keep that task out of the trial", not "stage the whole trial". Make S-06 read the HC second-person flag when the sheet is filled. Re-run file 04 against 02 and 03 |
| D-04 | S-09 note; H-06.2; H-04.3; O-09.5 | "Treat INCIDENTAL as CORE_OBSERVED until J-05 is read" pulls every household service into the simulated trial, the safeguarding scenario and family check-ins | Limit the note to the clearance rules H-05.1 to H-05.5 |
| D-05 | O-10.4 against O-08.5, O-09.1, O-09.6, R-01, R-06 | Photos are off whenever S-09 is not NONE, yet five rules make photos compulsory. Nearly every household service is caught | O-10.4: never photograph people; photos of the thing worked on stay on; off entirely only where S-09 is CORE, unless P-13 allows |
| D-06 | H-06 trial table, "take the first row that matches" | H-06.2 hides the audited start and the staged trial. H-06.3 hides the "lacks a credential" clause in H-06.4 | Make the rows cumulative: apply every row that matches, in the order staged, simulated, audited |
| D-07 | H-06.3 | "The candidate holds a credential the owner does not" fires on a truck licence or any unrelated ticket | Reword: "the role requires a credential (S-08) that the owner does not hold" |
| D-08 | S-14; O-01.5, O-08.3, O-08.6, H-06.4 | The field takes three hazards, and switches depend on whether a class made the top three. Lone work is squeezed out for a solo mower | List every HC class that applies. Rank three only for the broker letter |
| D-09 | A-01 Steps 1 and 2; A-01.2; L-0 step 3 | C leaves out consumables, materials and disposal. One pay rate for a mixed crew. No word on penalty-rate hours. The test is per day, so unsold guaranteed hours are missed. The first hire is paid a lead rate the test never used. Nominee and audit costs are absent. No method for contract or capped prices | Add "direct job costs per paid hour" to C. Compute over a rostered week. Use each role's real rate and time-of-day rate. Add a line for pre-revenue and audit costs |
| D-10 | O-06 steps 1 to 4; PS-19; L table | At one worker, or one crew, the target of one short day in 20 cannot be met by anyone on the payroll. A crew needs a spare per required role. The same target applies to a lawn and to a care visit | At L-0 and L-1, report the chance and name the fallback. Make PS-19 tighter where S-12 includes HARM_TO_PERSON and the visit cannot be skipped |
| D-11 | S-06; O-08.5; O-08 heading | "Smallest safe crew" cannot record a crew chosen for speed, security or the client promise. The core then forces solo | Add a second value, "crew sold", with its reason. O-08.1 rosters the larger. The marginal-band rule still applies |
| D-12 | C-03 and PS-32; O-09.2; R-10 and F-27; H-06.9; O-10.6; the term "Standard" | These assume a job that can be re-done, whose result shows within 72 hours, and whose length varies. Wrong for treatments that show later, lessons, moves and care | Switch the C-03 window and remedy by S-12 and S-13. Define the standard for services sold by the hour |
| D-13 | C-08 and X-08 against O-11.2 and H-06.2 | A client may accept or refuse a worker with no reason, yet a request based on who the worker is must be refused. Personal care is forced into a refusal with no lookup | Add a J-11 lookup for lawful exceptions. Ask the reason for any client-match refusal and test it against C-08 |
| D-14 | O-08.7; S-09 values | An observable setting cannot be arranged for a person who lives alone. The rule is silent on what then. CORE_ALONE with the control applied is CORE_OBSERVED by definition | S-09 describes the service before controls. O-08.7 names the fallback controls where no setting can be arranged |
| D-15 | O-10.2 against O-08.5, O-08.6, O-10.1; F-10 | The compulsory time-and-place record and check-in cannot start until the notice period in DV-13 has run. P-10 is not in the start pack | Issue P-10 with F-12 at H-05, list it on F-10, and count the notice period before the first solo shift |
| D-16 | H-00.1; PS-03; L-0 step 5 | "Booked work waiting" does not fit one-off jobs or a contract with a start date. Per role or per crew is not said. Nobody is named to serve booked clients during hiring | For ONE_OFF, use average weekly booked hours over a set look-back. Say per person. Name who does the work meanwhile |
| D-17 | L-0 step 3, row "S-21 is OWNER" | A non-practising owner with no worker must personally do the first 20 jobs. Impossible for crew work | Allow the F-13 practitioner route for any S-21 value |
| D-18 | H-06.13 | No driving on trial. A driver's main task cannot be trialled, and at cold start the owner must drive to every trial | Allow driving once the licence is sighted, the record checked and the insurer's driver terms confirmed on F-04 |
| D-19 | R-03 "Applies when" | HARM_TO_PERSON alone switches on abuse controls and the take-off-contact response for a physical accident | Split: R-03a abuse and neglect (S-09); R-03b physical harm to a client or bystander (S-12) |
| D-20 | E-02.4 against O-01.4 | Fixed weekly work that stops in school holidays is "permanent" and also "staffed to the low season", which is zero | Add a term-time or seasonal permanent pattern, with a J-19 lookup |
| D-21 | R-06 | Switches on for CUSTODY but controls only keys and codes. Goods and vehicles in the worker's charge have no control | Add R-06b: inventory, condition record at each hand-over, who holds the item overnight |
| D-22 | O-12.1 | Applies to "PRICE_FIXED_BEFORE only". Ticking any other S-15 value removes the rule that workers do not quote | Apply O-12.1 whenever PRICED_ON_SITE is absent |
| D-23 | O-09.1 against C-09; C-07 "Applies when" | Rating requests are ordered for business clients who get a review meeting instead, and for funded care clients because the sheet includes HOUSEHOLD | Tie the rating line in O-09.1 to C-07. Switch C-07 off where S-09 is CORE or S-03 includes FUNDED |
| D-24 | O-09.3; O-09.6 | "Audit by a credential holder" where no credential exists. A photo condition record where the work is on a person | O-09.3: "a person who can judge (S-21)". O-09.6 for people: baseline notes, no photos |
| D-25 | S-R3 against S-R4 | A cautious filler replaces UNKNOWN with ▲ and carries on, skipping the block | S-R4 applies only where no value fits. A fact you do not know is always UNKNOWN |

### Ambiguity (21)

| ID | Where | Defect | Fix |
|---|---|---|---|
| D-26 | S-08; E-02.5; L-0 step 3; transport table | "EXPERIENCE_REQUIRED or higher" treats five values as a ladder. A higher licence class "is a credential", but S-08 is not told to change | Split S-08 into two fields: how skill is gained, and whether the law requires a credential |
| D-27 | S-08, PS-04; H-07; O-08.8 | TRAIN_LONG switches nothing. There is no training step. "Closer supervision" is undefined where no check is pending. The marginal band forbids the pairing that training needs | Add a training rule after H-06: who, how many jobs, paid, and an exception in O-08.8 |
| D-28 | S-09 | One value, several groups | Record a value per group. Rules read the highest |
| D-29 | S-10 | Unobserved work on grounds. A car key: access or custody. "Observed" by a person who cannot observe | Define each value with a test. Add "observer is able to observe and report" |
| D-30 | S-12 | "Credible" has no test. Harm to whom is not said | Add a test: has it happened in this trade to a client or bystander, per the HC entry |
| D-31 | S-11; A-02.7 | No meaning where nothing, or a person, is worked on. ABOVE_COVER has no rule: decline, cap or buy cover | Define the field as "anything a claim could be about". Add a rule for jobs above cover |
| D-32 | S-13 | "At once" against next morning. No value for work nobody can judge from one job | Give CLIENT_AT_ONCE a time limit. Add a value for "judged over a period" |
| D-33 | S-15 | No value for a bill or claim set by the worker's time record, or for handling a client's own money. No size test for CONTROLS_VALUE | Add TIME_RECORD_SETS_PRICE and HANDLES_CLIENT_MONEY. Give CONTROLS_VALUE a floor |
| D-34 | S-18 | "Plant" is undefined. REGULATED_LOAD cannot be known without J-22 | Define plant by a test. Send REGULATED_LOAD to UNKNOWN until read |
| D-35 | S-19 | One value for a book that is part one-off, part recurring, part personal | Make it multi, or fill by the larger share of revenue |
| D-36 | S-03; X-36 | Is a funded person at home HOUSEHOLD as well? Where does DIRECTED_BY_CLIENT start? No value for a site controlled by a third party. Payment rules clash on a multi sheet | Define DIRECTED_BY_CLIENT by who sets method and hours. Add THIRD_PARTY_SITE. State which variant wins |
| D-37 | S-R1 | The driver in a pair, an owner who quotes on site, a nominee, an assessor: role or not | Add a test and four examples in file 04 |
| D-38 | E-02.2, E-02.3, E-02.4, E-02.10; outputs table | E-02.2 gives no employee type and the table stops. E-02.3 must be decided before any supplier exists. The FUNDED test is a lookup with no unknown case. Fixed hours for BOOKED work arrive only via O-01.2. The outputs table omits S-16 | Split the table: lane first, then type. Let E-02.3 stay open until a named supplier is tested |
| D-39 | H-06, H-06.7, H-06.11; PS-10 | "One full job cycle" is a job or a day. The pass mark needs six scores; an owner may give only some | Define the cycle. Say how the average works with unscored areas |
| D-40 | L-0 step 3 table | Rows overlap, there is no first-match rule, and no row can be picked while S-08 is UNKNOWN. How a "proven lead" passes H-06 is not said | Order the rows, add "take the first", add S-08 to L-0 in the UNKNOWN column |
| D-41 | S-20; A-01.4 | TWO_PLAUSIBLE has no gate. It is unclear whether the rough pass allows a price to be printed | TWO_PLAUSIBLE blocks H-01 and uses the dearer rate. A-01.4 needs the second run |
| D-42 | A-02.2, A-02.4, F-05; A-02.7, F-04 | A-02 writes to F-05, which is written later. F-04 is "generated from" S-11, which is the broker's answer to F-04 | Let F-05 part 5 be written at A-02. Drop S-11 from the F-04 inputs |
| D-43 | S-05 | FIRST_JOB and CLIENT_SITE are not told apart. HOME with a business vehicle is not addressed | Define each start point and what it does to paid time |
| D-44 | Stage E client promise; H-06.2; O-09.1 | Observed sessions, buddy visits and inspections in a home need the client's consent. No C item gives it | Add a C item and a P-02 term |
| D-45 | O-14; L table | On-call through every rostered hour means all night for night work. Owner hours are not switched | Add a note to the L table for work outside day hours |
| D-46 | H-05 discretionary checks heading; H-07 | The heading lists S-18 but no rule covers the driving record. It is unclear whether it holds up solo work | Add a rule: driving record is a discretionary check for driving only |

### Cosmetic (4)

| ID | Where | Defect | Fix |
|---|---|---|---|
| D-47 | "Rules it switches" column | S-06 lists H-06, S-13 lists H-07, S-15 lists H-04: none of those rules reads the field | Remove, or write the rule |
| D-48 | H-05; H-00.7 | H-05 is both a step and a set of check rules, some of which run at H-02. H-00.7 sits out of order | Renumber the check rules as a separate series |
| D-49 | A-01 Step 1 and the gap list | Call-backs are counted as paid hours and again as something the gap must pay for | Keep them in paid hours only |
| D-50 | S-20 allowed values | UNKNOWN is not listed for S-20, though S-R3 makes it legal and the last column relies on it | List UNKNOWN wherever it is allowed |

**Count: 50 defects. Blocks use 2. Wrong result 23. Ambiguity 21. Cosmetic 4.**

## Verdict

**Is it agnostic by construction? In its form, yes. In its results, not yet.**

What held:

- All eight sheets were filled on the same 21 fields. No new field had to be invented.
- No rule in the core had to be reworded to move from one service to the next. Every difference in the matrix traces to a field value.
- The price test, the engagement table, the hiring path, the check set and the risk register each gave different and mostly sensible answers for different services.
- UNKNOWN worked as designed. It stopped pest control at the licence question and care at registration, and named who to ask.

What did not hold:

- **A hidden default service.** About ten rules assume a job at a household that can be re-done, is sold per job, takes a variable time, and whose result shows within three days (D-12, D-16, D-19, D-21, D-23, D-24). Services that are sold by the hour, done to a person, or done once leak through them.
- **Missing values, not missing fields.** Five sheets needed a value that does not exist: a chosen crew (S-06), a third-party site (S-03), time-billed work and client money (S-15), a mixed book (S-19), work on a person (S-11).
- **Two-filler spread.** Two honest people differ on 14 of 21 fields for both services tested, and on 6 of 8 outputs. The core fails its own acceptance check 6. It also fails check 10 (zero-staff) through D-03 and D-17.
- **Not yet run against files 02 and 03.** This file tested the core alone. The one late read of the HC table already moved three outputs (D-01). A second pass with all four files is needed before the claim can be called proven.
- **Order.** A person following the stages in order is stuck at the first formula (D-02) and again at the first sale (D-03).

How each service ran:

| Service | Result | Why |
|---|---|---|
| 1. Lawn mowing | **Runs cleanly** once lookups return | Blocks are honest (S-11, S-20). Oddities come from D-04, D-05, D-08 |
| 5. Night office cleaning | **Runs cleanly** once lookups return | The cleanest of the eight. S-09 NONE keeps it clear of D-04 and D-05 |
| 6. Car detailing | **Runs cleanly** once lookups return | Honest blocks; outputs sensible after J-05 is read |
| 2. House cleaning | **Runs with a changed service** | The core converts a two-person service to solo (D-11). Arguably the right advice, but it is not the service asked for |
| 3. Pest control | **Runs with honest blocks, then deadlocks** | S-07 block is correct. If a nominee is needed, D-03 stops the owner with no lawful next step |
| 7. Removalists | **Runs with honest blocks and wrong trial results** | Two sheets work well. D-07, D-16 and D-18 give wrong answers for the driver |
| 4. Tutoring | **Does not run correctly** | Price test fail is a fair result. Beyond that, D-12, D-14 and D-20 give outputs that do not fit a lesson |
| 8. Funded in-home care | **Does not run correctly** | Blocks on S-07 and S-08 are honest. D-13, D-14, D-23 and D-24 give results that are wrong for care, and D-10 treats a missed visit like a missed lawn |

**Bottom line.** The architecture is sound: one sheet, switched rules, honest blocks. Three services run cleanly, three run with caveats, and two (the services done to a person) get wrong outputs. Fix the two blockers and the first ten wrong-result defects, tighten the six fields the two-filler test exposed, and run this file again. Until then the honest label is "agnostic across property services for households and businesses; not yet proven for services to a person".
