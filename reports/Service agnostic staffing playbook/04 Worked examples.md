# 04 Worked examples

Six services run through the current intake sheet (F-01 in 02 Forms and scripts) and the core (01 Core playbook) as they stand after retest round 2 and the hazard fix logged as RT-35. This file replaces the earlier worked examples, which used field values that no longer exist.

How each example was made. Part A is answered the way an owner would answer it at the kitchen table before anyone has been asked anything: plain facts, his own estimates, and "?" wherever he does not know yet. Part B is then worked row by row from those answers. The to-do list comes from the table on F-01. Part C is read from the core rules that F-01 names. Nothing was tidied by judgement. Where the core was silent, or gave a result a sensible person would query, the result is left as it fell and listed under the example, and again in the ranked list at the end.

What these examples are not. They are not advice on any of these trades, and they are not a test. One person filled all six, and that person had read the whole core, which an owner will not have done. No law was looked up: every outside answer (licence, instrument, insurance, screening, road rules, safety regulator) is left UNKNOWN, as it is for any owner on day one. That is the point of the examples: they show what the sheet can and cannot tell you before the outside answers arrive. The dollar figures are invented to make the sums visible.

Reading the marks. UNKNOWN: an outside written answer not yet held. OPEN: the owner's own fact, not yet found or decided. (P): the owner's estimate, read as a value until it is checked. A hazard code marked OPEN is held as ticked for everything except crew size until a practitioner or a written answer closes it (S-R15 as amended by RT-35).

The six services:

1. Lawn mowing round: a solo outdoor round for households.
2. House cleaning in pairs: a two-person in-home service for households.
3. Electrical repairs: a licensed service where the business needs an authority and the owner holds none.
4. In-home tutoring of school children: a service to children where the person is what the client buys.
5. Night office cleaning: a contract service to business clients.
6. Furniture removals: a crew with two different roles, driver and offsider.

---

## 1. Lawn mowing round (solo, outdoors, households)

The owner wants one person on a fortnightly round of about thirty lawns, in a ute the business supplies, kept at the worker's home. He has never mowed for pay. He has not seen whether the edger is used near wiring or how loud the kit is, and has no view yet on the winter drop.

**Part A. The owner's answers.** A "?" is "I do not know yet". Money figures are made up for the example.

| Question | Answer |
|---|---|
| FQ-01 The role in one sentence | Mows, edges and blows clean the lawns of households, at their homes, alone, every two weeks for the same client. |
| FQ-02 How clients come back | (a) Y (b) N (c) N (d) Y (e) N |
| FQ-03 Booking | (a) Y (b) N (c) N |
| FQ-04 Quiet season | ? |
| FQ-05 Work outside | (a) more than half (b) more than half the jobs |
| FQ-06 Hours on site per job | 0.5 to 0.75 |
| FQ-07 Paid travel and set-up per job (hours) | 0.25 |
| FQ-08 Jobs per worker per shift | 7 to 9 |
| FQ-09 Shifts and paid hours a week | (a) 4 (b) 30 |
| FQ-10 Sold as a length of time? | N |
| FQ-11 Where the day starts | 3 |
| FQ-12 Who can judge the result | (a) Y (b) N (c) N (d) N |
| FQ-13 Places | All in one State. The J rows for it are not yet read. |
| FQ-14 Inside or outside | (a) N (b) Y |
| FQ-15 Kinds of site | (a) Y (b) N (c) N |
| FQ-16 Who is there during the work | (a) none (b) none (c) Y (d) Y |
| FQ-17 Who pays | (a) Y (b) N (c) N |
| FQ-18 Does the client direct the worker? | (a) N (b) N (c) N |
| FQ-19 Service done to or with a person? | N |
| FQ-21 Keys and the client's things | (a) N (b) N (c) N |
| FQ-22 People per job | 1 |
| FQ-23 How the price is set | (a) Y (b) N (c) N |
| FQ-24 What this worker does about money | (a) N (b) N (c) N (d) N |
| FQ-25 Stock, fuel or parts held for the business | Y, $80 a week |
| FQ-26 Handles the client's own money? | N |
| FQ-27 Price of an average job, before GST | $60 |
| FQ-28 What a claim could be about | (a) lawns and garden beds, $3,000 (b) $2,000 (c) none (d) N (e) N |
| FQ-29 Meets clients or enters a home? | Y |
| FQ-30 Height, spaces and water | (a) N (b) N (c) Y (d) N (e) N (f) N |
| FQ-31 Electricity, heat and pressure | (a) N (b) ? (c) N |
| FQ-32 Equipment | (a) Y (b) N (c) ? |
| FQ-33 Handling and footing | (a) Y (b) Y |
| FQ-34 Substances and what is left over | (a) Y (b) N (c) Y (d) Y (e) N |
| FQ-35 Animals | (a) Y (b) N |
| FQ-36 Hours and the road | (a) N (b) N (c) Y |
| FQ-37 Jobs for more than one person | (a) N (b) N |
| FQ-38 Vehicle | (a) Y (b) N (c) 1 |
| FQ-39 Training | (a) 1 (b) N |
| FQ-40 Finding people | (a) N (b) N (c) 2 (d) not asked |
| FQ-41 What you hold today | nothing ticked |
| FQ-42 Written answers in hand | nothing ticked |

**Part B. What the sheet derives.**

| Field | Value | Marks and what it waits on |
|---|---|---|
| S-01 Role and task | Mows, edges and blows clean the lawns of households, at their homes, alone, every two weeks for the same client. |  |
| S-02 Places | All in one State. The J rows for it are not yet read. |  |
| S-03 Client | HOUSEHOLD |  |
| S-04 Work pattern | FIXED_RECURRING, BOOKED, WEATHER_STOPPED | SEASONAL is OPEN (FQ-04 is ?) |
| S-05 Job shape | 0.5 to 0.75 hours on site (P); travel and set-up 0.25 hours (P); 7 jobs per shift (P); shifts a week: 4; rostered paid hours a week: 30; not a timed service; start point HOME | (P) numbers are confirmed from timed jobs or two practitioners before the counting run |
| S-09 Vulnerable people | CHILD INCIDENTAL; AGED INCIDENTAL; DISABILITY INCIDENTAL; OTHER waits on J-05. Highest: INCIDENTAL |  |
| S-10 Access and custody | GROUNDS, GROUNDS_UNOBSERVED |  |
| S-14 Hazards | Ticked: HC-01, HC-02, HC-03, HC-05, HC-07, HC-08, HC-09, HC-10, HC-12, HC-13, HC-21. OPEN, held as ticked until closed (S-R15): HC-04, HC-15 | Whole field (P) until a practitioner has read it against one real job |
| S-06 Crew | Safe minimum: SOLO (test 4). Role that must be present: none. Crew sold: 1 | Safe minimum (P) until the written J-10 answer (FQ-42 (f)) |
| S-18 Vehicle and plant | BUSINESS_VEHICLE_OR_PLANT | REGULATED_LOAD is UNKNOWN by Part B (a vehicle is used and FQ-34 (a), FQ-34 (d) or FQ-35 (b) is Y, or FQ-34 (a) is ?) |
| S-15 Money on site | PRICE_FIXED_BEFORE, CONTROLS_VALUE | CONTROLS_VALUE: $80 a week is above PS-63 (one average job, $60) |
| S-11 Insured exposure | Thing worked on: lawns and garden beds, $3,000. Property within reach: the premises and contents, $2,000. Held or carried: none. People the service is delivered to: none. Bystanders and later users: injury. Advice relied on: none. Client information held: written. Acts on a say-so: none. Status: UNKNOWN | Figures are (P) until the broker replies; a ? is OPEN on that figure only. Status waits on the reply to F-04 |
| S-12 Worst credible outcome | FIXABLE, SERIOUS_PROPERTY_OR_ENVIRONMENT, HARM_TO_PERSON | SERIOUS: a figure in FQ-28 is above PS-62 (20 average jobs, $1200); S-14 includes HC-21 |
| S-08 Skill and credential | Skill: TRAIN_SHORT (P). Credential: UNKNOWN | Skill is confirmed by two practitioners before L-0 step 3. Credential waits on the licensing body (FQ-42 (b)) |
| S-13 Who can judge the result | CLIENT_AT_ONCE | QUALIFIED_ONLY is UNKNOWN (S-08 credential is UNKNOWN and FQ-12 (c) is N) |
| S-16 Labour supply | PLENTIFUL (P) | row 7: FQ-40 (b) is N. Confirmed by the ad count before H-01 |
| S-17 How good people work | MIXED (P) | Confirmed by the ad count, and two practitioners, before F-06 is signed |
| S-19 What the client buys | ONE_OFF, THE_BUSINESS |  |
| S-07 Business authority | UNKNOWN | No written source (FQ-42 (a)) |
| S-20 Instrument | UNKNOWN | The J-02 method has not been run (FQ-42 (d)) |
| S-21 Who can judge the work | UNKNOWN: "OWNER or NOBODY, waits on S-08 credential" | test 4 |

**The to-do list the sheet generates.**

| Item | Who | Needed before |
|---|---|---|
| Does the business need a licence, registration or approval to sell this work? | The licensing body (J-03) | Any ad |
| Does a worker need a licence, registration, ticket or qualification? | The licensing body (J-04) | L-0 step 3 and H-01 |
| Send F-04 with the S-11 list | The insurance broker | Any ad |
| Find the pay instrument and classification | The J-02 method; then the workplace regulator in writing if two remain | The counting run of the price test, and H-01 |
| What licence does the vehicle need, and is the load regulated? | The road authority (J-22) | H-01 |
| May each two-person task be done alone, and does any other task need two? | The safety regulator (J-10) | H-01 |
| Which checks apply, and to which groups? | The screening body (J-05) | H-01 |
| Estimate the quiet season; then confirm it | The owner; two practitioners | F-06 is signed |
| Have a practitioner go through "The risks" against one real job, or watch one job; then answer the ? lines | A practitioner (SC-04 Part 3) | P-03 is written, and H-01 |
| Ask two practitioners the questions in FQ-50 (b) | Two practitioners | L-0 step 3 for skill; F-06 for the rest |
| Count the competing ads as PS-59 says: one sitting | The owner | H-01 for S-16; F-06 for S-17 |

**Part C. What the sheet produces.**

| Output | Result |
|---|---|
| Engagement lane and type | Lane: E-02.3 (S-17 is MIXED (P)); subcontract lane open: yes, for a named supplier that passes E-03 only. Type: E-02.4 (FIXED_RECURRING). Engage as: permanent part-time on a run, 30 paid hours. Waits on S-04 SEASONAL: if it is ticked and the work stops for set weeks, the pattern names the working weeks where J-25 allows. |
| Hiring path | PLENTIFUL (P) |
| Check set | Right to work. History confirmation. Clearance for children, aged people and people with disability, each held as needed until J-05 says none is (all three are INCIDENTAL). Criminal history check: ticked, because S-15 includes CONTROLS_VALUE. Driving licence sighted, and driving record where J-22 allows. Credential on the register: not ticked, waits on S-08. Higher licence or load ticket: not ticked, waits on S-18 REGULATED_LOAD. |
| Trial parts and who scores them | H-06.1 does not match (S-21 is UNKNOWN, read as not ticked; waits on S-08). Rows: H-06.4 and H-06.5. Barred to a person on trial by the HC entries: running any powered equipment (HC-07), handling fuel (HC-05 and H-06.13), driving the ute until the H-06.13 conditions are met (HC-08), entering a yard with a loose dog (HC-13), disposing of clippings (HC-21), lifting the heaviest item alone (HC-01), and, held as ticked while OPEN, using untested leads (HC-04) and the loudest kit without hearing protection (HC-15). Parts: STAGED for the barred tasks, on the owner's own lawn and kit; then LIVE for what is left, beside a competent person who does every barred task. Scored by: a bought-in practitioner, or the owner under H-06.11. |
| Crew rule | O-08.5 (solo, with the job record and a named back-up). O-08.6 (lone-worker routine: HC-10, HC-12 and GROUNDS_UNOBSERVED). O-08.10 (HC-03 is ticked, and HC-04 is held as ticked, with a SOLO safe minimum: one person does the task under the written controls, and the SC-04 question for S-06 is sent). Rostered as: one. |
| Quality stack | O-09.1 (CLIENT_AT_ONCE). O-09.3 waits on S-13 QUALIFIED_ONLY. O-09.7 waits on S-21. |
| Cover plan | O-06.1 at L-0. O-06.7: an equipment bench, because the business supplies the ute and mowers. Table CT, one person, first 90 days (10 absences in 100 shifts): a day runs short 10.0 per cent of the time with no cover, and one unit of cover is needed to reach 1 day in 20. Named fallback: a bought-in practitioner; then the owner if he can do it competently; then rescheduling in the written client order (O-06.5). |
| Consistency rule | O-11.1 (THE_BUSINESS) for the round. O-11.3 (ONE_OFF) for one-off tidy-ups. |

