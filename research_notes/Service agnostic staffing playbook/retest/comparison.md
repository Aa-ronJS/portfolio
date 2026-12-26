# Retest: comparison of filler A and filler B

Judged 26 December 2026 against `service_facts.md`, `filler_A.md`, `filler_B.md` and files 01 to 03 of the playbook as they stood before the retest repair. File 04 was ignored.

## How this was scored

- **Fields.** 21 per service, 126 in all. A field agrees when both fillers wrote the same values, the same ticks and the same UNKNOWN marks. Different wording of the same content (S-01, the S-11 list) is agreement. A tick against "UNKNOWN on that test" is a difference.
- **Outputs.** The fillers each reported twelve derived results per service (72 in all): order of work, price test, permission to trade, engagement, hiring path, check set and step variants, trial, worker deal, client promise, operating rules, risk controls, ladder rung. The core's own list ("What the sheet produces") has eight, so a second count is given on those eight (48 in all). An output agrees when the same rules are switched on, off or left pending.
- **Quotes** in the "wording that allowed it" columns are from 01 Core playbook unless marked 03.

## Verdict

**Fail.**

| Measure | Result | Bar |
|---|---|---|
| Fields agreed | 99 of 126 (79 in 100) | 90 in 100 |
| Outputs agreed, twelve reported | 48 of 72 (67 in 100) | 90 in 100 |
| Outputs agreed, the core's eight | 43 of 48 (90 in 100, by rounding: 89.6) | 90 in 100 |
| Agreed results that are wrong on the facts | 6 kinds, across 17 sheets | None unexplained |
| UNKNOWN that is a failure of the tests, not an outside lookup | S-16 and S-17 on six sheets; S-04 SEASONAL on six; S-08 skill on four; S-21 on at least one; HC-22 on eleven of twelve fills | None |

The previous round scored 7 of 21 fields and 2 of 8 outputs on two services. This round is much closer, but 30 of the 99 agreed fields are five fields (S-07, S-16, S-17, S-20, S-21) that both fillers wrote UNKNOWN on every sheet. Agreement on those shows the tests block the same way. It does not show they produce the same answer.

