# Store board

Current state of the store. Read this first; update it last. Plan is in `PLAN.md`.

**Phase:** 0, prove someone pays. **Status:** page built, not live, parked.

**Assessment, 16 Dec 2026 (Claude's, not yet Aaron's decision):** against "pays really
well, scalable, customers first", the dog powder is not the best play. Any
physical own-brand store needs about $1 million of sales to clear $200,000, pays
nothing in year one, and makes Aaron the legal manufacturer. A digital-product
store needs roughly a quarter of the sales for the same profit, with no stock,
postage or product liability. Goodscoop stays as a ready option that costs
nothing to keep. Next move: find digital products people already pay $50-$300
for and put buy buttons on them.

## Waiting on Aaron

| Item | Why |
|---|---|
| Two payment links at $39, collecting a postal address (one for skin, one for gut) | The page takes no money until these are in |
| A contact email for buyers | Left blank so a personal address is not published |
| Deploy `store/presale` | No deploy access from a cloud session |
| $200 of ads, $100 on each version | Ad copy is in `presale/README.md` |

## Ready to do on his word

| Item | Notes |
|---|---|
| Put the links and email into the page | Two-minute edit |
| Draft maker enquiries in Outlook: Durablend, Lipa Pharmaceuticals, one more | Text is in `research/setup-hoops.md` section 5. Must ask for written confirmation the product needs no registration, the restricted animal material statement, and use of their street address as packer |
| Draft warehouse and insurer enquiries | Flow 3PL plus one other; three insurers |
| Weekly check-in once the page is live | Reads this board and the inbox |

## Open questions

| Question | How it gets answered |
|---|---|
| Legal text of the feed supplement exclusion | Maker's written confirmation, or an hour with a regulatory consultant. Regulator and legislation sites refuse automated access |
| Cost to make a tub, smallest run | Maker quotes |
| Cost to win a customer in Australia | Phase 0 ads |
| Insurance premium | Three quotes |
| Victorian and WA feed labelling rules | Ask the maker |
| Whether Stripe needs an ABN to sign up | Find out at sign-up; the ABN is free and quick if so |

## Decisions made

| Date | Decision |
|---|---|
| 16 Dec 2026 | Dog supplement chosen over other categories (`research/category-choice.md`) |
| 16 Dec 2026 | Powder, not chews. 200-tub pilot batch |
| 16 Dec 2026 | Customers before setup: pre-order test first, entity and paperwork after |
| 16 Dec 2026 | Working name Goodscoop. Not yet checked against the trade mark register |

## Log

- 16 Dec 2026: Aaron asked whether this is still the best play. Compared own-brand
  physical, high-ticket dropshipping and digital on sales needed for $200,000
  profit. See assessment at top.
- 16 Dec 2026: research, plan, pre-order page built and rendered at desktop and
  phone widths. Numbers modelled in `model.py`.