What else the sheet switches on: the stop rule on P-01 (WEATHER_STOPPED and HC-09); the lone-worker routine on P-03; the one-person control under O-08.10; O-01.1 run and O-01.2 fixed shifts, with O-01.4 low season waiting on SEASONAL; P-04, because the criminal history check is ticked; O-12 rows for PRICE_FIXED_BEFORE and CONTROLS_VALUE; backlog items F-25 and P-12 (a business vehicle) and P-14 (S-09 is not NONE). A-02.4 waits on S-07. F-13 is not ticked: it waits on S-21.

**The first two weeks.**

1. Day 1. Fill F-01 Parts A, B and C (done above). Copy the eleven to-do lines into a diary.
2. Day 1. Run F-02 as a rough run: the S-05 numbers, a crew of one and the going local rate. If it fails here, stop.
3. Days 1 to 3. Send the outside questions. F-04 to a broker with the S-11 list and the hazards, OPEN codes included. SC-04 Part 3 to the licensing body (J-03, J-04), the screening body (J-05), the road authority (J-22: is fuel in the ute a regulated load?) and the safety regulator (J-10). Start the J-02 method for the pay instrument. Log each on F-03.
4. Days 2 to 7. Find two people who mow for pay and do not work together. Ask the FQ-50 (b) questions. Have one of them go through "The risks" against a real job, or ride along for a morning. That closes HC-04 and HC-15 and takes the (P) off S-14.
5. Day 5. Count the competing ads in one sitting (PS-59), and decide the winter question (FQ-04).
6. As answers arrive. Fill F-01 again with FQ-43 to FQ-50. S-07, S-08, S-20 and S-21 come off UNKNOWN one at a time.
7. When S-20 is FOUND or NONE_APPLIES. Run F-02 as the counting run. Only then print a price.
8. Week 2. Sign F-06 (lane and type). Write F-05 (job standard) with the practitioner. If S-21 comes back as NOBODY, or the owner will not do the first jobs himself, engage that practitioner under F-13.
9. Week 2. Write P-03 with a row for every hazard code, ticked or OPEN, and P-01 with the stop rule. Draft P-02.
10. Not before the broker and the licensing body have answered: sell (P-02). Not before PS-03 of booked work: advertise the job (SC-01), then SC-02, F-08, F-09, F-11, F-12, F-10.

**Where the core was silent or gave an odd result.**

- The criminal history check is ticked for a lawn mower because of fuel. CONTROLS_VALUE is ticked when what the worker holds in a week is worth more than one average job (PS-63). A week of fuel and line costs more than one lawn. The same worker in a business with dearer jobs would not be checked.
- SERIOUS_PROPERTY_OR_ENVIRONMENT is ticked twice over: a garden worth more than twenty mows (PS-62), and clippings leaving the site (HC-21). Both lines move with the price of a job, not with the size of the harm.
- Three clearances are held as needed for a role that never goes inside. Every household sheet reads INCIDENTAL for all three groups, and H-05.1 holds the clearance until J-05 is read. This is cautious and it is the same on every household sheet, so it tells the owner nothing about this service.
- The trial has almost nothing live in it. The HC entries bar an untested person from every powered tool, from fuel and from the ute, and that is the whole job. The STAGED part calls for "a harmless stand-in" for a regulated substance; an engine cannot run on one. The core does not say who fuels the machine.
- REGULATED_LOAD is UNKNOWN because the ute carries a fuel can. Part B gives this result for any role with a vehicle and any labelled product, which is most roles.
- F-13 is not switched on, yet the owner cannot judge the work and says so. S-21 waits on S-08, so the sheet does not tell him to find a practitioner. The to-do list sends him to two practitioners for other reasons, which hides the gap.

## 2. House cleaning in pairs (two people, in the home, households)

Two cleaners go to each home together. Some clients are regulars; the owner has not decided whether a regular holds a fixed slot. He does not know yet whether clients will hand over keys, whose car the pair will use, or what the cleaners stand on to reach high shelves. He ran a one-week test ad and had 35 replies.

**Part A. The owner's answers.** A "?" is "I do not know yet". Money figures are made up for the example.

| Question | Answer |
|---|---|
| FQ-01 The role in one sentence | Cleans the inside of homes for households, at their homes, with one other cleaner, weekly or fortnightly for the same client. |
| FQ-02 How clients come back | (a) N (b) N (c) Y (d) Y (e) N |
| FQ-03 Booking | (a) Y (b) N (c) Y |
| FQ-04 Quiet season | N |
| FQ-05 Work outside | (a) half or less (b) more than half the jobs |
| FQ-06 Hours on site per job | 1.5 to 3 |
| FQ-07 Paid travel and set-up per job (hours) | 0.5 |
| FQ-08 Jobs per worker per shift | 2 to 3 |
| FQ-09 Shifts and paid hours a week | (a) 5 (b) 30 |
| FQ-10 Sold as a length of time? | N |
| FQ-11 Where the day starts | 3 |
| FQ-12 Who can judge the result | (a) Y (b) N (c) N (d) N |
| FQ-13 Places | All in one State. The J rows for it are not yet read. |
| FQ-14 Inside or outside | (a) Y (b) N |
| FQ-15 Kinds of site | (a) Y (b) N (c) N |
| FQ-16 Who is there during the work | (a) Y (b) Y (c) none (d) none |
| FQ-17 Who pays | (a) Y (b) N (c) N |
| FQ-18 Does the client direct the worker? | (a) N (b) N (c) N |
| FQ-19 Service done to or with a person? | N |
| FQ-21 Keys and the client's things | (a) ? (b) N (c) N |
| FQ-22 People per job | 2 (a) Y (b) N |
| FQ-23 How the price is set | (a) Y (b) N (c) N |
| FQ-24 What this worker does about money | (a) N (b) N (c) N (d) N |
| FQ-25 Stock, fuel or parts held for the business | Y, $40 a week |
| FQ-26 Handles the client's own money? | N |
| FQ-27 Price of an average job, before GST | $160 |
| FQ-28 What a claim could be about | (a) the inside of the home: floors, benchtops and fittings, $10,000 (b) $5,000 (c) ? (d) N (e) N |
| FQ-29 Meets clients or enters a home? | Y |
| FQ-30 Height, spaces and water | (a) N (b) N (c) ? (d) N (e) N (f) N |
| FQ-31 Electricity, heat and pressure | (a) N (b) ? (c) N |
| FQ-32 Equipment | (a) Y (b) ? (c) ? |
| FQ-33 Handling and footing | (a) Y (b) Y |
| FQ-34 Substances and what is left over | (a) Y (b) Y (c) Y (d) N (e) Y |
| FQ-35 Animals | (a) Y (b) N |
| FQ-36 Hours and the road | (a) N (b) N (c) Y |
| FQ-37 Jobs for more than one person | (a) N (b) N |
| FQ-38 Vehicle | (a) ? (b) ? (c) 1 |
| FQ-39 Training | (a) 2 (b) N |
| FQ-40 Finding people | (a) Y; 35 replies over 1 week; experienced: blank (b) not asked (c) 2 (d) not asked |
| FQ-41 What you hold today | nothing ticked |
| FQ-42 Written answers in hand | nothing ticked |

**Part B. What the sheet derives.**

| Field | Value | Marks and what it waits on |
|---|---|---|
| S-01 Role and task | Cleans the inside of homes for households, at their homes, with one other cleaner, weekly or fortnightly for the same client. |  |
| S-02 Places | All in one State. The J rows for it are not yet read. |  |
| S-03 Client | HOUSEHOLD |  |
| S-04 Work pattern | BOOKED | FIXED_RECURRING is OPEN: decide whether regulars hold a place (FQ-02 (c)); SEASONAL not ticked, on the owner's estimate (P) |
| S-05 Job shape | 1.5 to 3 hours on site (P); travel and set-up 0.5 hours (P); 2 jobs per shift (P); shifts a week: 5; rostered paid hours a week: 30; not a timed service; start point HOME | (P) numbers are confirmed from timed jobs or two practitioners before the counting run |
| S-09 Vulnerable people | CHILD INCIDENTAL; AGED INCIDENTAL; DISABILITY INCIDENTAL; OTHER waits on J-05. Highest: INCIDENTAL |  |
| S-10 Access and custody | ENTRY_OBSERVED, ENTRY_UNOBSERVED | HOLDS_ACCESS: FQ-21 (a) is ?. Part B has no row for that. By the core S-10 test it is OPEN |
| S-14 Hazards | Ticked: HC-01, HC-02, HC-05, HC-06, HC-07, HC-08, HC-09, HC-12, HC-13, HC-14, HC-21. OPEN, held as ticked until closed (S-R15): HC-03, HC-04, HC-15 | Whole field (P) until a practitioner has read it against one real job |
| S-06 Crew | Safe minimum: SOLO (test 4). Role that must be present: none. Crew sold: 2 | Safe minimum (P) until the written J-10 answer (FQ-42 (f)) |
| S-18 Vehicle and plant | (no value ticked yet) | WORKER_VEHICLE is OPEN; BUSINESS_VEHICLE_OR_PLANT is OPEN |
| S-15 Money on site | PRICE_FIXED_BEFORE | CONTROLS_VALUE not ticked: $40 a week is not above PS-63 ($160) |
| S-11 Insured exposure | Thing worked on: the inside of the home: floors, benchtops and fittings, $10,000. Property within reach: the premises and contents, $5,000. Held or carried: keys and codes (OPEN), ?. People the service is delivered to: none. Bystanders and later users: injury. Advice relied on: none. Client information held: written. Acts on a say-so: none. Status: UNKNOWN | Figures are (P) until the broker replies; a ? is OPEN on that figure only. Status waits on the reply to F-04 |
| S-12 Worst credible outcome | FIXABLE, NOT_REDOABLE, SERIOUS_PROPERTY_OR_ENVIRONMENT, HARM_TO_PERSON | SERIOUS: a figure in FQ-28 is above PS-62 (20 average jobs, $3200); S-14 includes HC-06, HC-21 |
| S-08 Skill and credential | Skill: TRAIN_LONG (P). Credential: UNKNOWN | Skill is confirmed by two practitioners before L-0 step 3. Credential waits on the licensing body (FQ-42 (b)) |
| S-13 Who can judge the result | CLIENT_AT_ONCE | QUALIFIED_ONLY is UNKNOWN (S-08 credential is UNKNOWN and FQ-12 (c) is N) |
| S-16 Labour supply | PLENTIFUL (P) | row 5: 35 replies counted over 1 week(s) is 35 a week, against PS-70 (10). Confirmed by the ad count before H-01 |
| S-17 How good people work | MIXED (P) | Confirmed by the ad count, and two practitioners, before F-06 is signed |
| S-19 What the client buys | ONE_OFF, THE_BUSINESS |  |
| S-07 Business authority | UNKNOWN | No written source (FQ-42 (a)) |
| S-20 Instrument | UNKNOWN | The J-02 method has not been run (FQ-42 (d)) |
| S-21 Who can judge the work | UNKNOWN: "OWNER or NOBODY, waits on S-08 credential" | test 4 |

**The to-do list the sheet generates.**

| Item | Who | Needed before |
|---|---|---|
| Does the business need a licence, registration or approval to sell this work? | The licensing body (J-03) | Any ad |
| Does a worker need a licence, registration, ticket or qualification? | The licensing body (J-04) | L-0 step 3 and H-01 |
| Send F-04 with the S-11 list | The insurance broker | Any ad |
| Find the pay instrument and classification | The J-02 method; then the workplace regulator in writing if two remain | The counting run of the price test, and H-01 |
| May each two-person task be done alone, and does any other task need two? | The safety regulator (J-10) | H-01 |
| Which checks apply, and to which groups? | The screening body (J-05) | H-01 |
| Decide whether regulars hold a place or book each time | The owner | Stage C |
| Have a practitioner go through "The risks" against one real job, or watch one job; then answer the ? lines | A practitioner (SC-04 Part 3) | P-03 is written, and H-01 |
| Decide who supplies the vehicle | The owner | The rough run of the price test |
| Put a figure on what the worker holds, and on each thing a claim could be about | The owner; then the broker's reply | F-04 is sent |
| Ask two practitioners the questions in FQ-50 (b) | Two practitioners | L-0 step 3 for skill; F-06 for the rest |
| Count the competing ads as PS-59 says: one sitting | The owner | H-01 for S-16; F-06 for S-17 |

**Part C. What the sheet produces.**

