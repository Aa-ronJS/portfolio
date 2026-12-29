---
description: Weekly batch - photos of everything that arrived -> all listed, plus the pack list
---

Aaron's one work session of the week. He sends photos of every item
that arrived (one each, or group shots). Do everything else. Read
`buy-check/MODEL.md` once if you have not this session.

1. `git pull`, then `python3 buy-check/verdict.py stock` for what he
   owns, what each should list at (price drops already applied) and
   what is still on hold.
2. **Match** every item in the photos to a stock line. A bought item
   with no "bought" entry yet: ask what he paid in one question for all
   of them, then `verdict.py bought <id> <price>` (run a check first if
   there is none). An item he reports faulty: list it as faulty at half
   the sheet price.
3. **List** every matched item marked LIST NOW, at the sheet price,
   buyer pays postage, handling time 5 business days, using the listing
   flow Aaron already uses from Claude Code. If that flow is not
   available in this session, write each listing out (title, price,
   condition, description) and say so plainly. Then
   `verdict.py listed <ids>`.
4. **Reprice** every already-listed line that shows a drop.
5. **Pack list.** Ask which items sold this week if he has not said,
   record each with `verdict.py sold <id> <price>`, and print one line
   per parcel: item, buyer suburb if known. Remind him in one line to
   book the Sendle pickup from the eBay labels page.
6. `verdict.py week`, three lines. Commit and push the ledger.

Keep the reply to the lists. No commentary on items that went fine.