| Service | Fields agreed | Outputs agreed (of 12) | Outputs agreed (core's 8) |
|---|---|---|---|
| 1 Pest control | 17 of 21 | 8 | 8 |
| 2 Mobile car detailing | 17 of 21 | 8 | 7 |
| 3 Pool servicing | 17 of 21 | 9 | 7 |
| 4 Gutter cleaning | 16 of 21 | 8 | 6 |
| 5 Locksmith call-outs | 17 of 21 | 8 | 8 |
| 6 Babysitting agency | 15 of 21 | 7 | 7 |
| **All six** | **99 of 126** | **48 of 72** | **43 of 48** |

Fields that differed, by how often: S-14 (6 services), S-12 (6), S-10 (4), S-15 (4), S-03 (3), S-04 (2), S-13 (1), S-19 (1). S-12 never differed on its own: every S-12 difference was carried in from S-10, S-11 or S-14.

---

## 1. Pest control

### Fields

| ID | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| S-01 | Sentence, all slots | Same content | Agree | |
| S-02 | State X | State X | Agree | |
| S-03 | HOUSEHOLD, BUSINESS; UNKNOWN on THIRD_PARTY_SITE | HOUSEHOLD, BUSINESS; THIRD_PARTY_SITE no | Differ | "premises controlled by someone who is neither you nor the client who pays": "controlled" is not defined for a rented shop. S-R3 "Not knowing is always UNKNOWN" against S-R8 "answer yes only if it counts": neither says what silence means. |
| S-04 | BOOKED; UNKNOWN on SEASONAL | Same | Agree | |
| S-05 | 1.5 h, 5 jobs, rest missing, HOME | Same | Agree | |
| S-09 | INCIDENTAL for all three | Same | Agree | |
| S-10 | ENTRY_OBSERVED, ENTRY_UNOBSERVED, HOLDS_ACCESS | Same | Agree | |
| S-14 | HC-05, 08, 10, 12, 13; UNKNOWN on HC-01, 06, 07, 11, 17, 21, 22 | HC-01, 05, 08, 10, 12, 13, 21; UNKNOWN on HC-22 | Differ | "UNKNOWN when: You cannot list the tasks or the kit" gives no rule for a kit list that is thin. "fume", "pressurised system", "can leave the site" are undefined. HC-11 and HC-22 read "the instrument" while S-20 is UNKNOWN. |
| S-06 | SOLO (marked provisional), none, 1 | SOLO, none, 1 | Agree | |
| S-18 | BUSINESS_VEHICLE_OR_PLANT; UNKNOWN on both ▲ tests | Same | Agree | |
| S-15 | PRICE_FIXED_BEFORE; UNKNOWN on PRICED_ON_SITE and CONTROLS_VALUE | PRICE_FIXED_BEFORE, PRICED_ON_SITE; UNKNOWN on CONTROLS_VALUE | Differ | "Does the worker scope, quote or change the price of any job on site?": "scope" is undefined, and "suggests extra treatment" fits it or not by taste. |
| S-11 | Same six lines, no values, status UNKNOWN | Same | Agree | |
| S-12 | FIXABLE, NOT_REDOABLE, HARM_TO_PERSON; UNKNOWN on SERIOUS | All four ticked | Differ | Carried from S-14: "S-14 includes HC-06, HC-17 or HC-21". |
| S-08 | UNKNOWN, UNKNOWN | Same | Agree | |
| S-13 | CLIENT_LATER; UNKNOWN on QUALIFIED_ONLY | Same | Agree | |
| S-16 | UNKNOWN | UNKNOWN | Agree | |
| S-17 | UNKNOWN | UNKNOWN | Agree | |
| S-19 | ONE_OFF, THE_BUSINESS | Same | Agree | |
| S-07 | UNKNOWN | UNKNOWN | Agree | |
| S-20 | UNKNOWN | UNKNOWN | Agree | |
| S-21 | UNKNOWN | UNKNOWN | Agree | |

### Outputs

| Output | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| Order of work | Rough run treated as blocked | Same | Agree | |
| Price test | V, H, K in symbols; no band | Same | Agree | |
| Permission to trade | A-02.10 unknown; A-02.4 applies | A-02.10 does not apply; A-02.4 pending | Differ | Carried from S-03. A-02.4 "S-07 is not NONE": UNKNOWN is literally not NONE. |
| Engagement | Lane pending S-17; E-02.4 | Same | Agree | |
| Hiring path | UNKNOWN | Pending | Agree | |
| Check set and variants | No physical questions | Physical questions for HC-01 | Differ | Carried from S-14 (HC-01). |
| Trial | Not derivable; STAGED for barred tasks | Same, with an OWNER branch | Agree | |
| Worker deal | W-02 fixed shifts; W-04 | Same | Agree | |
| Client promise | C-03 (b) and (c), C-07, C-09 | Same | Agree | |
| Operating rules | O-12.2 unknown; O-14.3 unknown | O-12.2 on; O-14.3 not listed | Differ | Carried from S-15 and S-14 (HC-11). |
| Risk controls | R-08, R-11 unknown | R-08, R-11 on | Differ | Carried from S-15 and S-12. |
| Ladder rung | L-0 | L-0 | Agree | |

---

## 2. Mobile car detailing

### Fields

| ID | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| S-01 | Sentence | Same content | Agree | |
| S-02 | State X | State X | Agree | |
| S-03 | HOUSEHOLD, BUSINESS, THIRD_PARTY_SITE | Same | Agree | |
| S-04 | BOOKED, WEATHER_STOPPED; UNKNOWN on FIXED_RECURRING and SEASONAL | FIXED_RECURRING, BOOKED, WEATHER_STOPPED; UNKNOWN on SEASONAL | Differ | "Does any client hold a standing booking: the same day and time each week, fortnight or month, with no end date?" The plan says "monthly regulars" and the test has no rule for a regular who may re-book each time. |
| S-05 | 4 h, 2 jobs, HOME | Same | Agree | |
| S-09 | INCIDENTAL for all three | Same | Agree | |
| S-10 | HOLDS_ACCESS; UNKNOWN on GROUNDS, GROUNDS_UNOBSERVED, CUSTODY | GROUNDS, GROUNDS_UNOBSERVED, HOLDS_ACCESS, CUSTODY | Differ | Terms, Present adult: "on the premises for the whole job and is able to notice". Nothing says how to answer when the plan is silent on who stays. "Outside on the client's land" does not cover a third party's land. |
| S-14 | HC-01, 02, 07, 08, 09, 10, 12, 17, 21; UNKNOWN on HC-04, 05, 11, 15, 22 | Adds HC-04; UNKNOWN on HC-05, 22 | Differ | "use powered tools or leads in a wet area": power source not in the plan. HC-11 and HC-15 answered UNKNOWN by one and no by the other on silence. |
| S-06 | SOLO, none, 1 | Same | Agree | |
| S-18 | BUSINESS_VEHICLE_OR_PLANT; UNKNOWN on both ▲ | Same | Agree | |
| S-15 | PRICE_FIXED_BEFORE; UNKNOWN on CONTROLS_VALUE | Same | Agree | |
| S-11 | Five lines, status UNKNOWN | Same | Agree | |
| S-12 | FIXABLE, SERIOUS, HARM; UNKNOWN on NOT_REDOABLE | All four ticked | Differ | Carried from S-10: "S-10 includes ENTRY_OBSERVED, ENTRY_UNOBSERVED or CUSTODY". |
| S-08 | TRAIN_LONG; UNKNOWN | Same | Agree | |
| S-13 | CLIENT_AT_ONCE; UNKNOWN on QUALIFIED_ONLY | Same | Agree | |
| S-16 | UNKNOWN | UNKNOWN | Agree | |
| S-17 | UNKNOWN | UNKNOWN | Agree | |
| S-19 | ONE_OFF, THE_BUSINESS | Same | Agree | |
| S-07 | UNKNOWN | UNKNOWN | Agree | |
| S-20 | UNKNOWN | UNKNOWN | Agree | |
| S-21 | UNKNOWN | UNKNOWN | Agree | |

### Outputs

| Output | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| Order of work | As service 1, plus site controller | Same | Agree | |
| Price test | Symbols | Same | Agree | |
| Permission to trade | A-02.10 applies, A-02.6 live | Same | Agree | |
| Engagement | E-02.4, lane pending | Same | Agree | |
| Hiring path | UNKNOWN | Pending | Agree | |
| Check set and variants | Criminal history check on; physical HC-01, 07, 09 | Same | Agree | |
| Trial | OWNER branch: STAGED then LIVE | Same | Agree | |
| Worker deal | Fixed shifts | Fixed run and fixed shifts | Differ | Carried from S-04 (FIXED_RECURRING). |
| Client promise | C-03 (a); (c) unknown | C-03 (a) and (c) | Differ | Carried from S-12 (NOT_REDOABLE). |
| Operating rules | O-01.1 unknown; O-09.6 unknown | O-01.1 on; O-09.6 on | Differ | Carried from S-04 and S-12. |
| Risk controls | R-06b unknown | R-06b on | Differ | Carried from S-10 (CUSTODY). |
| Ladder rung | L-0 | L-0 | Agree | |

---

## 3. Pool servicing

### Fields

| ID | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| S-01 | Sentence | Same content | Agree | |
| S-02 | State X | State X | Agree | |
| S-03 | HOUSEHOLD | HOUSEHOLD | Agree | |
| S-04 | FIXED_RECURRING, WEATHER_STOPPED; UNKNOWN on SEASONAL | Same | Agree | |
| S-05 | 0.75 h, 10 jobs, DEPOT | Same | Agree | |
| S-09 | INCIDENTAL for all three | Same | Agree | |
| S-10 | GROUNDS_UNOBSERVED; UNKNOWN on GROUNDS and HOLDS_ACCESS | GROUNDS, GROUNDS_UNOBSERVED | Differ | Terms, Counts: "at least the share of jobs in PS-52". The plan says "usually nobody home" and nothing says how a word such as "usually" is read against a share. HOLDS_ACCESS: silence on whether the gate is locked. |
| S-14 | HC-05, 08, 09, 10, 18; UNKNOWN on ten codes | HC-01, 02, 05, 08, 09, 10, 12, 18, 21; UNKNOWN on HC-22 | Differ | As service 1. Ten UNKNOWN against one: the field has no rule for silence. |
| S-06 | CREW of 2, none, 2 | Same | Agree (wrong: see below) | |
| S-18 | BUSINESS_VEHICLE_OR_PLANT; UNKNOWN on both ▲ | Same | Agree | |
| S-15 | PRICE_FIXED_BEFORE; UNKNOWN on CONTROLS_VALUE and TIME_RECORD_SETS_PRICE | PRICE_FIXED_BEFORE; UNKNOWN on CONTROLS_VALUE | Differ | "Is the bill or the claim worked out from hours or units that the worker records?" No rule for a plan that states how the client pays and not how the amount is set. |
| S-11 | Six lines, status UNKNOWN | Five lines, status UNKNOWN | Agree | |
| S-12 | FIXABLE, HARM; UNKNOWN on SERIOUS | FIXABLE, SERIOUS, HARM | Differ | Carried from S-14 (HC-21). |
| S-08 | TRAIN_LONG; UNKNOWN | Same | Agree | |
| S-13 | CLIENT_LATER; UNKNOWN on QUALIFIED_ONLY | Same | Agree | |
| S-16 | UNKNOWN | UNKNOWN | Agree | |
| S-17 | UNKNOWN | UNKNOWN | Agree | |
| S-19 | THE_BUSINESS | THE_BUSINESS | Agree | |
| S-07 | UNKNOWN | UNKNOWN | Agree | |
| S-20 | UNKNOWN | UNKNOWN | Agree | |
| S-21 | UNKNOWN | UNKNOWN | Agree | |

### Outputs

| Output | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| Order of work | As service 1 | Same | Agree | |
| Price test | H doubled for a crew of two | Same | Agree (wrong) | |
| Permission to trade | A-02.1 to A-02.9 | Same | Agree | |
| Engagement | E-02.4 | E-02.4 | Agree | |
| Hiring path | UNKNOWN | Pending | Agree | |
| Check set and variants | Criminal history check UNKNOWN; no physical questions | Check not switched, third limb undetermined; physical HC-01, HC-09 | Differ | Carried from S-10 (HOLDS_ACCESS) and S-14. H-05.13 "the highest S-09 level is INCIDENTAL and no clearance already covers it" cannot be answered before J-05. |
| Trial | OWNER branch | Same | Agree | |
| Worker deal | Fixed run, stop pay | Same | Agree | |
| Client promise | C-03 (b) | Same | Agree | |
| Operating rules | O-12.5 unknown | Not listed | Differ | Carried from S-15. |
| Risk controls | R-06, R-11 unknown | R-06 off, R-11 on | Differ | Carried from S-10 and S-12. |
| Ladder rung | L-0 | L-0 | Agree | |

---

## 4. Gutter cleaning

### Fields

| ID | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| S-01 | Sentence | Same content | Agree | |
| S-02 | State X | State X | Agree | |
| S-03 | HOUSEHOLD | HOUSEHOLD | Agree | |
| S-04 | BOOKED, WEATHER_STOPPED; UNKNOWN on SEASONAL | Same | Agree | |
| S-05 | 2 h, 4 jobs, DEPOT | Same | Agree | |
| S-09 | INCIDENTAL for all three | Same | Agree | |
| S-10 | GROUNDS, GROUNDS_UNOBSERVED | Same | Agree | |
| S-14 | HC-01, 03, 07, 08, 09, 12, 14; UNKNOWN on eight codes | HC-01, 02, 03, 04, 07, 08, 09, 12, 21; UNKNOWN on HC-22 | Differ | "waste" in HC-14 against "waste" in HC-21. "within reach of overhead or buried services" for roof work. Silence rule missing, as service 1. |
| S-06 | CREW of 2, none, 2 | Same | Agree | |
| S-18 | BUSINESS_VEHICLE_OR_PLANT; UNKNOWN on both ▲ | Same | Agree | |
| S-15 | PRICE_FIXED_BEFORE; UNKNOWN on TAKES_PAYMENT and CONTROLS_VALUE | PRICE_FIXED_BEFORE; UNKNOWN on CONTROLS_VALUE | Differ | "Does the worker receive payment: cash, a card on a terminal they carry, or a transfer they must confirm?" The plan says "paid by card afterwards" and nothing says how to read that. |
| S-11 | Four lines, status UNKNOWN | Same | Agree | |
| S-12 | FIXABLE, HARM; UNKNOWN on SERIOUS | FIXABLE, SERIOUS, HARM | Differ | Carried from S-14 (HC-21). |
| S-08 | UNKNOWN, UNKNOWN | Same | Agree | |
| S-13 | CLIENT_LATER; UNKNOWN on QUALIFIED_ONLY | CLIENT_LATER, QUALIFIED_ONLY ▲ | Differ | Two instructions both apply. "Is any of these true? ... A done-list item cannot be checked without tools, access or training the client lacks, and a fault in it could injure someone or damage property." Against "UNKNOWN when: S-08 credential is UNKNOWN ... Write UNKNOWN against that test." The third limb also asks the filler to weigh "could", which S-R11 forbids. |
| S-16 | UNKNOWN | UNKNOWN | Agree | |
| S-17 | UNKNOWN | UNKNOWN | Agree | |
| S-19 | ONE_OFF | ONE_OFF; UNKNOWN on THE_BUSINESS | Differ | "A recurring client has, or holds, more than one booking." A client who comes back after a yearly reminder "has" had more than one. |
| S-07 | UNKNOWN | UNKNOWN | Agree | |
| S-20 | UNKNOWN | UNKNOWN | Agree | |
| S-21 | UNKNOWN | UNKNOWN (expects NOBODY) | Agree | |

### Outputs

| Output | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| Order of work | As service 1 | Same | Agree | |
| Price test | No practitioner cost | Standing costs carry the bought-in practitioner and audits | Differ | Carried from S-13. |
| Permission to trade | A-02.1 to A-02.9 | Same | Agree | |
| Engagement | E-02.4 | E-02.4 | Agree | |
| Hiring path | UNKNOWN | Pending | Agree | |
| Check set and variants | Check undetermined; physical HC-01, 03, 07, 09 | Same | Agree | |
| Trial | Cannot be designed: H-06.4 against H-06.13 | NOBODY, row 3, STAGED on the ground, AUDITED START | Differ | Carried from S-13. H-06.4 "STAGED, for those tasks only" against H-06.13 "does not work at height": no rule for a job that is all at height. |
| Worker deal | Fixed shifts, stop pay | Same | Agree | |
| Client promise | C-03 (b) | Same | Agree | |
| Operating rules | O-09.3 unknown; O-12.3 unknown | O-09.3 on; O-12.1 both halves | Differ | Carried from S-13 and S-15. |
| Risk controls | R-11 unknown | R-11 on | Differ | Carried from S-12. |
| Ladder rung | L-0 | L-0 | Agree | |

---

## 5. Locksmith call-outs

### Fields

| ID | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| S-01 | Sentence | Same content | Agree | |
| S-02 | State X | State X | Agree | |
| S-03 | HOUSEHOLD, BUSINESS; UNKNOWN on THIRD_PARTY_SITE | HOUSEHOLD, BUSINESS; THIRD_PARTY_SITE no | Differ | As service 1. Also no rule for a job on public land. |
| S-04 | BOOKED, CALL_OUT; UNKNOWN on SEASONAL and WEATHER_STOPPED | Same | Agree | |
| S-05 | 1 h; jobs per shift cannot be written; HOME | Same | Agree | |
| S-09 | INCIDENTAL for all three | Same | Agree | |
| S-10 | GROUNDS, ENTRY_OBSERVED, HOLDS_ACCESS | ENTRY_OBSERVED, HOLDS_ACCESS | Differ | "Is any job done outside on the client's land": no value for a vehicle in the street, and no rule that work on a vehicle is outdoor work. |
| S-14 | HC-08, 10, 11, 12; UNKNOWN on HC-01, 06, 07, 09, 22 | HC-07, 08, 09, 10, 11, 12; UNKNOWN on HC-06, 22 | Differ | HC-09 "any part of most jobs done outdoors": share not in the plan. HC-07: whether a machine named only by its task is on the kit list. |
| S-06 | CREW of 2, none, 2 | Same | Agree (wrong: see below) | |
| S-18 | BUSINESS_VEHICLE_OR_PLANT; UNKNOWN on HIGHER_LICENCE_CLASS | Same | Agree | |
| S-15 | PRICED_ON_SITE, TAKES_PAYMENT; UNKNOWN on CONTROLS_VALUE | Same | Agree | |
| S-11 | Six lines, status UNKNOWN | Same | Agree | |
| S-12 | FIXABLE, NOT_REDOABLE, HARM; UNKNOWN on SERIOUS | All four ticked | Differ | "A line on the S-11 exposure list has a highest likely value above the line in PS-62": no figure exists; B ticked on the kind of thing exposed. "highest likely value" is undefined. |
| S-08 | UNKNOWN, UNKNOWN | Same | Agree | |
| S-13 | CLIENT_AT_ONCE; UNKNOWN on QUALIFIED_ONLY | Same | Agree | |
| S-16 | UNKNOWN | UNKNOWN | Agree | |
| S-17 | UNKNOWN | UNKNOWN | Agree | |
| S-19 | ONE_OFF | ONE_OFF | Agree | |
| S-07 | UNKNOWN | UNKNOWN | Agree | |
| S-20 | UNKNOWN | UNKNOWN | Agree | |
| S-21 | UNKNOWN | UNKNOWN | Agree | |

### Outputs

| Output | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| Order of work | As service 1 | Same; step 2 cannot be set up | Agree | |
| Price test | No job slots to count | Same | Agree | |
| Permission to trade | A-02.10 unknown | Not listed | Differ | Carried from S-03. |
| Engagement | E-02.4 through BOOKED | Same | Agree (wrong: see below) | |
| Hiring path | UNKNOWN | Pending | Agree | |
| Check set and variants | No physical questions | Physical HC-07, HC-09 | Differ | Carried from S-14. |
| Trial | Row 2 branch, lead route | Same | Agree | |
| Worker deal | Fixed shifts and on-call roster | Same | Agree | |
| Client promise | C-03 (a) and (c), C-06 | Same | Agree | |
| Operating rules | O-01.5 unknown | O-01.5 on | Differ | Carried from S-14 (HC-09). |
| Risk controls | R-11 unknown | R-11 not listed though SERIOUS ticked | Differ | Carried from S-12. |
| Ladder rung | L-0 | L-0 | Agree | |

---

## 6. Babysitting agency

### Fields

| ID | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| S-01 | Sentence | Same content | Agree | |
| S-02 | State X | State X | Agree | |
| S-03 | HOUSEHOLD; UNKNOWN on DIRECTED_BY_CLIENT | HOUSEHOLD; DIRECTED_BY_CLIENT no | Differ | "(a) Does the client, and not you, write the task list for each shift? ... (c) Does the client set the worker's roster?" A parent gives house instructions and picks the time of every booking. The test does not say whether either counts. |
| S-04 | BOOKED; UNKNOWN on FIXED_RECURRING and SEASONAL | FIXED_RECURRING, BOOKED; UNKNOWN on SEASONAL | Differ | As service 2: "weekly regulars". |
| S-05 | Timed, 5 h, 1 job, FIRST_JOB | Same | Agree | |
| S-09 | CHILD CORE_ALONE; others INCIDENTAL | Same | Agree | |
| S-10 | ENTRY_UNOBSERVED; UNKNOWN on HOLDS_ACCESS | ENTRY_UNOBSERVED | Differ | "keep, or get told, a key ... or code": silence on whether a key or code is handed over. |
| S-14 | HC-10, 11, 12, 20; UNKNOWN on HC-01, 14, 18, 19, 22 | HC-01, 10, 11, 12, 14, 19, 20 | Differ | No task list in the plan. HC-14 "close personal help" and HC-19 "help a person to move, transfer, wash or dress" do not say that care of a baby is included. |
| S-06 | CREW of 2, none, 2 | Same | Agree (wrong: see below) | |
| S-18 | NONE | NONE | Agree | |
| S-15 | PRICE_FIXED_BEFORE; UNKNOWN on TIME_RECORD_SETS_PRICE | PRICE_FIXED_BEFORE | Differ | As service 3. An hourly rate fixed at booking fits both values as written. |
| S-11 | Five lines, status UNKNOWN | Three lines, status UNKNOWN | Agree | |
| S-12 | NOT_REDOABLE, HARM, MISSED_VISIT_HARMS; UNKNOWN on SERIOUS | Adds SERIOUS | Differ | As service 5: no figure for PS-62. |
| S-08 | UNKNOWN, UNKNOWN | Same | Agree | |
| S-13 | CLIENT_AT_ONCE; UNKNOWN on QUALIFIED_ONLY | Same | Agree | |
| S-16 | UNKNOWN | UNKNOWN | Agree | |
| S-17 | UNKNOWN | UNKNOWN | Agree | |
| S-19 | ONE_OFF, THE_PERSON | Same | Agree | |
| S-07 | UNKNOWN | UNKNOWN | Agree | |
| S-20 | UNKNOWN | UNKNOWN | Agree | |
| S-21 | UNKNOWN (expects NOBODY) | UNKNOWN (expects NOBODY) | Agree (wrong: see below) | |

### Outputs

| Output | A | B | Result | Wording that allowed the difference |
|---|---|---|---|---|
| Order of work | As service 1, plus J-05, J-16, J-24 | Same | Agree | |
| Price test | Ratio halves at a crew of two | Same | Agree (wrong) | |
| Permission to trade | A-02.11, A-02.12, A-02.5 live | Same | Agree | |
| Engagement | E-02.2 unknown; E-02.4 | E-02.2 no; E-02.4 | Differ | Carried from S-03 (DIRECTED_BY_CLIENT). |
| Hiring path | UNKNOWN | Pending | Agree | |
| Check set and variants | No physical questions | Physical HC-01, HC-19 | Differ | Carried from S-14. |
| Trial | NOBODY, SIMULATED, first sessions observed | Same | Agree | |
| Worker deal | Fixed shifts or no minimum | Fixed run for weekly families | Differ | Carried from S-04. |
| Client promise | C-03 (c), C-11, no C-07 | Same | Agree | |
| Operating rules | O-01.1 unknown; O-12.5 unknown | O-01.1 on | Differ | Carried from S-04 and S-15. |
| Risk controls | R-11 unknown | R-11 not listed though SERIOUS ticked | Differ | Carried from S-12. |
| Ladder rung | L-0 | L-0 | Agree | |

---

## Results both fillers agreed on that are wrong on the facts

| # | Result | Where | Finding | Why |
|---|---|---|---|---|
| W1 | S-06 safe minimum CREW of 2 | Pool servicing (HC-18), locksmith (HC-11), babysitting (HC-11) | **Defect in the playbook** | S-06 test 2: "Does any HC code ticked on S-14 say "Yes" or "Ask" under "Second person" ... Where it names none, it is the tasks in the entry's "Untested people must not" cell ... "Ask" means two people until the J-10 answer is written". The HC table (03) says "Ask" for night work with "Work alone at night" in the untested column, and "Yes, beside deep water". Read by rule, any role with an evening hour or a job beside water needs two people. The table itself says it "was not read from any regulator's code" and "does not state the law". A default with no source was being treated as a floor that doubles the wage line and that the owner cannot lower. The briefs describe one person, which is how those services are run. The same route would give two for hot work, powered tools near water and dust. Gutter cleaning (roof and ladder work) is the one case where two is a defensible default, and it matched the brief. |
| W2 | S-16 UNKNOWN on all six | All | **Defect in the playbook** | S-16 "Is either fact missing? UNKNOWN" and "No other impression counts". The briefs state the supply plainly for five services ("hard to find", "plenty", "plentiful", "scarce"). An owner can count job ads in one sitting. The test treated the owner's own observation as an outside lookup and then refused the owner's knowledge. Pool servicing ("moderately easy") also had no value to land on. |
| W3 | S-17 UNKNOWN on all six | All | **Defect** for pest control, locksmith and babysitting, where the brief states how people work ("most are employees", "many run their own small businesses", "work through apps as independent providers"). **Gap in the fact brief** for detailing, pool servicing and gutter cleaning, which say nothing. | Same cause as W2: "A general impression of the trade does not [decide]." |
| W4 | S-21 UNKNOWN | Babysitting for certain; any sheet where a knock-out is already known | **Defect in the playbook** | S-21 test 1 comes first: "Is S-08, S-09 or S-13 still UNKNOWN on any test this field reads? UNKNOWN". With CHILD at CORE_ALONE the answer is NOBODY whatever the credential lookup returns. Both fillers wrote UNKNOWN and noted NOBODY in the margin. The brief also states the fact that settles tests 2 and 3 (an owner with no trade background, nobody engaged yet). On the other five sheets UNKNOWN is honest: it waits on the credential lookup. |
| W5 | Engagement type E-02.4 (permanent) reached through BOOKED on every booked service | Pest control, detailing, gutter cleaning, locksmith, babysitting | **Defect in the playbook** | E-02.4: "or the role works fixed shifts under O-01.2, and you expect the person to attend". O-01.2 applies to every sheet with BOOKED, so the row always matches and E-02.5 to E-02.7 are dead. For booked work that is slotted into shifts, permanent hours is the playbook's intended answer, so the result for pest control, detailing and gutter cleaning is right by the wrong route. For locksmith it is right for the wrong reason (an on-call roster is the commitment, not the few booked jobs), and the scarce-and-experienced row is never read. For babysitting it is wrong: one job per shift, at a time the client names, cannot be slotted into fixed shifts. "you expect the person to attend" is undefined. |
| W6 | S-12 MISSED_VISIT_HARMS ticked | Babysitting | **Defect in the playbook** | The test asks only whether the task list includes "supervision for the person's safety". It never asks whether the person is left without it when the worker does not arrive. The parents are there until the sitter takes over, so a missed visit harms nobody. The tick switches O-06.9 and the stricter cover target for nothing. |

Looked at and judged not wrong:

| Result | Where | Finding |
|---|---|---|
| S-07, S-08 credential, S-11 status, S-20 UNKNOWN | All six | **Deliberate honest block.** Each is a written answer from a regulator or the broker, and the brief says no lookup is done. Both fillers were tempted to write NONE for the services they felt sure about; the test stopped them, correctly. |
| S-13 QUALIFIED_ONLY UNKNOWN, and S-21 UNKNOWN on five sheets | All but babysitting | **Deliberate honest block**, carried from the credential lookup. The wording still needed repair (see W4 and the gutter cleaning difference). |
| S-18 HIGHER_LICENCE_CLASS and REGULATED_LOAD UNKNOWN | Five sheets | **Deliberate honest block** (J-22). The fallback wording needed repair for the case of no source and no listed load. |
| S-09 INCIDENTAL for a role that never goes indoors, and three clearances treated as needed | Detailing, pool, gutter | **Deliberate honest block.** H-05.1 holds the clearance as needed "until J-05 is read". One table read lifts it. Test 3 said "in a private home" while the tie-break caught the driveway: wording repaired so both say the same. |
| S-12 NOT_REDOABLE because the worker goes indoors | Pest control, locksmith | **Not wrong, badly worded.** The value switches the condition record and the money remedy for a loss inside a building. The test did not say so, and both fillers logged it. Wording repaired. |
| S-04 SEASONAL UNKNOWN; S-05 travel, shifts and weekly hours missing; S-15 CONTROLS_VALUE UNKNOWN; S-08 skill UNKNOWN on four | Various | **Gap in the fact brief, and a defect in how the playbook treats it.** No brief gives seasonality, a roster, a price or a stock figure, or a training time for four services. All are the owner's own facts, not outside lookups. The playbook had only UNKNOWN to write for them. |
| HC-17 ticked for a tool that pressurises water | Detailing | **Defect, minor.** "a pressurised system" is undefined. Both ticked it; it switched the serious-outcome value. |

## Hesitations, consolidated and de-duplicated

A logged 24 general and 101 service ones; B logged 22 and 96. Grouped by cause. "Both" means both fillers logged it.

### 1. No rule for facts the owner simply holds, or for silence

| Rule or field | Hesitation | Who |
|---|---|---|
| S-R2, S-R3 | The tests name "two practitioners", "timed jobs", "records". Nothing says whether a fact the owner holds counts. Each filler invented a rule. | Both |
| S-R3 against S-R8 | Silence in the facts: no, or UNKNOWN? | Both |
| S-16, S-17 | The owner's knowledge is refused in terms. "Moderately easy" fits no value. | Both |
| S-08 skill | A time given in the plan is not "two practitioners". A role named as "qualified" is not an answer. | Both |
| S-04 SEASONAL | Owner's fact treated as a lookup. | Both |
| S-05 Numbers | Shifts and weekly hours are the owner's roster decisions; no rule for a part-filled line; "unpredictable" has no slot. | Both |
| S-14 | "UNKNOWN when you cannot list the tasks or the kit" with a thin kit list; HC-99 unanswerable without trade knowledge. | Both |
| S-15 CONTROLS_VALUE, S-12 SERIOUS, S-11 | Need a job price and values no brief gives; "highest likely value" undefined. | Both |
| S-10, S-15, S-04, S-19 | Missing facts about who is home, who takes payment, standing or re-booked, whether clients return. | Both |
| A-01 rough run | "The going local pay rate" is not a field on the sheet. | B |

### 2. An outside lookup blocks more than it should

| Rule or field | Hesitation | Who |
|---|---|---|
| Order of operation, A-01 run table, fields table | "No step waits on a later step" against a rough run that needs S-04 and S-18 to "hold values". Is UNKNOWN a value? | Both |
| S-21 test 1, F-01 Part 5 | One missing regulator page blocks the trial design, the role card author and L-0 step 3 on every sheet. | Both |
| S-13 "UNKNOWN when" against limb 3 of QUALIFIED_ONLY | Two instructions apply at once. | Both |
| S-06 test 1 | Reads J-04, J-10 and S-20, all unread, in a field that "cannot be UNKNOWN". | Both |
| S-09 OTHER group | Reads J-05 in a field that "cannot be UNKNOWN". | Both |
| HC-11, HC-22 | Read the instrument while S-20 is UNKNOWN. | Both |
| A-02.4 | "S-07 is not NONE" when S-07 is UNKNOWN. | Both |
| H-05.13, H-05.18 | The INCIDENTAL limb of the criminal history check turns on J-05. | Both |
| Stage C | "UNKNOWN blocks Stage C" against "step 6 may run while step 3 waits". | B |
| S-18 REGULATED_LOAD | Fallback covers "no source and a listed load", not "no source and no listed load", nor "load unknown". | Both |

### 3. Hazard table read as a crew rule

| Rule or field | Hesitation | Who |
|---|---|---|
| S-06 test 2, HC-18 | "Yes, beside deep water" forces two on every pool job. | Both |
| S-06 test 2, HC-11 | "Ask" with no named task forces two on any evening or night role. HC-20 is skipped and HC-11 does the same by a side door. | Both |
| S-06 test 2, HC "Second person" cells | "No, except", "No, unless", "Ask (default yes for ...)": which are a yes? | Both |
| S-06 test 2, HC-03 | "above the F-05 limit" when no F-05 exists yet. | Both |
| S-06 role that must be present, O-06.11 | The HC entry names no role; "a spare person for each role that must be present" is then nobody. | Both |
| S-06 against O-08.3 | One number on the sheet, but "two for that task": no way to record two on some jobs only. | B |
| S-14 HC-10 against S-06, S-R1 | HC-10 ticked for a lone worker, then S-06 forces two; a second role appears that the plan never described. | Both |
| 03 HC introduction | Still says S-14 takes up to three codes. | Both |

### 4. Undefined or loose words in a test

| Rule or field | Word | Who |
|---|---|---|
| S-02 | "the name of the jurisdiction sheet" | A |
| S-03 THIRD_PARTY_SITE | "controlled by"; public land | Both |
| S-03 DIRECTED_BY_CLIENT | "write the task list", "set the roster" | Both |
| S-04 FIXED_RECURRING | "week, fortnight or month" (a quarter?); "regulars" | Both |
| S-04 WEATHER_STOPPED | Never asks whether weather stops the work; reads S-14 before S-14 is filled (S-R9) | Both |
| S-04 CALL_OUT | Booking lead time not stated; a return visit | Both |
| S-09 test 3 and tie-break | "in a private home" against a driveway or a yard | Both |
| S-10 | "keep, or get told" a key held for one job, or a key the worker makes; "client's land" for a third party's or public land; "present adult" when the adult is indoors; "goods" | Both |
| Terms, Counts (PS-52) | "sometimes", "usually", "a few", "occasionally" against a share | Both |
| S-12 NOT_REDOABLE | Why going indoors makes work not re-doable; "a date that cannot move" | Both |
| S-12 MISSED_VISIT_HARMS | No test of whether a missed visit leaves the person without help | Both |
| S-13 | "own senses" against photos and a child's account; "within days" against the window; CLIENT_LATER for a result that shows at the next rain | Both |
| S-14 | "waste" (HC-14, HC-21), "fume", "pressurised system", "powered tools in a wet area", "people in distress", "animals" for the creatures treated, "can leave the site", an edge of water under HC-03 | Both |
| S-15 | "scope"; a fee fixed and the rest set on site; hourly rate fixed at booking | Both |
| S-19 | "has, or holds, more than one booking"; a free return visit | Both |
| PS-04 | "5 supervised jobs or 1 week": two units; "a couple of weeks" | Both |
| H-06.13 | "regulated substance" | A |

### 5. Rules that meet badly

| Rule or field | Hesitation | Who |
|---|---|---|
| E-02.4 | Matches every BOOKED service; later rows unreachable; "you expect the person to attend" | Both |
| E-02.4 | Decided for the whole role when only some clients are regular | B |
| H-00.1, H-00.8, A-01 step 1 | Call-out work has no bookings to count, no start date to sell and no job slots | Both |
| H-06.4 against H-06.13 | A trial task that is all barred work (height, applying a substance) | Both |
| H-06.3 against H-06.13 | Audited first jobs for a person not signed off at height | B |
| H-06.2 | What a SIMULATED session with no child present consists of | B |
| O-08.7, C-11, X-42 | The observable setting as a condition of booking for a service that exists because the adults are out | Both |
| H-05.13 against Terms, Unobserved access | Yard access switches the theft row and not the check | Both |
| O-01.5 against F-01 Part 5 | "an HC code in group W" against "S-14 includes HC-09" | A |
| "What the sheet produces" | Eight outputs listed; permission rows, promises, pattern and money rules, risk rows and the rung are also switched | A |
| S-11 | No line for letting in a person with no right to enter; people who use the thing worked on afterwards; a service with no "thing worked on" | Both |
| S-R1 | A pair where the plan does not say who drives; an "agency" that may only introduce | Both |
| H-00.8 | At L-0 with a non-practising owner nobody can deliver work sold before the first hire | A |

Not repaired, with reasons: a locked-out person harmed by a no-show has no S-12 value (the call-out response measure in O-06.4 covers it); whether a first aid certificate is a credential or training is a J-04 lookup; whether sitters ever drive children is not in the brief.

---

## After the repair: self-check

The repair is logged in file 01 under "Fix pass log, Retest round" (RT-01 to RT-18). The changed tests were then re-applied to all six briefs twice by the reviser, once reading as the careful first-timer and once as the hurried operator. This is one person reading two ways. It is not a fresh two-filler run.

Values both readings reached. (p) is PROVISIONAL. OPEN and UNKNOWN are the marks defined in S-R13 and S-R3.

| Field | Pest control | Detailing | Pool | Gutter | Locksmith | Babysitting |
|---|---|---|---|---|---|---|
| S-03 | HOUSEHOLD, BUSINESS | HOUSEHOLD, BUSINESS, THIRD_PARTY_SITE | HOUSEHOLD | HOUSEHOLD | HOUSEHOLD, BUSINESS | HOUSEHOLD |
| S-04 | FIXED_RECURRING, BOOKED; SEASONAL OPEN | BOOKED, WEATHER_STOPPED; FIXED_RECURRING OPEN; SEASONAL OPEN | FIXED_RECURRING, WEATHER_STOPPED; SEASONAL OPEN | BOOKED, WEATHER_STOPPED; SEASONAL OPEN | BOOKED, CALL_OUT; WEATHER_STOPPED OPEN; SEASONAL OPEN | BOOKED; FIXED_RECURRING OPEN; SEASONAL OPEN |
| S-06 | SOLO (p) | SOLO (p) | SOLO (p) | CREW of 2 | SOLO (p) | SOLO (p) |
| S-10 | ENTRY_OBSERVED, ENTRY_UNOBSERVED, HOLDS_ACCESS | GROUNDS_UNOBSERVED, HOLDS_ACCESS, CUSTODY | GROUNDS, GROUNDS_UNOBSERVED | GROUNDS, GROUNDS_UNOBSERVED | GROUNDS (p), GROUNDS_UNOBSERVED (p), ENTRY_OBSERVED (p), ENTRY_UNOBSERVED (p), HOLDS_ACCESS | ENTRY_UNOBSERVED |
| S-14 (p) | HC-05, 08, 10, 12, 13 | HC-01, 02, 04, 07, 08, 09, 10, 12, 21; HC-15 OPEN | HC-02, 05, 08, 09, 10, 12, 18, 21 | HC-01, 02, 03, 04, 07, 08, 09, 12, 21; HC-15 OPEN | HC-08, 10, 11, 12; HC-09 OPEN | HC-10, 11, 12, 14, 19, 20 |
| S-15 | PRICE_FIXED_BEFORE; CONTROLS_VALUE OPEN | PRICE_FIXED_BEFORE | PRICE_FIXED_BEFORE; CONTROLS_VALUE OPEN | PRICE_FIXED_BEFORE | PRICED_ON_SITE, TAKES_PAYMENT; CONTROLS_VALUE OPEN | PRICE_FIXED_BEFORE |
| S-12 | FIXABLE, NOT_REDOABLE, HARM; SERIOUS UNKNOWN | FIXABLE, NOT_REDOABLE, SERIOUS, HARM | FIXABLE, SERIOUS, HARM | FIXABLE, SERIOUS, HARM | FIXABLE, NOT_REDOABLE, HARM; SERIOUS UNKNOWN | NOT_REDOABLE, HARM; SERIOUS OPEN |
| S-08 skill | OPEN | TRAIN_LONG (p) | TRAIN_LONG (p) | OPEN | EXPERIENCE_REQUIRED (p) | OPEN |
| S-13 | CLIENT_LATER; QUALIFIED_ONLY UNKNOWN | CLIENT_AT_ONCE; QUALIFIED_ONLY UNKNOWN | CLIENT_LATER; QUALIFIED_ONLY UNKNOWN | CLIENT_AT_ONCE; QUALIFIED_ONLY UNKNOWN | CLIENT_AT_ONCE; QUALIFIED_ONLY UNKNOWN | CLIENT_AT_ONCE; QUALIFIED_ONLY UNKNOWN |
| S-16 | SCARCE (p) | PLENTIFUL (p) | PLENTIFUL (p) | SCARCE (p) | SCARCE (p) | PLENTIFUL (p) |
| S-17 | AS_EMPLOYEES (p) | AS_EMPLOYEES (p) | AS_EMPLOYEES (p) | AS_EMPLOYEES (p) | MIXED (p) | MIXED (p) |
| S-19 | ONE_OFF, THE_BUSINESS | ONE_OFF, THE_BUSINESS | THE_BUSINESS | ONE_OFF | ONE_OFF | ONE_OFF, THE_PERSON |
| S-21 | UNKNOWN, waits on S-08 | UNKNOWN, waits on S-08 | UNKNOWN, waits on S-08 | UNKNOWN, waits on S-08 | NOBODY (p) | NOBODY |
| Engagement | Employee; E-02.4 | Employee; E-02.7, waits on S-04 | Employee; E-02.4 | Employee; E-02.7, E-02.5 waits on S-08 | Lane open to a named supplier; E-02.4 with E-02.5's vehicle and tools | Lane open to a named supplier; E-02.6 casual, waits on S-04 |

Fields not shown (S-01, S-02, S-05, S-07, S-09, S-11, S-18, S-20) were already agreed and still are. S-07, S-08 credential, S-11 status, S-20 and the two ▲ tests of S-18 stay UNKNOWN: each is a written outside answer.

Against the six agreed-but-wrong results: W1 is gone (one person for pool, locksmith and babysitting; two for gutter work); W2 and W3 give a value on every sheet; W4 gives NOBODY for babysitting and locksmith; W5 reaches a different row for a run or roster, slotted booked work, and one-job-a-shift work; W6 no longer ticks.

Where two readers could still reasonably differ:

| Field | Case | Why it is not fully closed |
|---|---|---|
| S-14 | Any plan written as prose. Here: whether "vacuum the pool" names a machine; whether a water tank is a vessel under pressure | The test now says a word used only for what the worker does is a task, not an item of kit. A reader can still take a noun for a verb. The field is PROVISIONAL until a practitioner reads it against one job, which is the real fix. |
| S-16 | Gutter cleaning: "plentiful but few have worked at height" | The tie-break says which group the note is read for, and gives SCARCE. A reader who skips the tie-break gives PLENTIFUL. The ad count settles it before H-01. |
| S-17 | Babysitting: "many sitters elsewhere" | The tie-break says a note about other places counts until the local ads are read. Same exposure as S-16. |
| S-04, S-14 | Locksmith: share of work done outdoors | Both readings wrote OPEN. A reader who assumes a share would tick or not tick. |

Outputs follow the fields. No output differed between the two readings once the fields matched.

Checks run after the repair, across files 01 to 03:

- Banned-content search (em dash, currency sign with a figure, four-digit years, state and city names, regulator and product names, trade nouns, award names; Notice and Evidence sections of file 01 left out). Files 01 and 02: no new hit. The same three generic hits in 01 and one in 02 as before the repair ("the award" in the definition of Instrument; "carer" in the lists of protected reasons). File 03 was not edited.
- ID cross-check. No ID in 01, 02 or 03 was dropped or renumbered. Added, each at the end of its series: S-R12 to S-R15, H-00.11, O-08.10, and the log rows RT-01 to RT-18. Every ID referenced has a defining row or heading.
- Mirror check. Every field-test line in the core appears word for word in F-01.