| Output | Result |
|---|---|
| Engagement lane and type | Lane: E-02.3 (MIXED (P)); subcontract lane open: yes, for a named supplier only. Type: E-02.7 (BOOKED work slotted into shifts). E-02.4 was read past: FIXED_RECURRING is OPEN, so the result waits on S-04. Engage as: permanent part-time at the guaranteed shifts, never under PS-03 (15 hours). |
| Hiring path | PLENTIFUL (P): 35 replies in a week against PS-70 (10) |
| Check set | Right to work. History confirmation. Clearance for all three groups, held until J-05 says none is needed. Criminal history check: ticked (ENTRY_UNOBSERVED). Driving licence: waits on S-18, because who supplies the car is OPEN. Credential: waits on S-08. |
| Trial parts and who scores them | H-06.1 does not match (waits on S-21). Rows: H-06.4 and H-06.5. Barred to a person on trial: mixing or applying any labelled product (HC-05), dry sweeping or disturbing suspect material (HC-06), running the vacuum before sign-off (HC-07), sharps and bodily-fluid waste (HC-14), emptying waste or tipping out any liquid (HC-21), wet floors unsupervised (HC-02), the heaviest item alone (HC-01), and, held as ticked while OPEN, any step or stool (HC-03), untested leads (HC-04) and the loudest kit without protection (HC-15). Parts: STAGED in the owner's own home with water in place of product; then LIVE for the rest in a client's home, with the client told and agreeing (C-10, SC-17). Scored by: a bought-in practitioner, or the owner under H-06.11. |
| Crew rule | O-08.1 (roster the crew sold, two; no role must be present). O-08.10 (HC-06 ticked, HC-03 and HC-04 held as ticked, safe minimum SOLO: the controls go on P-03 and the SC-04 question for S-06 is sent). O-08.6 does not apply: the role is not solo. Rostered as: two. |
| Quality stack | O-09.1 (CLIENT_AT_ONCE). O-09.6 (NOT_REDOABLE: a condition record before work starts). |
| Cover plan | O-06.1. Table CT, two people, first 90 days: 19.0 per cent of days run short with no cover, 1.0 per cent with one unit. Target 1 day in 20. Named fallback: a worker who wants more hours; then a bought-in practitioner; then the owner; then reschedule (O-06.5). O-06.11 does not apply: the safe minimum is SOLO. |
| Consistency rule | O-11.1 (THE_BUSINESS) for regulars. O-11.3 (ONE_OFF) for one-off cleans. |

What else the sheet switches on: the stop rule on P-01 (HC-09 is ticked, because carrying kit from the car counts as outside on most jobs); the one-person control under O-08.10; O-01.2 fixed shifts; P-04; O-12 row for PRICE_FIXED_BEFORE; P-14. F-24 waits on HOLDS_ACCESS. F-25 and P-12 wait on S-18. F-13 waits on S-21.

**The first two weeks.**

1. Day 1. F-01 Parts A, B and C. Twelve to-do lines.
2. Day 1. Decide the two things the rough price test needs: who supplies the car (FQ-38) and the price. Then run F-02 rough, for a crew of two.
3. Days 1 to 3. Decide the three things that are the owner's alone: whether regulars hold a slot (FQ-02 (c)), whether keys are taken (FQ-21 (a)), and a figure for what is held (FQ-28 (c)). The broker cannot quote without the last two. Then send F-04.
4. Days 1 to 3. SC-04 Part 3 to the licensing body, the screening body and the safety regulator. Start the J-02 method. Log on F-03.
5. Days 3 to 8. Two practitioners: the FQ-50 (b) questions, and one of them reads "The risks" against a real clean. That settles what cleaners stand on (HC-03), wet leads (HC-04) and noise (HC-15).
6. Day 5. Count competing ads (PS-59).
7. As answers arrive. Fill F-01 again. Run F-02 as the counting run when S-20 is settled.
8. Week 2. F-06, F-05 and, if S-21 is NOBODY or the owner will not clean the first homes himself, F-13.
9. Week 2. P-03, P-01, P-02 drafted. No ad of either kind until the licensing body and the broker have answered.
10. After PS-03 of booked work: SC-01, SC-02, F-08, F-09, F-11, F-12, F-10.

**Where the core was silent or gave an odd result.**

- "Does the worker hold a key?" answered "?" has no row in Part B. The core field test makes it OPEN; the to-do table has no line for it. The owner is left to notice that the broker's form cannot be sent until he decides.
- An indoor cleaner gets the weather stop rule. HC-09 is ticked when most jobs have any part outside, and carrying kit from the car counts.
- A house clean is marked SERIOUS_PROPERTY_OR_ENVIRONMENT through dust (HC-06) and mop water (HC-21). The owner answered both questions honestly. The value then reads the same as it does for a fuel spill.
- The trial bars a candidate from the vacuum, every product and the mop bucket. What is left to judge live is dusting and tidying.
- Two are sold and the safe minimum is one. The core says to roster the crew sold. It does not say whether one cleaner may go alone on a day the other is away, and O-08.6 (the lone-worker routine) is not switched on because the role is "not solo". On that day the worker is alone in a home with none of the solo controls written.
- The engagement type hangs on a decision the owner has not made. With regulars holding a slot it is E-02.4; without, E-02.7. Both give permanent hours, so the gap is harmless here, but the sheet cannot say so.

## 3. Electrical repairs (licensed work; the owner holds no licence)

The owner is not an electrician and holds no licence of any kind. He wants to employ one licensed person in a van, doing repairs and small installs for homes and shops. He knows the work goes into roof spaces. He does not know whether fault-finding is done with the power on, what the electrician carries that has a hazard label, or who must be home. A two-week test ad drew three replies, two from licensed people.

**Part A. The owner's answers.** A "?" is "I do not know yet". Money figures are made up for the example.

| Question | Answer |
|---|---|
| FQ-01 The role in one sentence | Repairs and installs electrical fittings and wiring for households and small shops, at their premises, alone, mostly once. |
| FQ-02 How clients come back | (a) N (b) N (c) N (d) Y (e) N |
| FQ-03 Booking | (a) Y (b) N (c) N |
| FQ-04 Quiet season | N |
| FQ-05 Work outside | (a) half or less (b) ? |
| FQ-06 Hours on site per job | 1 to 4 |
| FQ-07 Paid travel and set-up per job (hours) | 0.5 |
| FQ-08 Jobs per worker per shift | 2 to 4 |
| FQ-09 Shifts and paid hours a week | (a) 5 (b) 38 |
| FQ-10 Sold as a length of time? | N |
| FQ-11 Where the day starts | 3 |
| FQ-12 Who can judge the result | (a) N (b) N (c) Y (d) ? |
| FQ-13 Places | All in one State. The J rows for it are not yet read. |
| FQ-14 Inside or outside | (a) Y (b) Y |
| FQ-15 Kinds of site | (a) Y (b) N (c) N |
| FQ-16 Who is there during the work | (a) Y (b) ? (c) Y (d) ? |
| FQ-17 Who pays | (a) Y (b) Y (c) N |
| FQ-18 Does the client direct the worker? | (a) N (b) N (c) N |
| FQ-19 Service done to or with a person? | N |
| FQ-21 Keys and the client's things | (a) N (b) N (c) N |
| FQ-22 People per job | 1 |
| FQ-23 How the price is set | (a) Y (b) Y (c) Y |
| FQ-24 What this worker does about money | (a) Y (b) Y (c) Y (d) N |
| FQ-25 Stock, fuel or parts held for the business | Y, $1,500 a week |
| FQ-26 Handles the client's own money? | N |
| FQ-27 Price of an average job, before GST | $350 |
| FQ-28 What a claim could be about | (a) the wiring and switchboard of the premises, $15,000 (b) $800,000 (c) none (d) Y (e) N |
| FQ-29 Meets clients or enters a home? | Y |
| FQ-30 Height, spaces and water | (a) N (b) N (c) Y (d) Y (e) N (f) N |
| FQ-31 Electricity, heat and pressure | (a) ? (b) Y (c) N |
| FQ-32 Equipment | (a) Y (b) N (c) ? |
| FQ-33 Handling and footing | (a) Y (b) Y |
| FQ-34 Substances and what is left over | (a) ? (b) Y (c) N (d) Y (e) N |
| FQ-35 Animals | (a) Y (b) N |
| FQ-36 Hours and the road | (a) N (b) N (c) Y |
| FQ-37 Jobs for more than one person | (a) N (b) N |
| FQ-38 Vehicle | (a) Y (b) N (c) 1 |
| FQ-39 Training | (a) years: it is a trade (b) Y |
| FQ-40 Finding people | (a) Y; 3 replies over 2 weeks; 2 of them from licensed electricians (b) not asked (c) 2 (d) not asked |
| FQ-41 What you hold today | nothing ticked |
| FQ-42 Written answers in hand | nothing ticked |

**Part B. What the sheet derives.**

| Field | Value | Marks and what it waits on |
|---|---|---|
| S-01 Role and task | Repairs and installs electrical fittings and wiring for households and small shops, at their premises, alone, mostly once. |  |
| S-02 Places | All in one State. The J rows for it are not yet read. |  |
| S-03 Client | HOUSEHOLD, BUSINESS |  |
| S-04 Work pattern | BOOKED | SEASONAL not ticked, on the owner's estimate (P) |
| S-05 Job shape | 1 to 4 hours on site (P); travel and set-up 0.5 hours (P); 2 jobs per shift (P); shifts a week: 5; rostered paid hours a week: 38; not a timed service; start point HOME | (P) numbers are confirmed from timed jobs or two practitioners before the counting run |
| S-09 Vulnerable people | CHILD INCIDENTAL; AGED INCIDENTAL; DISABILITY INCIDENTAL; OTHER waits on J-05. Highest: INCIDENTAL |  |
| S-10 Access and custody | ENTRY_OBSERVED, ENTRY_UNOBSERVED (P), GROUNDS, GROUNDS_UNOBSERVED (P) |  |
| S-14 Hazards | Ticked: HC-01, HC-02, HC-03, HC-04, HC-06, HC-07, HC-08, HC-09, HC-10, HC-12, HC-13, HC-16, HC-21. OPEN, held as ticked until closed (S-R15): HC-05, HC-15 | Whole field (P) until a practitioner has read it against one real job |
| S-06 Crew | Safe minimum: CREW of 2 (test 2: entering a roof space, under-floor space, tank, pit or crawl space (FQ-30 (d))). Role that must be present: none. Crew sold: 1 | Safe minimum (P) until the written J-10 answer (FQ-42 (f)). FQ-31 (a) is ?: Part B has no row for that |
| S-18 Vehicle and plant | BUSINESS_VEHICLE_OR_PLANT | REGULATED_LOAD is UNKNOWN by Part B (a vehicle is used and FQ-34 (a), FQ-34 (d) or FQ-35 (b) is Y, or FQ-34 (a) is ?) |
| S-15 Money on site | PRICE_FIXED_BEFORE, PRICED_ON_SITE, TAKES_PAYMENT, CONTROLS_VALUE, TIME_RECORD_SETS_PRICE | CONTROLS_VALUE: $1500 a week is above PS-63 (one average job, $350) |
| S-11 Insured exposure | Thing worked on: the wiring and switchboard of the premises, $15,000. Property within reach: the premises and contents, $800,000. Held or carried: money, none. People the service is delivered to: none. Bystanders and later users: injury. Advice relied on: written. Client information held: written. Acts on a say-so: none. Status: UNKNOWN | Figures are (P) until the broker replies; a ? is OPEN on that figure only. Status waits on the reply to F-04 |
| S-12 Worst credible outcome | FIXABLE, NOT_REDOABLE, SERIOUS_PROPERTY_OR_ENVIRONMENT, HARM_TO_PERSON | SERIOUS: a figure in FQ-28 is above PS-62 (20 average jobs, $7000); S-14 includes HC-06, HC-21 |
| S-08 Skill and credential | Skill: EXPERIENCE_REQUIRED (P). Credential: UNKNOWN | Skill is confirmed by two practitioners before L-0 step 3. Credential waits on the licensing body (FQ-42 (b)) |
| S-13 Who can judge the result | QUALIFIED_ONLY | THIRD_PARTY is UNKNOWN (FQ-12 (d) is ?) |
| S-16 Labour supply | SCARCE (P) | row 4: 2 replies counted over 2 week(s) is 1 a week, against PS-70 (10). Confirmed by the ad count before H-01 |
| S-17 How good people work | MIXED (P) | Confirmed by the ad count, and two practitioners, before F-06 is signed |
| S-19 What the client buys | ONE_OFF |  |
| S-07 Business authority | UNKNOWN | No written source (FQ-42 (a)) |
| S-20 Instrument | UNKNOWN | The J-02 method has not been run (FQ-42 (d)) |
| S-21 Who can judge the work | NOBODY | test 3 |

**The to-do list the sheet generates.**

| Item | Who | Needed before |
|---|---|---|
| Does the business need a licence, registration or approval to sell this work? | The licensing body (J-03) | Any ad |
| Does a worker need a licence, registration, ticket or qualification? | The licensing body (J-04) | L-0 step 3 and H-01 |
| Send F-04 with the S-11 list | The insurance broker | Any ad |
| Find the pay instrument and classification | The J-02 method; then the workplace regulator in writing if two remain | The counting run of the price test, and H-01 |
| What licence does the vehicle need, and is the load regulated? | The road authority (J-22) | H-01 |
| May each two-person task be done alone, and does any other task need two? | The safety regulator (J-10) | H-01 |
| Which checks apply, and to which groups? | The screening body (J-05) | H-01 |
| Work out how much of a job, and how many jobs, are outside | The owner | Stage C |
| Decide who must be there, and write it in the booking terms | The owner | F-04 is sent |
| Have a practitioner go through "The risks" against one real job, or watch one job; then answer the ? lines | A practitioner (SC-04 Part 3) | P-03 is written, and H-01 |
| Ask two practitioners the questions in FQ-50 (b) | Two practitioners | L-0 step 3 for skill; F-06 for the rest |
| Count the competing ads as PS-59 says: one sitting | The owner | H-01 for S-16; F-06 for S-17 |

**Part C. What the sheet produces.**

| Output | Result |
|---|---|
| Engagement lane and type | Lane: E-02.3 (MIXED (P)); subcontract lane open: yes. E-02.1 (apprentice) waits on S-08. Type: E-02.5 (SCARCE (P) and EXPERIENCE_REQUIRED (P)). Engage as: permanent, with the vehicle and tools the market expects. |
| Hiring path | SCARCE (P): one counted reply a week against PS-70 (10) |
| Check set | Right to work. History confirmation. Clearance for all three groups until J-05 says none is needed. Criminal history check: ticked (TAKES_PAYMENT, CONTROLS_VALUE, ENTRY_UNOBSERVED (P)). Driving licence and record. Credential on the public register: not ticked, waits on S-08. Higher licence or load ticket: waits on S-18. Client screening: S-03 includes BUSINESS, "and it is required": not known. |
| Trial parts and who scores them | Row: H-06.1. S-21 is NOBODY, because only a qualified person can judge the result. No trial can run. Go to L-0 step 3: engage a person who can judge the work under F-13 first. (Once S-08 is read, H-06.3 gives an AUDITED START in place of a live trial.) |
| Crew rule | O-08.3: the safe minimum is a CREW of 2, from entry to a roof space (S-06 test 2; HC-16 always gives a crew). The crew sold is one. Roster two for that task, or list the task on F-05 part 5 as not offered and fill S-06 again. O-08.5 and O-08.6 for every other job (solo, lone-worker routine). O-08.10 does not apply: the safe minimum is not SOLO. Rostered as: one, and two for any job with roof-space entry. |
| Quality stack | O-09.3 (QUALIFIED_ONLY: a process record for every job, audit at twice PS-31 by a credential holder, certificates lodged on time, client ratings not accepted as evidence). O-09.6 (NOT_REDOABLE). O-09.4 waits on S-13 THIRD_PARTY. |
| Cover plan | O-06.1. O-06.7 (equipment bench: the van). O-06.11: the safe minimum is a CREW, so the fallback at L-0 is a bench person, then a subcontractor business that has passed E-03, then rescheduling. Table CT, one person, first 90 days: 10.0 per cent with no cover. "Lower grades count as zero" waits on S-08. |
| Consistency rule | O-11.3 (ONE_OFF): control the lead, the invoice, the parts and the vehicle. |

What else the sheet switches on: F-13 (S-21 is NOBODY, and skill is EXPERIENCE_REQUIRED); P-04; the stop rule on P-01 (HC-09, from the roof space); O-01.2; every O-12 money row the five S-15 values name; backlog F-27 (QUALIFIED_ONLY), F-25 and P-12, P-14. A-02.3 (nominee) and A-02.4 (scope and ceiling) both wait on S-07. Until S-07 is read, A-02 blocks every ad.

**The first two weeks.**

1. Day 1. F-01 Parts A, B and C.
2. Day 1. F-02 rough, for the crew sold (one), at the going local rate for a licensed person.
3. Day 1. First question out, before anything else: SC-04 Part 3 to the licensing body. Does the business need its own licence to sell this work (J-03), can it hold one through a named qualified person, and what must the worker hold (J-04)? Nothing is advertised to clients or candidates until this is answered in writing. Log on F-03.
4. Days 1 to 3. F-04 to a broker. SC-04 Part 3 to the safety regulator (may any roof-space job be done alone?), the screening body and the road authority. Start the J-02 method.
5. Days 2 to 7. Two licensed practitioners who do not work together: the FQ-50 (b) questions; one reads "The risks" against a real job. Ask the question Part A could not answer: is any work done live?
6. Week 1. Open F-13 with one of them, or with another licensed person: the sheet has stopped the trial until someone who can judge the work is engaged.
7. As answers arrive. Fill F-01 again (FQ-43, FQ-44, FQ-48). If S-07 comes back LICENCE_WITH_NOMINEE, A-02.3 switches on and the nominee becomes the first hire to plan for.
8. When S-20 is settled. F-02 counting run. Work it again with two people on roof-space jobs if FQ-48 does not allow one.
9. Week 2. F-06. F-05, written with the F-13 person. P-03 and P-01.
10. Because S-17 may still close to OWN_BUSINESS, look for a supplier that could pass E-03 before writing SC-01.

**Where the core was silent or gave an odd result.**

- The question that matters most has no path through Part B. "Does the worker work on live parts?" answered "?" is not a ◊ question, so it gives no OPEN code, and S-06 test 2 reads only a Y. A crew of two came out here only because of the roof space. Take the roof space away and this sheet gives SOLO for possible live work, with no mark.
- The crew sold is one and the safe minimum is two. O-08.3 handles the roster. The price test is still worked for the crew sold (A-01), so the rough run understates labour on every roof-space job, and nothing tells the owner what share of jobs that is.
- The check set does not tick "credential on the public register" for an electrician. It waits on S-08. H-01 is blocked anyway, so no harm follows, but an owner reading Part C alone would see a licensed trade with no licence check.
- The sheet never says "you hold no licence". S-07 is UNKNOWN on every first fill for every service. The only signal is to-do line one. The route by which a business with an unlicensed owner may sell licensed work (a nominee) appears only after the written answer.
- "Client screening where required" has no question in Part A and no line on the to-do list.
- F-13 must be signed before a trial, and the to-do table has no line for it.

## 4. In-home tutoring of school children (the person is what the client buys)

Tutors go alone to the family home, after school, for the same child each week in a kept slot. The service stops in school holidays. Sessions are sold by length. The owner has not taught. He does not know the travel time between homes or how long a new tutor takes to be good, and has run no ad.

**Part A. The owner's answers.** A "?" is "I do not know yet". Money figures are made up for the example.

| Question | Answer |
|---|---|
| FQ-01 The role in one sentence | Teaches school subjects to school children, for households, at the family home, alone, weekly for the same child. |
| FQ-02 How clients come back | (a) Y (b) N (c) N (d) N (e) Y |
| FQ-03 Booking | (a) N (b) N (c) N |
| FQ-04 Quiet season | Y |
| FQ-05 Work outside | (a) none (b) none |
| FQ-06 Hours on site per job | 1 to 1 |
| FQ-07 Paid travel and set-up per job (hours) | ? |
| FQ-08 Jobs per worker per shift | 2 to 3 |
| FQ-09 Shifts and paid hours a week | (a) 4 (b) 12 |
| FQ-10 Sold as a length of time? | Y, 1 to 1.5 hours |
| FQ-11 Where the day starts | 4 |
| FQ-12 Who can judge the result | (a) Y (b) N (c) N (d) N |
| FQ-13 Places | All in one State. The J rows for it are not yet read. |
| FQ-14 Inside or outside | (a) Y (b) N |
| FQ-15 Kinds of site | (a) Y (b) Y (c) N |
| FQ-16 Who is there during the work | (a) Y (b) Y (c) none (d) none |
| FQ-17 Who pays | (a) Y (b) N (c) N |
| FQ-18 Does the client direct the worker? | (a) N (b) N (c) N |
| FQ-19 Service done to or with a person? | Y (a) Y (b) N (c) N; Where: 1 |
| FQ-20 Care tasks (only if FQ-19 is Y) | (a) N (b) N (c) Y (d) N (e) N (f) N |
| FQ-21 Keys and the client's things | (a) N (b) N (c) N |
| FQ-22 People per job | 1 |
| FQ-23 How the price is set | (a) Y (b) N (c) N |
| FQ-24 What this worker does about money | (a) N (b) N (c) N (d) N |
| FQ-25 Stock, fuel or parts held for the business | N |
| FQ-26 Handles the client's own money? | N |
| FQ-27 Price of an average job, before GST | $70 |
| FQ-28 What a claim could be about | (a) a person (b) $1,000 (c) none (d) Y (e) N |
| FQ-29 Meets clients or enters a home? | Y |
| FQ-30 Height, spaces and water | (a) N (b) N (c) N (d) N (e) N (f) N |
| FQ-31 Electricity, heat and pressure | (a) N (b) N (c) N |
| FQ-32 Equipment | (a) N (b) not asked (c) not asked |
| FQ-33 Handling and footing | (a) N (b) N |
| FQ-34 Substances and what is left over | (a) N (b) N (c) N (d) N (e) N |
| FQ-35 Animals | (a) Y (b) N |
| FQ-36 Hours and the road | (a) Y (b) N (c) N |
| FQ-37 Jobs for more than one person | (a) N (b) N |
| FQ-38 Vehicle | (a) N (b) Y (c) 1 |
| FQ-39 Training | (a) ? (b) Y |
| FQ-40 Finding people | (a) N (b) N (c) 2 (d) not asked |
| FQ-41 What you hold today | nothing ticked |
| FQ-42 Written answers in hand | nothing ticked |

**Part B. What the sheet derives.**

| Field | Value | Marks and what it waits on |
|---|---|---|
| S-01 Role and task | Teaches school subjects to school children, for households, at the family home, alone, weekly for the same child. |  |
| S-02 Places | All in one State. The J rows for it are not yet read. |  |
| S-03 Client | HOUSEHOLD |  |
| S-04 Work pattern | FIXED_RECURRING, SEASONAL (P) | SEASONAL rests on the owner's estimate |
| S-05 Job shape | 1 hours on site (P); travel and set-up OPEN (FQ-07 is ?); 2 jobs per shift (P); shifts a week: 4; rostered paid hours a week: 12; timed service, sold length 1 to 1.5 hours; start point FIRST_JOB | (P) numbers are confirmed from timed jobs or two practitioners before the counting run |
| S-09 Vulnerable people | CHILD CORE_ALONE; AGED INCIDENTAL; DISABILITY INCIDENTAL; OTHER waits on J-05. Highest: CORE_ALONE |  |
| S-10 Access and custody | ENTRY_OBSERVED, ENTRY_UNOBSERVED |  |
| S-14 Hazards | Ticked: HC-08, HC-10, HC-11, HC-12, HC-13, HC-20. OPEN, held as ticked until closed (S-R15): none | Whole field (P) until a practitioner has read it against one real job |
| S-06 Crew | Safe minimum: SOLO (test 4). Role that must be present: none. Crew sold: 1 | Safe minimum (P) until the written J-10 answer (FQ-42 (f)) |
| S-18 Vehicle and plant | WORKER_VEHICLE |  |
| S-15 Money on site | PRICE_FIXED_BEFORE |  |
| S-11 Insured exposure | Thing worked on: none (a service to a person). Property within reach: the premises and contents, $1,000. Held or carried: none. People the service is delivered to: injury, an abuse or neglect claim, professional error. Bystanders and later users: injury. Advice relied on: written. Client information held: written. Acts on a say-so: written. Status: UNKNOWN | Figures are (P) until the broker replies; a ? is OPEN on that figure only. Status waits on the reply to F-04 |
| S-12 Worst credible outcome | NOT_REDOABLE, HARM_TO_PERSON | SERIOUS not ticked (PS-62 line $1400) |
| S-08 Skill and credential | Skill: EXPERIENCE_REQUIRED (P). Credential: UNKNOWN | Skill is confirmed by two practitioners before L-0 step 3. Credential waits on the licensing body (FQ-42 (b)) |
| S-13 Who can judge the result | CLIENT_AT_ONCE, OVER_TIME | QUALIFIED_ONLY is UNKNOWN (S-08 credential is UNKNOWN and FQ-12 (c) is N) |
| S-16 Labour supply | PLENTIFUL (P) | row 7: FQ-40 (b) is N. Confirmed by the ad count before H-01 |
| S-17 How good people work | MIXED (P) | Confirmed by the ad count, and two practitioners, before F-06 is signed |
| S-19 What the client buys | THE_PERSON |  |
| S-07 Business authority | UNKNOWN | No written source (FQ-42 (a)) |
| S-20 Instrument | UNKNOWN | The J-02 method has not been run (FQ-42 (d)) |
| S-21 Who can judge the work | NOBODY | test 3 |

**The to-do list the sheet generates.**

| Item | Who | Needed before |
|---|---|---|
| Does the business need a licence, registration or approval to sell this work? | The licensing body (J-03) | Any ad |
| Does a worker need a licence, registration, ticket or qualification? | The licensing body (J-04) | L-0 step 3 and H-01 |
| Send F-04 with the S-11 list | The insurance broker | Any ad |
| Find the pay instrument and classification | The J-02 method; then the workplace regulator in writing if two remain | The counting run of the price test, and H-01 |
| May each two-person task be done alone, and does any other task need two? | The safety regulator (J-10) | H-01 |
| Which checks apply, and to which groups? | The screening body (J-05) | H-01 |
| Time three real jobs, or ask two practitioners; set a price | The owner; two practitioners | The rough run of the price test |
| Have a practitioner go through "The risks" against one real job, or watch one job; then answer the ? lines | A practitioner (SC-04 Part 3) | P-03 is written, and H-01 |
| Ask two practitioners how long a new person takes | Two practitioners | L-0 step 3 |
| Ask two practitioners the questions in FQ-50 (b) | Two practitioners | L-0 step 3 for skill; F-06 for the rest |
| Count the competing ads as PS-59 says: one sitting | The owner | H-01 for S-16; F-06 for S-17 |

**Part C. What the sheet produces.**

| Output | Result |
|---|---|
| Engagement lane and type | Lane: E-02.3 (MIXED (P)); subcontract lane open: yes, for a named supplier only. Type: E-02.4 (FIXED_RECURRING). SEASONAL (P) is ticked and the work stops for set weeks, so: permanent part-time on a pattern that names the working weeks, where J-25 allows. J-25 is not read: get advice on the pattern before the offer (Notice, point 7). |
| Hiring path | PLENTIFUL (P), on the owner's impression only |
| Check set | Right to work. History confirmation. Clearance for children: required (CORE_ALONE). Clearance for aged people and people with disability: held until J-05 says none is needed. Criminal history check: ticked through ENTRY_UNOBSERVED, unless the clearance already includes it: waits on J-05. Driving licence: not ticked (the tutor drives a private car, not a business vehicle). Credential: waits on S-08. |
| Trial parts and who scores them | Row: H-06.1. S-21 is NOBODY (the highest S-09 level is CORE_ALONE). No trial can run until a person who can judge the work is engaged under F-13. After that: H-06.2, SIMULATED with no child present, then the introduction (O-11.5), then the first PS-13 (ten) sessions observed, buddied or reviewed with the parent. |
| Crew rule | O-08.5 (solo). O-08.6 (lone-worker routine). O-08.7 (observable setting: another adult on the premises, door open, as a condition of booking under C-11). O-08.10 (HC-11, sessions after dark, with a SOLO safe minimum). Rostered as: one. |
| Quality stack | O-09.1. O-09.5 (check-ins with the family, incident log). O-09.6 (baseline notes agreed with the parent; never a photo of a person). O-09.12 (goals written before the first session, progress review, a note per session). |
| Cover plan | O-06.1. O-06.10: cover is the named back-up the client has met; a session is moved only with the client's agreement. Table CT, one person, first 90 days: 10.0 per cent with no cover. |
| Consistency rule | O-11.2, O-11.5 and O-11.6 (THE_PERSON: continuity is the service; no ceiling, no rotation; meet before the first session; joint hand-over on a planned change). |

What else the sheet switches on: A-02.11 (lawful client requests, J-24); A-02.12 (reporting map, J-16); F-13; P-04; P-13 (safeguarding policy); P-02 sections 10 and 11; the lone-worker routine; O-08.10; O-01.1 run and O-01.4 low season; the on-call number staffed through session hours (O-14.3, from HC-11); backlog F-25 and P-12 (a worker's vehicle) and P-14. A-02.4 waits on S-07.

**The first two weeks.**

1. Day 1. F-01 Parts A, B and C.
2. Days 1 to 4. The rough price test cannot run yet: travel time is "?". Ask two tutors, or drive three routes. Then F-02 rough.
3. Days 1 to 3. SC-04 Part 3 to the screening body first (J-05): which checks, for which groups, and does the clearance include a criminal history check. Then the licensing body (J-03, J-04). F-04 to a broker, naming the abuse or neglect line on the S-11 list. Start the J-02 method. Log on F-03.
4. Days 1 to 7. Read J-16 (who must report what) and J-24 (what a parent may ask about a tutor). Both are switched on and both are law, not preference.
5. Days 3 to 10. Two practitioners: FQ-50 (b), and how long a new tutor takes. One reads "The risks".
6. Week 1. Open F-13: S-21 is NOBODY, so the standard and the judge must be bought in before any trial.
7. Week 2. Get advice on the term-time pattern before any offer is drafted (Notice, point 7; J-25).
8. Week 2. Write P-13, the booking condition for an adult at home (C-11), and P-02 with sections 10 and 11. Write F-05 with the F-13 person: session plan, goals, session note.
9. As answers arrive. Fill F-01 again. F-02 counting run when S-20 is settled. F-06.
10. Not in these two weeks: any ad. The licensing body, the broker and the screening body must all have answered.

**Where the core was silent or gave an odd result.**

- The check set does not ask to see a driving licence. The tick is for a role that "drives a business vehicle". This tutor drives a private car between homes in paid time, HC-08 is ticked for it, and the licence is never sighted.
- ENTRY_UNOBSERVED is ticked although a parent must be home. Part B ticks it for every CORE_ALONE role. The effect is a criminal history check on top of a clearance until J-05 says the clearance covers it.
- Twelve rostered hours a week sits under PS-03 (fifteen hours of booked work before each hire). E-02.4 has no floor; E-02.7 has. The core does not say whether a run of twelve hours may be offered.
- CLIENT_AT_ONCE and OVER_TIME are both ticked, so both O-09.1 (inspection, re-do) and O-09.12 (goals and reviews) apply. A re-do of a tutoring session is a credit; the core says so, but inspection "at PS-31 on F-26" of a private lesson in a home is left to the reader.
- HC-11 (work after dark) switches a staffed on-call number through session hours for a tutor in a family home with a parent present.
- The to-do list has no line for F-13 and none for the J-16 and J-24 reading, though the sheet switches all three on.

## 5. Night office cleaning (contract work for business clients)

One cleaner does two small offices each weeknight, alone, after the tenants have left, holding their keys and alarm codes. Each office is a contract. The cleaner uses their own car. The owner does not know the value of what is in the offices or what the keys would cost to replace, and has not watched the job. A one-week test ad had 22 replies.

**Part A. The owner's answers.** A "?" is "I do not know yet". Money figures are made up for the example.

| Question | Answer |
|---|---|
| FQ-01 The role in one sentence | Cleans offices for business clients, at their premises, alone, every weeknight for the same client. |
| FQ-02 How clients come back | (a) Y (b) N (c) N (d) N (e) N |
| FQ-03 Booking | (a) N (b) N (c) N |
| FQ-04 Quiet season | N |
| FQ-05 Work outside | (a) none (b) none |
| FQ-06 Hours on site per job | 1.5 to 2 |
| FQ-07 Paid travel and set-up per job (hours) | 0.25 |
| FQ-08 Jobs per worker per shift | 2 to 2 |
| FQ-09 Shifts and paid hours a week | (a) 5 (b) 20 |
| FQ-10 Sold as a length of time? | N |
| FQ-11 Where the day starts | 4 |
| FQ-12 Who can judge the result | (a) Y (b) N (c) N (d) Y |
| FQ-13 Places | All in one State. The J rows for it are not yet read. |
| FQ-14 Inside or outside | (a) Y (b) N |
| FQ-15 Kinds of site | (a) N (b) N (c) Y |
| FQ-16 Who is there during the work | (a) N (b) Y (c) none (d) none |
| FQ-17 Who pays | (a) N (b) Y (c) N |
| FQ-18 Does the client direct the worker? | (a) N (b) N (c) N |
| FQ-19 Service done to or with a person? | N |
| FQ-21 Keys and the client's things | (a) Y (b) N (c) N |
| FQ-22 People per job | 1 |
| FQ-23 How the price is set | (a) Y (b) N (c) N |
| FQ-24 What this worker does about money | (a) N (b) N (c) N (d) N |
| FQ-25 Stock, fuel or parts held for the business | Y, $30 a week |
| FQ-26 Handles the client's own money? | N |
| FQ-27 Price of an average job, before GST | $75 |
| FQ-28 What a claim could be about | (a) the office fit-out: carpet, desks and fittings, $20,000 (b) ? (c) ? (d) N (e) N |
| FQ-29 Meets clients or enters a home? | N |
| FQ-30 Height, spaces and water | (a) N (b) N (c) ? (d) N (e) N (f) N |
| FQ-31 Electricity, heat and pressure | (a) N (b) ? (c) N |
| FQ-32 Equipment | (a) Y (b) ? (c) ? |
| FQ-33 Handling and footing | (a) Y (b) Y |
| FQ-34 Substances and what is left over | (a) Y (b) Y (c) Y (d) N (e) Y |
| FQ-35 Animals | (a) N (b) N |
| FQ-36 Hours and the road | (a) Y (b) N (c) N |
| FQ-37 Jobs for more than one person | (a) N (b) N |
| FQ-38 Vehicle | (a) N (b) Y (c) 1 |
| FQ-39 Training | (a) 1 (b) N |
| FQ-40 Finding people | (a) Y; 22 replies over 1 week; experienced: blank (b) not asked (c) 3 (d) not asked |
| FQ-41 What you hold today | nothing ticked |
| FQ-42 Written answers in hand | nothing ticked |

**Part B. What the sheet derives.**

| Field | Value | Marks and what it waits on |
|---|---|---|
| S-01 Role and task | Cleans offices for business clients, at their premises, alone, every weeknight for the same client. |  |
| S-02 Places | All in one State. The J rows for it are not yet read. |  |
| S-03 Client | BUSINESS, THIRD_PARTY_SITE |  |
| S-04 Work pattern | FIXED_RECURRING | SEASONAL not ticked, on the owner's estimate (P) |
| S-05 Job shape | 2 hours on site (P); travel and set-up 0.25 hours (P); 2 jobs per shift (P); shifts a week: 5; rostered paid hours a week: 20; not a timed service; start point FIRST_JOB | (P) numbers are confirmed from timed jobs or two practitioners before the counting run |
| S-09 Vulnerable people | CHILD NONE; AGED NONE; DISABILITY NONE; OTHER waits on J-05. Highest: NONE |  |
| S-10 Access and custody | ENTRY_UNOBSERVED, HOLDS_ACCESS |  |
| S-14 Hazards | Ticked: HC-01, HC-02, HC-05, HC-06, HC-07, HC-08, HC-10, HC-11, HC-14, HC-21. OPEN, held as ticked until closed (S-R15): HC-03, HC-04, HC-15 | Whole field (P) until a practitioner has read it against one real job |
| S-06 Crew | Safe minimum: SOLO (test 4). Role that must be present: none. Crew sold: 1 | Safe minimum (P) until the written J-10 answer (FQ-42 (f)) |
| S-18 Vehicle and plant | WORKER_VEHICLE | REGULATED_LOAD is UNKNOWN by Part B (a vehicle is used and FQ-34 (a), FQ-34 (d) or FQ-35 (b) is Y, or FQ-34 (a) is ?) |
| S-15 Money on site | PRICE_FIXED_BEFORE | CONTROLS_VALUE not ticked: $30 a week is not above PS-63 ($75) |
| S-11 Insured exposure | Thing worked on: the office fit-out: carpet, desks and fittings, $20,000. Property within reach: the premises and contents, ?. Held or carried: keys and codes, ?. People the service is delivered to: none. Bystanders and later users: injury. Advice relied on: none. Client information held: written. Acts on a say-so: none. Status: UNKNOWN | Figures are (P) until the broker replies; a ? is OPEN on that figure only. Status waits on the reply to F-04 |
| S-12 Worst credible outcome | FIXABLE, NOT_REDOABLE, SERIOUS_PROPERTY_OR_ENVIRONMENT, HARM_TO_PERSON | SERIOUS: a figure in FQ-28 is above PS-62 (20 average jobs, $1500); S-14 includes HC-06, HC-21 |
| S-08 Skill and credential | Skill: TRAIN_SHORT (P). Credential: UNKNOWN | Skill is confirmed by two practitioners before L-0 step 3. Credential waits on the licensing body (FQ-42 (b)) |
| S-13 Who can judge the result | CLIENT_AT_ONCE, THIRD_PARTY | QUALIFIED_ONLY is UNKNOWN (S-08 credential is UNKNOWN and FQ-12 (c) is N) |
| S-16 Labour supply | PLENTIFUL (P) | row 5: 22 replies counted over 1 week(s) is 22 a week, against PS-70 (10). Confirmed by the ad count before H-01 |
| S-17 How good people work | AS_EMPLOYEES (P) | Confirmed by the ad count, and two practitioners, before F-06 is signed |
| S-19 What the client buys | THE_BUSINESS |  |
| S-07 Business authority | UNKNOWN | No written source (FQ-42 (a)) |
| S-20 Instrument | UNKNOWN | The J-02 method has not been run (FQ-42 (d)) |
| S-21 Who can judge the work | UNKNOWN: "OWNER or NOBODY, waits on S-08 credential" | test 4 |

**The to-do list the sheet generates.**

| Item | Who | Needed before |
|---|---|---|
| Does the business need a licence, registration or approval to sell this work? | The licensing body (J-03) | Any ad |
| Does a worker need a licence, registration, ticket or qualification? | The licensing body (J-04) | L-0 step 3 and H-01 |
| Send F-04 with the S-11 list | The insurance broker | Any ad |
| Find the pay instrument and classification | The J-02 method; then the workplace regulator in writing if two remain | The counting run of the price test, and H-01 |
| What licence does the vehicle need, and is the load regulated? | The road authority (J-22) | H-01 |
| May each two-person task be done alone, and does any other task need two? | The safety regulator (J-10) | H-01 |
| Have a practitioner go through "The risks" against one real job, or watch one job; then answer the ? lines | A practitioner (SC-04 Part 3) | P-03 is written, and H-01 |
| Put a figure on what the worker holds, and on each thing a claim could be about | The owner; then the broker's reply | F-04 is sent |
| Ask two practitioners the questions in FQ-50 (b) | Two practitioners | L-0 step 3 for skill; F-06 for the rest |
| Count the competing ads as PS-59 says: one sitting | The owner | H-01 for S-16; F-06 for S-17 |

**Part C. What the sheet produces.**

| Output | Result |
|---|---|
| Engagement lane and type | Lane: none. E-02.2 does not match (the client does not direct the worker), and E-02.3 does not match (S-17 is AS_EMPLOYEES (P)). Subcontract lane open: no. Type: E-02.4 (FIXED_RECURRING). Engage as: permanent part-time on a run, 20 paid hours. |
| Hiring path | PLENTIFUL (P): 22 replies in a week |
| Check set | Right to work. History confirmation. No clearance (every S-09 group is NONE; "other groups" waits on J-05). Criminal history check: ticked (ENTRY_UNOBSERVED and HOLDS_ACCESS). Driving licence: not ticked (own car). Higher licence or load ticket: waits on S-18 REGULATED_LOAD. Client screening: "where it is required": not known; nothing on the sheet asks. |
| Trial parts and who scores them | H-06.1 does not match (waits on S-21). Rows: H-06.4 and H-06.5. Barred to a person on trial: labelled products (HC-05), dry sweeping (HC-06), the vacuum before sign-off (HC-07), sharps and waste (HC-14, HC-21), wet floors unsupervised (HC-02), working alone at night (HC-11) and alone at all before checks clear (HC-10), and, held while OPEN, any step (HC-03), untested leads (HC-04), loud kit (HC-15). Parts: STAGED at premises the owner controls; then LIVE on a real night beside a competent person, with the client and the building told (C-10, A-02.10). Scored by: a bought-in practitioner, or the owner under H-06.11. |
| Crew rule | O-08.5 (solo: job record, leave-as-found record, named back-up). O-08.6 (lone-worker routine: HC-10, HC-11, ENTRY_UNOBSERVED). O-08.10 (HC-06 and HC-11 ticked, HC-03 and HC-04 held as ticked, SOLO). Rostered as: one. |
| Quality stack | O-09.1, with the C-09 review meeting in place of ratings for business clients. O-09.4 (THIRD_PARTY: each client audit recorded against the worker). O-09.6 (condition record). |
| Cover plan | O-06.1. Table CT, one person, first 90 days: 10.0 per cent with no cover; one unit needed. Named fallback: a bought-in practitioner; then the owner; then reschedule, which a nightly contract may not allow. |
| Consistency rule | O-11.1 (THE_BUSINESS): same worker by default, a named back-up who has done each site, and the PS-27 ceiling. |

What else the sheet switches on: A-02.10 (the building manager's permission, THIRD_PARTY_SITE); P-04; the lone-worker routine; O-08.10; O-01.1 run; the on-call number staffed through the night shift (O-14.3, HC-11); backlog F-24 (keys held), F-25 and P-12, P-14. The stop rule on P-01 is not switched on. A-02.4 waits on S-07.

**The first two weeks.**

1. Day 1. F-01 Parts A, B and C.
2. Day 1. F-02 rough: two sites a night, twenty paid hours, the going local rate. The night rate cannot be known until the instrument is found (FQ-46 (b)), so mark that line "waits on S-20".
3. Days 1 to 3. Put figures on the two "?" lines of FQ-28: ask a prospective client what a lost master key and a re-key would cost. Then send F-04.
4. Days 1 to 3. SC-04 Part 3 to the licensing body and the safety regulator (may one person clean alone at night?), and to the road authority (chemicals in a private car). Start the J-02 method. Log on F-03.
5. Days 2 to 7. Ask one prospective client for their contractor rules: screening, induction, insurance levels, audits. Nothing on F-01 prompts this; do it anyway.
6. Days 3 to 8. Two practitioners: FQ-50 (b); one reads "The risks" against a real site.
7. Day 5. Count competing ads (PS-59).
8. As answers arrive. Fill F-01 again. F-02 counting run with the night rate.
9. Week 2. F-06. F-05. P-03 with the lone-worker routine and a row per hazard code. The key register (F-24) before any key is accepted.
10. Week 2. P-02 as a contract with the review meeting (C-09). First hire only after a signed contract gives PS-03 of booked work: SC-01 onward.

**Where the core was silent or gave an odd result.**

- A business client's own screening and induction rules are read by the check set ("where it is required") and asked for nowhere. FQ-42 (h) covers funders and head contractors only.
- The night rate is the largest unknown in the price, and the rough run has no line for it until the instrument is found.
- The cleaner's private car carrying chemicals gives REGULATED_LOAD UNKNOWN and a road-authority question, yet the same car needs no licence sighting.
- O-06.1 ends in "reschedule". A nightly contract clean cannot be moved to next week. O-06.9 (a visit never left unattended) is only for harm to a person. The core has no cover rule for a contract with a service level.
- The safe minimum is SOLO by test 4 for lone night work. The HC entry for HC-11 says "Ask" under second person. O-08.10 sends the question, and the to-do list holds H-01 until the J-10 answer; until then the SOLO result is an estimate.
- THE_BUSINESS gives a rule about the share of recurring revenue one worker serves. With two contracts and one worker that share is all of it on day one, and the rule can only be met by growing.

## 6. Furniture removals (a crew with two roles)

A two-person crew moves the contents of a home in a truck the business owns, one job a day, charged by the hour. The driver drives, holds the keys and takes payment. The offsider carries. FQ-22 (a) is N, so each is its own role and its own sheet. The owner does not know the truck's licence class, how much of a move is outdoors, or whether the truck has a powered tail lift. Test ads: three replies for the driver, thirty for the offsider.

### Role sheet: driver

**Part A. The owner's answers.** A "?" is "I do not know yet". Money figures are made up for the example.

| Question | Answer |
|---|---|
| FQ-01 The role in one sentence | Loads, drives and unloads household furniture and goods for households, between their homes, with one offsider, once. |
| FQ-02 How clients come back | (a) N (b) N (c) N (d) Y (e) N |
| FQ-03 Booking | (a) Y (b) N (c) Y |
| FQ-04 Quiet season | ? |
| FQ-05 Work outside | (a) ? (b) more than half the jobs |
| FQ-06 Hours on site per job | 4 to 8 |
| FQ-07 Paid travel and set-up per job (hours) | 1 |
| FQ-08 Jobs per worker per shift | 1 to 1 |
| FQ-09 Shifts and paid hours a week | (a) 5 (b) 38 |
| FQ-10 Sold as a length of time? | N |
| FQ-11 Where the day starts | 2 |
| FQ-12 Who can judge the result | (a) Y (b) N (c) N (d) N |
| FQ-13 Places | All in one State. The J rows for it are not yet read. |
| FQ-14 Inside or outside | (a) Y (b) Y |
| FQ-15 Kinds of site | (a) Y (b) N (c) Y |
| FQ-16 Who is there during the work | (a) Y (b) Y (c) Y (d) Y |
| FQ-17 Who pays | (a) Y (b) N (c) N |
| FQ-18 Does the client direct the worker? | (a) N (b) N (c) N |
| FQ-19 Service done to or with a person? | N |
| FQ-21 Keys and the client's things | (a) Y (b) Y (c) Y |
| FQ-22 People per job | 2 (a) N (b) Y, the driver |
| FQ-23 How the price is set | (a) N (b) N (c) Y |
| FQ-24 What this worker does about money | (a) N (b) Y (c) Y (d) N |
| FQ-25 Stock, fuel or parts held for the business | Y, $400 a week |
| FQ-26 Handles the client's own money? | N |
| FQ-27 Price of an average job, before GST | $900 |
| FQ-28 What a claim could be about | (a) the household's furniture and goods, $80,000 (b) $10,000 (c) the same goods, $80,000 (d) N (e) N |
| FQ-29 Meets clients or enters a home? | Y |
| FQ-30 Height, spaces and water | (a) N (b) N (c) Y (d) N (e) N (f) N |
| FQ-31 Electricity, heat and pressure | (a) N (b) ? (c) N |
| FQ-32 Equipment | (a) ? (b) not asked (c) not asked |
| FQ-33 Handling and footing | (a) Y (b) Y |
| FQ-34 Substances and what is left over | (a) N (b) N (c) N (d) N (e) N |
| FQ-35 Animals | (a) Y (b) N |
| FQ-36 Hours and the road | (a) N (b) N (c) Y |
| FQ-37 Jobs for more than one person | (a) Y, 2 (b) N |
| FQ-38 Vehicle | (a) Y (b) N (c) 2 |
| FQ-39 Training | (a) 4 (b) N |
| FQ-40 Finding people | (a) Y; 3 replies over 1 week; experienced: blank (b) not asked (c) 3 (d) not asked |
| FQ-41 What you hold today | nothing ticked |
| FQ-42 Written answers in hand | nothing ticked |

**Part B. What the sheet derives.**

| Field | Value | Marks and what it waits on |
|---|---|---|
| S-01 Role and task | Loads, drives and unloads household furniture and goods for households, between their homes, with one offsider, once. |  |
| S-02 Places | All in one State. The J rows for it are not yet read. |  |
| S-03 Client | HOUSEHOLD, THIRD_PARTY_SITE |  |
| S-04 Work pattern | BOOKED | SEASONAL is OPEN (FQ-04 is ?); WEATHER_STOPPED is OPEN (FQ-05 (a) is ?) |
| S-05 Job shape | 8 hours on site (P); travel and set-up 1 hours (P); 1 jobs per shift (P); shifts a week: 5; rostered paid hours a week: 38; not a timed service; start point DEPOT | (P) numbers are confirmed from timed jobs or two practitioners before the counting run |
| S-09 Vulnerable people | CHILD INCIDENTAL; AGED INCIDENTAL; DISABILITY INCIDENTAL; OTHER waits on J-05. Highest: INCIDENTAL |  |
| S-10 Access and custody | ENTRY_OBSERVED, ENTRY_UNOBSERVED, GROUNDS, GROUNDS_UNOBSERVED, HOLDS_ACCESS, CUSTODY |  |
| S-14 Hazards | Ticked: HC-01, HC-02, HC-03, HC-08, HC-09, HC-12, HC-13. OPEN, held as ticked until closed (S-R15): HC-04, HC-07 | Whole field (P) until a practitioner has read it against one real job |
| S-06 Crew | Safe minimum: CREW of 2 (test 3: FQ-37 (a)). Role that must be present: the driver. Crew sold: 2 | Safe minimum (P) until the written J-10 answer (FQ-42 (f)) |
| S-18 Vehicle and plant | BUSINESS_VEHICLE_OR_PLANT | HIGHER_LICENCE_CLASS is UNKNOWN (FQ-38 (c) is 2; no road authority answer) |
| S-15 Money on site | TAKES_PAYMENT, TIME_RECORD_SETS_PRICE | CONTROLS_VALUE not ticked: $400 a week is not above PS-63 ($900) |
| S-11 Insured exposure | Thing worked on: the household's furniture and goods, $80,000. Property within reach: the premises and contents, $10,000. Held or carried: keys and codes, goods, vehicles or animals, money, the same goods, $80,000. People the service is delivered to: none. Bystanders and later users: injury. Advice relied on: none. Client information held: written. Acts on a say-so: written. Status: UNKNOWN | Figures are (P) until the broker replies; a ? is OPEN on that figure only. Status waits on the reply to F-04 |
| S-12 Worst credible outcome | FIXABLE, NOT_REDOABLE, SERIOUS_PROPERTY_OR_ENVIRONMENT, HARM_TO_PERSON | SERIOUS: a figure in FQ-28 is above PS-62 (20 average jobs, $18000) |
| S-08 Skill and credential | Skill: TRAIN_LONG (P). Credential: UNKNOWN | Skill is confirmed by two practitioners before L-0 step 3. Credential waits on the licensing body (FQ-42 (b)) |
| S-13 Who can judge the result | CLIENT_AT_ONCE | QUALIFIED_ONLY is UNKNOWN (S-08 credential is UNKNOWN and FQ-12 (c) is N) |
| S-16 Labour supply | SCARCE (P) | row 4: 3 replies counted over 1 week(s) is 3 a week, against PS-70 (10). Confirmed by the ad count before H-01 |
| S-17 How good people work | AS_EMPLOYEES (P) | Confirmed by the ad count, and two practitioners, before F-06 is signed |
| S-19 What the client buys | ONE_OFF |  |
| S-07 Business authority | UNKNOWN | No written source (FQ-42 (a)) |
| S-20 Instrument | UNKNOWN | The J-02 method has not been run (FQ-42 (d)) |
| S-21 Who can judge the work | UNKNOWN: "OWNER or NOBODY, waits on S-08 credential" | test 4 |

**The to-do list the sheet generates.**

| Item | Who | Needed before |
|---|---|---|
| Does the business need a licence, registration or approval to sell this work? | The licensing body (J-03) | Any ad |
| Does a worker need a licence, registration, ticket or qualification? | The licensing body (J-04) | L-0 step 3 and H-01 |
| Send F-04 with the S-11 list | The insurance broker | Any ad |
| Find the pay instrument and classification | The J-02 method; then the workplace regulator in writing if two remain | The counting run of the price test, and H-01 |
| What licence does the vehicle need, and is the load regulated? | The road authority (J-22) | H-01 |
| May each two-person task be done alone, and does any other task need two? | The safety regulator (J-10) | H-01 |
| Which checks apply, and to which groups? | The screening body (J-05) | H-01 |
| Estimate the quiet season; then confirm it | The owner; two practitioners | F-06 is signed |
| Work out how much of a job, and how many jobs, are outside | The owner | Stage C |
| Have a practitioner go through "The risks" against one real job, or watch one job; then answer the ? lines | A practitioner (SC-04 Part 3) | P-03 is written, and H-01 |
| Ask two practitioners the questions in FQ-50 (b) | Two practitioners | L-0 step 3 for skill; F-06 for the rest |
| Count the competing ads as PS-59 says: one sitting | The owner | H-01 for S-16; F-06 for S-17 |

**Part C. What the sheet produces.**

| Output | Result |
|---|---|
| Engagement lane and type | Lane: none (AS_EMPLOYEES (P)); subcontract lane open: no. Type: E-02.7. One job fills the shift and it is not a timed service, so E-02.6 does not match. Engage as: permanent, at the guaranteed shifts. |
| Hiring path | SCARCE (P): three replies in a week |
| Check set | Right to work. History confirmation. Clearance for all three groups until J-05 says none is needed. Criminal history check: ticked (ENTRY_UNOBSERVED, HOLDS_ACCESS, CUSTODY, TAKES_PAYMENT). Driving licence sighted, and driving record where J-22 allows. Higher licence on the register: not ticked, waits on S-18 HIGHER_LICENCE_CLASS. |
| Trial parts and who scores them | H-06.1 does not match (waits on S-21). H-06.3 waits on S-18. Rows: H-06.4 and H-06.5. Barred to a person on trial: the heaviest item alone (HC-01), anything off the ground, which includes the truck tray and ramp (HC-03), driving until the H-06.13 conditions are met (licence class sighted, record back, broker covers a driver on trial; the judge rides as passenger), a yard with a loose dog (HC-13), and, held while OPEN, any powered kit such as a tail lift (HC-07) and untested leads (HC-04). Parts: STAGED loading at the depot with the owner's own furniture; then LIVE on a real move beside a competent person. Scored by: a bought-in practitioner, or the owner under H-06.11. |
| Crew rule | O-08.1 (roster two; the driver must be present). O-08.3 (S-06 test 3: a two-person lift). O-08.10 does not apply. Rostered as: two. |
| Quality stack | O-09.1. O-09.6 (condition record of the goods before loading, signed by the client). |
| Cover plan | O-06.1. O-06.7 (equipment bench: a hire account for a truck). O-06.11: spare person for the driver; at L-0 a bench driver, then a subcontractor business that has passed E-03, then rescheduling. Table CT, two people, first 90 days: 19.0 per cent of days short with no cover, 1.0 per cent with one unit. |
| Consistency rule | O-11.3 (ONE_OFF). |

What else the sheet switches on: A-02.10 (building managers, THIRD_PARTY_SITE); P-04; the stop rule on P-01 (HC-09; WEATHER_STOPPED is OPEN); O-01.2; O-12 rows for TAKES_PAYMENT and TIME_RECORD_SETS_PRICE; backlog F-24, F-25, P-12, P-14.

### Role sheet: offsider

**Part A. The owner's answers.** A "?" is "I do not know yet". Money figures are made up for the example.

A copy of the driver's Part A, with only the ● questions answered again. FQ-21 is shown because the last line of FQ-40 caught a difference there. Every other answer stands.

| Question | Answer |
|---|---|
| FQ-01 The role in one sentence | Carries, loads and unloads household furniture and goods for households, between their homes, with the driver, once. |
| FQ-09 Shifts and paid hours a week | (a) 5 (b) 38 |
| FQ-11 Where the day starts | 2 |
| FQ-21 Keys and the client's things | (a) N (b) Y (c) N |
| FQ-22 People per job | 2 (a) N (b) Y, the driver |
| FQ-24 What this worker does about money | (a) N (b) N (c) N (d) Y |
| FQ-25 Stock, fuel or parts held for the business | N |
| FQ-29 Meets clients or enters a home? | Y |
| FQ-38 Vehicle | (a) N (b) N (c) not asked |
| FQ-39 Training | (a) 1 (b) N |
| FQ-40 Finding people | (a) Y; 30 replies over 1 week; experienced: blank (b) not asked (c) 3 (d) Y: FQ-21 answered again |

**Part B. What the sheet derives.**

| Field | Value | Marks and what it waits on |
|---|---|---|
| S-01 Role and task | Carries, loads and unloads household furniture and goods for households, between their homes, with the driver, once. |  |
| S-02 Places | All in one State. The J rows for it are not yet read. |  |
| S-03 Client | HOUSEHOLD, THIRD_PARTY_SITE |  |
| S-04 Work pattern | BOOKED | SEASONAL is OPEN (FQ-04 is ?); WEATHER_STOPPED is OPEN (FQ-05 (a) is ?) |
| S-05 Job shape | 8 hours on site (P); travel and set-up 1 hours (P); 1 jobs per shift (P); shifts a week: 5; rostered paid hours a week: 38; not a timed service; start point DEPOT | (P) numbers are confirmed from timed jobs or two practitioners before the counting run |
| S-09 Vulnerable people | CHILD INCIDENTAL; AGED INCIDENTAL; DISABILITY INCIDENTAL; OTHER waits on J-05. Highest: INCIDENTAL |  |
| S-10 Access and custody | ENTRY_OBSERVED, ENTRY_UNOBSERVED, GROUNDS, GROUNDS_UNOBSERVED, CUSTODY |  |
| S-14 Hazards | Ticked: HC-01, HC-02, HC-03, HC-08, HC-09, HC-12, HC-13. OPEN, held as ticked until closed (S-R15): HC-04, HC-07 | Whole field (P) until a practitioner has read it against one real job |
| S-06 Crew | Safe minimum: CREW of 2 (test 3: FQ-37 (a)). Role that must be present: the driver. Crew sold: 2 | Safe minimum (P) until the written J-10 answer (FQ-42 (f)) |
| S-18 Vehicle and plant | NONE |  |
| S-15 Money on site | NO_MONEY_ROLE |  |
| S-11 Insured exposure | Thing worked on: the household's furniture and goods, $80,000. Property within reach: the premises and contents, $10,000. Held or carried: goods, vehicles or animals, the same goods, $80,000. People the service is delivered to: none. Bystanders and later users: injury. Advice relied on: none. Client information held: written. Acts on a say-so: written. Status: UNKNOWN | Figures are (P) until the broker replies; a ? is OPEN on that figure only. Status waits on the reply to F-04 |
| S-12 Worst credible outcome | FIXABLE, NOT_REDOABLE, SERIOUS_PROPERTY_OR_ENVIRONMENT, HARM_TO_PERSON | SERIOUS: a figure in FQ-28 is above PS-62 (20 average jobs, $18000) |
| S-08 Skill and credential | Skill: TRAIN_SHORT (P). Credential: UNKNOWN | Skill is confirmed by two practitioners before L-0 step 3. Credential waits on the licensing body (FQ-42 (b)) |
| S-13 Who can judge the result | CLIENT_AT_ONCE | QUALIFIED_ONLY is UNKNOWN (S-08 credential is UNKNOWN and FQ-12 (c) is N) |
| S-16 Labour supply | PLENTIFUL (P) | row 5: 30 replies counted over 1 week(s) is 30 a week, against PS-70 (10). Confirmed by the ad count before H-01 |
| S-17 How good people work | AS_EMPLOYEES (P) | Confirmed by the ad count, and two practitioners, before F-06 is signed |
| S-19 What the client buys | ONE_OFF |  |
| S-07 Business authority | UNKNOWN | No written source (FQ-42 (a)) |
| S-20 Instrument | UNKNOWN | The J-02 method has not been run (FQ-42 (d)) |
| S-21 Who can judge the work | UNKNOWN: "OWNER or NOBODY, waits on S-08 credential" | test 4 |

**The to-do list the sheet generates.**

| Item | Who | Needed before |
|---|---|---|
| Does the business need a licence, registration or approval to sell this work? | The licensing body (J-03) | Any ad |
| Does a worker need a licence, registration, ticket or qualification? | The licensing body (J-04) | L-0 step 3 and H-01 |
| Send F-04 with the S-11 list | The insurance broker | Any ad |
| Find the pay instrument and classification | The J-02 method; then the workplace regulator in writing if two remain | The counting run of the price test, and H-01 |
| May each two-person task be done alone, and does any other task need two? | The safety regulator (J-10) | H-01 |
| Which checks apply, and to which groups? | The screening body (J-05) | H-01 |
| Estimate the quiet season; then confirm it | The owner; two practitioners | F-06 is signed |
| Work out how much of a job, and how many jobs, are outside | The owner | Stage C |
| Have a practitioner go through "The risks" against one real job, or watch one job; then answer the ? lines | A practitioner (SC-04 Part 3) | P-03 is written, and H-01 |
| Ask two practitioners the questions in FQ-50 (b) | Two practitioners | L-0 step 3 for skill; F-06 for the rest |
| Count the competing ads as PS-59 says: one sitting | The owner | H-01 for S-16; F-06 for S-17 |

**Part C. What the sheet produces.**

| Output | Result |
|---|---|
| Engagement lane and type | Lane: none. Type: E-02.7. Engage as: permanent, at the guaranteed shifts. |
| Hiring path | PLENTIFUL (P): thirty replies in a week |
| Check set | Right to work. History confirmation. Clearances until J-05 says none is needed. Criminal history check: ticked (ENTRY_UNOBSERVED, CUSTODY). No driving licence check: S-18 is NONE. |
| Trial parts and who scores them | Rows: H-06.4 and H-06.5, with the same barred tasks as the driver apart from driving. Parts: STAGED, then LIVE. Scored by: a bought-in practitioner, or the owner under H-06.11. |
| Crew rule | O-08.1 and O-08.3, as for the driver. |
| Quality stack | O-09.1. O-09.6. |
| Cover plan | O-06.1. O-06.11 names the driver only; the offsider's cover is the general order. |
| Consistency rule | O-11.3. |

What else the sheet switches on: as for the driver, less F-24 and F-25. O-12.1 only (NO_MONEY_ROLE). One price test covers both roles (A-01.5).

**The first two weeks.**

1. Day 1. F-01 for the driver, Parts A, B and C. Then the offsider: copy Part A, answer the ● questions again, run Parts B and C.
2. Day 1. F-02 rough, one test for the crew of two (A-01.5), one job a day.
3. Day 1. Look at the truck's plate and papers, then ask the road authority (J-22) what licence class it needs. The driver ad, the check set and the trial all wait on that one answer.
4. Days 1 to 3. F-04 to a broker: goods in custody and in transit are the large line, and so is a driver on trial. SC-04 Part 3 to the licensing body, the screening body and the safety regulator. Start the J-02 method. Log on F-03.
5. Days 2 to 7. Two practitioners: FQ-50 (b). Ride on one move. That settles how much is outdoors (FQ-05 (a)), the tail lift (FQ-32) and what crews stand on.
6. Day 5. Count competing ads for both roles (PS-59). Decide the quiet-season question.
7. As answers arrive. Fill both sheets again. F-02 counting run when S-20 is settled for both roles.
8. Week 2. F-06 for each role. F-05, one standard for the crew, with the per-person lift limit. P-03 and P-01.
9. Week 2. Plan the order of hiring. The driver is SCARCE and must be present on every job, so the driver is hired first and the first offsider second; O-06.11 asks for a named fallback for the driver.
10. After PS-03 of booked work: SC-01 for the driver, then the offsider; SC-02, F-08, F-09, F-11, F-12, F-10 for each.

**Where the core was silent or gave an odd result.**

- The offsider's sheet says "role that must be present: the driver" and gives the offsider the same hazard list as the driver, vehicle hazards included, because FQ-36 (c) (loading beside the road) ticks HC-08. The list is right; the label "vehicles and traffic" makes it look copied.
- The second sheet took ten answers and then a full second pass through Parts B and C. Forty rows of Part B came out the same. The form has no "same as role one" shortcut for derived rows.
- The truck tray counts as "feet off the ground", so HC-03 is ticked and an untested person may not step onto the truck. The whole of loading is then STAGED.
- CONTROLS_VALUE is not ticked for a driver carrying a household's goods, because a fuel card for a week is worth less than one job. The mower in example 1 has it ticked. The line (PS-63) is the price of one job, so dear jobs hide real value held.
- S-17 is read once per role. The owner's impression was "employees" for both; if the ad count shows owner-drivers are the norm, the driver's lane opens and the offsider's does not, and the core does not say how a crew is run across two lanes.
- Cover for the offsider is not named. O-06.11 holds a spare only for the role that must be present, yet a two-person lift fails the same way if the offsider is away.

---

## The six services against the rules that differ

Values are from the first fill, before any outside answer. "waits" means the result waits on a field that is UNKNOWN or OPEN.

| | 1 Mowing | 2 House cleaning | 3 Electrical | 4 Tutoring | 5 Office cleaning | 6 Removals (driver / offsider) |
|---|---|---|---|---|---|---|
| Client (S-03) | HOUSEHOLD | HOUSEHOLD | HOUSEHOLD, BUSINESS | HOUSEHOLD | BUSINESS, THIRD_PARTY_SITE | HOUSEHOLD, THIRD_PARTY_SITE |
| Pattern (S-04) | FIXED_RECURRING, BOOKED, WEATHER_STOPPED | BOOKED; FIXED_RECURRING OPEN | BOOKED | FIXED_RECURRING, SEASONAL (P) | FIXED_RECURRING | BOOKED |
| Highest S-09 level | INCIDENTAL | INCIDENTAL | INCIDENTAL | CORE_ALONE | NONE | INCIDENTAL |
| Crew sold / safe minimum | 1 / SOLO | 2 / SOLO | 1 / CREW of 2 | 1 / SOLO | 1 / SOLO | 2 / CREW of 2, driver present |
| Hazard codes ticked + OPEN | 11 + 2 | 11 + 3 | 13 + 2 | 6 + 0 | 10 + 3 | 7 + 2 |
| Who can judge the work (S-21) | waits | waits | NOBODY | NOBODY | waits | waits |
| What the client buys (S-19) | THE_BUSINESS, ONE_OFF | THE_BUSINESS, ONE_OFF | ONE_OFF | THE_PERSON | THE_BUSINESS | ONE_OFF |
| Labour supply (S-16) | PLENTIFUL (P) | PLENTIFUL (P) | SCARCE (P) | PLENTIFUL (P) | PLENTIFUL (P) | SCARCE (P) / PLENTIFUL (P) |
| Subcontract lane (E-02 Part 1) | open (E-02.3) | open (E-02.3) | open (E-02.3) | open (E-02.3) | closed | closed |
| Engagement type (E-02 Part 2) | E-02.4 permanent on a run | E-02.7 permanent at guaranteed shifts | E-02.5 permanent with vehicle and tools | E-02.4 permanent on a term-time pattern, after advice | E-02.4 permanent on a run | E-02.7 / E-02.7 |
| Clearances | three groups, until J-05 | three groups, until J-05 | three groups, until J-05 | children required; two more until J-05 | none | three groups, until J-05 |
| Criminal history check | yes (value held) | yes (unobserved entry) | yes | yes, unless the clearance covers it | yes (keys, unobserved entry) | yes / yes |
| Driving licence sighted | yes | waits | yes | no | no | yes, class waits / no |
| Trial | STAGED then LIVE | STAGED then LIVE | stopped at H-06.1; later AUDITED START | stopped at H-06.1; later SIMULATED and observed sessions | STAGED then LIVE | STAGED then LIVE, driving under H-06.13 / STAGED then LIVE |
| F-13 needed at first fill | waits | waits | yes | yes | waits | waits |
| Crew rule | O-08.5, .6, .10 | O-08.1, .10 | O-08.3, .5, .6 | O-08.5, .6, .7, .10 | O-08.5, .6, .10 | O-08.1, .3 |
| Quality stack | O-09.1 | O-09.1, .6 | O-09.3, .6 | O-09.1, .5, .6, .12 | O-09.1, .4, .6 | O-09.1, .6 |
| Cover extras | equipment bench | none | equipment bench; spare for the crew | back-up the client has met | none | equipment bench; spare driver |
| Consistency rule | O-11.1, O-11.3 | O-11.1, O-11.3 | O-11.3 | O-11.2, .5, .6 | O-11.1 | O-11.3 |
| Stop rule on P-01 | yes | yes | yes | no | no | yes |
| Policies switched on | P-04 | P-04 | P-04 | P-04, P-13, P-02 section 11 | P-04 | P-04 |
| A-02 extras | none | none | nominee and ceiling wait on S-07 | client requests (J-24), reporting map (J-16) | site controller | site controller |
| To-do lines generated | 11 | 12 | 12 | 11 | 10 | 12 / 11 |

What the matrix shows. The sheet does tell the six apart where it should: who the client is, crew size, the person-as-product rules for tutoring, the qualified-judge rules for electrical work, the two lanes, and three different engagement types. It does not tell them apart on the criminal history check or P-04 (all six), on clearances (five of six read the same), or on SERIOUS_PROPERTY_OR_ENVIRONMENT (five of six). A value that is the same on nearly every sheet is not sorting anything.

On every sheet, the five outside fields (S-07 authority, S-08 credential, S-11 status, S-20 instrument, and the S-06 confirmation) were UNKNOWN at first fill, and A-02 blocked every ad until the licensing body and the broker replied. That is the design working, not a fault. It does mean that the first fortnight is the same job for every service: send five letters and find two practitioners.

---

## Test history in plain words

The playbook has been tested three times. Each test gave the same written facts about a service to two people who had not seen each other's work, asked each to fill the intake sheet, and counted how often they got the same answer. The bar set for "one owner can rely on this" was 90 in 100.

**Round 1.** Two services, pest control and car detailing, filled from the core alone.

- Agreement: 7 of 21 fields (33 in 100) and 2 of 8 outputs (25 in 100).
- What failed: a rule telling fillers to take "the most restrictive value" replaced honest unknowns with guesses; fields that take several values had no test for each value; the hazard field asked for a ranking of three; the "what the client buys" field took one value where two were true.
- What was changed: a full fix pass. Every field got a written test for each value, a counting line where numbers decide, and fifty listed defects were closed or logged.

**Round 2.** Six services not used in design: pest control, car detailing, pool servicing, gutter cleaning, locksmith call-outs and a babysitting agency.

- Agreement: 99 of 126 fields (79 in 100). On the core's eight outputs, 43 of 48 (90 in 100). On the twelve results the fillers reported, 48 of 72 (67 in 100).
- What failed: thirty of the agreed fields were the same five fields marked UNKNOWN on every sheet, which flatters the score. There was no rule for facts the owner holds but has not decided, or for what silence in the notes means. The hazard table was being read as a crew-size rule. Several words were loose enough to be read two ways.
- What was changed: eighteen repairs (RT-01 to RT-18). Two new marks, OPEN and PROVISIONAL, beside UNKNOWN. Rules for silence and for waiting. Crew size given its own five-task test. A one-person control rule for hazards that might want a second person.

**Round 3** (logged in the core as "Retest round 2"). Six more services and seven roles: dog grooming, a removal crew's driver and offsider, a handyman, commercial window cleaning, gutter cleaning and babysitting. One filler was careful and one was hurried.

- Agreement: 124 of 147 fields (84 in 100), or 135 (92 in 100) if a difference in marks alone is ignored. Outputs: 42 of 56 (75 in 100), or 46 (82 in 100) ignoring marks.
- Time: about 15 hours for the careful filler and 8 for the hurried one, for seven sheets. The hurried filler said they would have given up after the second sheet.
- What failed: the labour supply field had no test for counting ad replies, and that one gap cost six outputs. Hazard wording, "ordinary car", the money value for a crew member who handles none, and words for how often clients return were each read two ways. Usability was the larger failure: the sheet asked the owner to classify, and owners do not think in the sheet's categories. Worst, treating silence as "no" produced hazard lists that agreed with each other and were wrong.
- What was changed: sixteen rows (RT-19 to RT-34). The intake sheet was rebuilt: Part A asks plain fact questions, Part B turns the answers into field values by lookup, Part C lists the outputs. "I do not know yet" became a proper answer that generates a to-do line. A fixed line for labour supply (PS-70). A value for a crew member with no money role.

**Since round 3.** One more change, RT-35: a hazard the owner cannot yet answer for is now treated as present, for controls, induction, trial limits and the list sent to the broker, until someone who does the work says otherwise. Before that it was treated as absent.

**What has not been tested.** The current intake sheet, Parts A and B, has been filled only by the people who wrote it: by the reviser on the seven round 3 roles, and by one person on the six services in this file. No pair of fresh fillers has used it. The 45-minute target for a first fill is an estimate. Part C is still read from the core rules, which is the step the round 3 fillers found slowest, and RT-35 has not been tested at all. The agreement rates above belong to earlier versions of the sheet. The honest statement is: the sheet got better each round, never reached the bar, and its current form is unmeasured.

---

## Defects found in this pass, ranked

Ranked by the harm to an owner who follows the sheet as written. None was patched. IDs are for this list only.

| Rank | ID | Defect | Seen in | Why it matters |
|---|---|---|---|---|
| 1 | W-D01 | An unanswered safety question that feeds crew size is read as "no". FQ-31 (a), live electrical parts, is not a ◊ question: a "?" gives no OPEN code and S-06 test 2 reads only a Y. RT-35 deliberately left crew size to S-06, and S-06 has no rule for a "?". | 3 | A sheet can say SOLO for work that may be live, with no mark and no to-do line beyond the general J-10 question. |
| 2 | W-D02 | Part C is not a lookup. Each sheet needed the core open at E-02, H-06, O-06, O-08, O-09 and O-11, plus the hazard table in file 03 to work out which tasks a person on trial may not do. That last step is a judgement, and two people will list different tasks. | all | This is the slowest and least repeatable part of the sheet, and it is the part that tells the owner what to do. |
| 3 | W-D03 | Crew sold below the safe minimum. O-08.3 fixes the roster, but the price test is worked for the crew sold, and nothing asks what share of jobs need the second person. | 3 | The rough price test passes on labour the roster will not allow. |
| 4 | W-D04 | The trial swallows itself for equipment roles. The hazard entries bar an untested person from all powered kit, all labelled products, all waste and anything off the ground, a truck tray included. The STAGED part asks for a harmless stand-in for fuel. | 1, 2, 5, 6 | The LIVE part judges almost nothing; the owner must improvise, which is what the trial rules exist to prevent. |
| 5 | W-D05 | The two money lines scale the wrong way. CONTROLS_VALUE compares a week of stock with one job (PS-63); SERIOUS compares a loss with twenty jobs (PS-62). Cheap jobs trip both, dear jobs neither: the mower is ticked, the removal driver is not. HC-06 and HC-21 also tick SERIOUS for mop water and dust. | 1, 2, 5, 6 | Five of six sheets read SERIOUS and all six get a criminal history check, so neither value sorts services. |
| 6 | W-D06 | The to-do table misses things the sheet itself switches on or leaves open: F-13 where S-21 is NOBODY; a "?" on FQ-21 (a) keys, FQ-12 (d) and FQ-31 (a); a business client's own screening and contractor rules; the J-16 and J-24 reading for a service to children. | 2, 3, 4, 5 | The list is sold as "the plan for the next fortnight". An owner who works only from it misses the step that unblocks the trial. |
| 7 | W-D07 | Every household sheet reads INCIDENTAL for all three groups, and the clearance is held as needed until J-05 is read. | 1, 2, 3, 6 | Cautious, but it blocks H-01 for a lawn round on a question whose likely answer is "none", and it is the same on every sheet. |
| 8 | W-D08 | Stale statements in the core. The introduction, Known gaps and RT-33 say file 04 is out of date and that the hazard table in file 03 still differs from the core. File 03 has been brought into line and file 04 is now rebuilt. File 03's hazard table also points to "F-05 item 5", where the core says part 5. | core, file 03 | A first-time reader is told not to trust two files that are now current. |
| 9 | W-D09 | A worker who drives a private car for work is never asked for a licence. The check is tied to "a business vehicle". HC-08 is ticked for the same role. | 4, 5 | An unlicensed driver on paid time. |
| 10 | W-D10 | Two sold, safe minimum one: no rule for the day one is absent. O-08.6 is "solo" only, so the lone-worker routine is never written for a paired role. | 2 | The survivor works alone in a home with none of the solo controls. |
| 11 | W-D11 | REGULATED_LOAD is UNKNOWN for any role with a vehicle and a labelled product or fuel can. | 1, 3, 5 | A road-authority question on most sheets; the real cases are lost among them. |
| 12 | W-D12 | Cover ends in "reschedule" for a contract with a nightly service level, and names a spare only for the role that must be present on a crew. | 5, 6 | The cover plan understates what a contract client or a two-person lift needs. |
| 13 | W-D13 | HC-09 is ticked for indoor roles because carrying kit from a vehicle counts as outside, which switches the weather stop rule on for a house cleaner. HC-11 switches a staffed on-call number on for an after-school tutor. | 2, 4 | Controls that do not fit the job teach the owner to skip controls. |
| 14 | W-D14 | A second role repeats the whole of Parts B and C though most rows are the same, and S-17 is read per role with no rule for a crew split across two lanes. | 6 | Time, and an unanswered question if the driver market turns out to be owner-drivers. |
| 15 | W-D15 | E-02.4 has no hours floor and E-02.7 has (PS-03). A twelve-hour run is offered without comment. | 4 | Unclear whether a small run is allowed or was overlooked. |
| 16 | W-D16 | Cost of the RT-35 fix: an OPEN code adds a P-03 row, an induction item and a trial bar for a hazard that may not exist. The rules that read S-14 (H-06.4, O-08.10, the F-10 items) still say "a code on S-14" and rely on S-R15 to bring OPEN codes in. | all | Safe, but more paper on day one, and a reader of one rule alone will not know OPEN codes count. |

What held up. Part A could be answered in plain words for all six services, including the two the sheet was hardest on before (a crew with two roles, and a service to children). "I do not know yet" worked as an answer every time it was used, and each one that Part B has a row for landed on the to-do list with a name and a deadline. The blocks did their job: on no sheet could an ad go out before the licence and insurance answers, and on the two sheets where nobody in the business can judge the work, the trial stopped and pointed to F-13.
