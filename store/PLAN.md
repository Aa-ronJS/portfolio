# Store plan

Last updated 16 December 2026. This is the one plan. `BOARD.md` holds the current
state and next actions. `research/` holds the background. Figures marked
*(estimate)* are mine.

The product: Goodscoop, a daily dog powder under your brand, made by an Australian
contract manufacturer, held and posted by a warehouse, sold mainly on subscription.

## 1. Legal position

**There is no licence, permit or registration needed to sell this, provided the
product and its wording stay inside the lines below.** There are rules to follow,
and one correction to "I'm not manufacturing anything".

**You are the manufacturer in the eyes of consumer law.** Under the Australian
Consumer Law, a business that puts its own brand on goods is treated as their
manufacturer, whoever physically made them. If a tub harms a dog, the claim comes
to you first. That is what product liability insurance and the manufacturer's
written warranties are for.

| Rule | What it requires | How the plan meets it |
|---|---|---|
| Veterinary medicine law | No registration if the product is an ordinary feed supplement: eaten voluntarily, edible ingredients, made under a recognised quality system, properly labelled, no claim to treat, cure or prevent | Maker confirms in writing. Wording stays at "supports" and "maintains" |
| Consumer law, brand owner as manufacturer | You answer for defects and for consumer guarantees | Insurance before the first tub ships. Supply agreement with the maker |
| Trade measurement | Net weight on the pack, plus the name and Australian street address of the packer or of whoever it was packed for. A PO box is not allowed | Use the manufacturer's street address as packer |
| State animal feed rules | Labels state whether the product contains restricted animal material. Some states exempt pet food only if it is marked as pet food | Put both statements on the label. Maker checks |
| Pre-orders | Supply by the stated date or refund | Already on the page |
| Subscriptions | From 1 July 2027: key terms shown before sign-up, reminder notices, and cancelling online as easily as joining | Build it that way from the start |
| Reviews and claims | Reviews genuine and unedited. "Made in Australia" must be true | Standing rule |
| Tax | ABN is free. GST registration at $75,000 turnover. Profit is taxed as your income | ABN before the first payout. GST when turnover approaches the line |

**What I could not verify.** The regulator's website and the legislation database
both refused automated access, so the veterinary medicine row rests on summaries,
not the legal text. Before production money is spent, this gets closed one of two
ways: the manufacturer's written confirmation, or an hour with a regulatory
consultant. I also did not confirm the Victorian and Western Australian feed
labelling rules, or the test for "Made in Australia" on non-food goods.

## 2. The numbers

All from `model.py`. Change the inputs there and rerun.

**One subscriber** *(estimate)*: two tubs every two months at $72.25 (15% off $85).

| | Early | At scale |
|---|---|---|
| Cost to make, per tub | $9.00 | $6.00 |
| Pick and pack | $5.00 | $3.50 |
| Postage | $11.70 | $9.00 |
| **Left per subscriber per month** | **$18** | **$23** |

**Two numbers decide everything:** what it costs to win a subscriber, and what
share cancel each month. Benchmarks: US$20–$45 to win a pet customer (US$80–$130
for supplement brands generally), and 5–8% of pet replenishment subscribers
cancelling a month, far higher in the first 90 days.

**Subscribers needed to clear a profit, once growth stops and ads only replace
those who leave** *(model, with $4,000 a month of running costs)*

| Profit a year | Cheap and loyal ($40, 6%) | Middling ($70, 10%) | Poor ($90, 12%) |
|---|---|---|---|
| $100,000 | 600 | 770 | 1,000 |
| $200,000 | 1,000 | 1,280 | 1,680 |
| $400,000 | 1,800 | 2,320 | 3,040 |

**Treat those as the floor and plan on double.** The model has no refunds, failed
payments, discounts, ad creative or paid help in it. Real brands keep far less:
the median direct-to-consumer brand at $2–5 million revenue keeps 4–7% as profit,
and listed supplement companies about 5%. A lean one-person brand should do
better than that, but not ten times better. So:

- **$200,000 a year is roughly 2,000–2,500 subscribers and $900,000–$1.1 million
  in sales.** That is a real business, not pocket money, and it is a top-tier
  outcome that takes years. Petz Park, the closest Australian example, took about
  five years to reach a team of 11–50.
- **It pays nothing in year one.** Every dollar it makes goes back into winning
  subscribers.

**The first year, three ways** *(model, $8,000 starting cash, $1,500 a month on ads,
70% of profit reinvested)*

| Case | Subscribers at month 12 | Profit a month at month 12 | Lowest cash |
|---|---|---|---|
| Good: $40 to win, 7% cancel | 460 | $1,900 | $5,400 |
| Middling: $70, 10% | 90 | Break-even | About zero |
| Poor: $90, 12% | 60 | Losing $660 | Still falling |

The good case compounds quickly after month 12. The middling case is a hobby. The
poor case loses about $15,000 over three years if left running. Nothing in the
research says which one this is. Only the test does.

**The rule that follows.** Cost to win a subscriber multiplied by the monthly
cancel rate has to stay under $7. At $40 and 7% it is $2.80. At $70 and 10% it is
$7. Above that, stop.

**What makes it scale:** a second and third product sold to the same subscribers
(no new cost to win them), a lower make cost at volume, contract postage rates,
and stockists. None of these matter until the rule above is met.

## 3. The phases

Each phase ends in a go or stop decision made on numbers.

**Phase 0: prove someone pays. About $200, two weeks.**
Pre-order page live, $100 of ads on each version. Pass: five or more paid orders.
Fail: refund everyone, change the product on the page, run again.

**Phase 1: make the batch. About $5,500, weeks 3–12.**
Maker quotes and samples, regulatory confirmation, ABN, insurance, label, 200-tub
pilot, warehouse. Ship the pre-orders. Sell the rest on subscription.
Pass: the 200 tubs sell within 8 weeks of arriving.

**Phase 2: find the two numbers. $1,500 a month on ads, months 4–9.**
Measure cost to win a subscriber and monthly cancel rate by sign-up month.
Pass: the product of the two is under $7, with at least 150 subscribers.
Fail: stop advertising, serve existing subscribers, decide whether to sell or close.

**Phase 3: scale. Month 10 onward.**
Reinvest 70% of profit into ads. Second product at 300 subscribers. Contract
postage and a larger production run at 500. Paid customer service help at 1,000.
Move from sole trader to a company and bring in an accountant at this point.

## 4. How it is managed

**What I run**

- `BOARD.md`: every open item, who owns it, what it is waiting on. Every session
  starts by reading it and ends by updating it.
- Supplier, warehouse and insurer correspondence: I draft in your Outlook, read
  the replies, and compare quotes.
- The store, pages, email sequences, ad copy and label drafts.
- The numbers: a monthly report against the rule in section 2, and a plain go or
  stop recommendation at each phase gate.
- Once the page is live, a weekly check-in that reads the board and the inbox and
  tells you only what needs you.

**What stays with you**

- Anything that needs your identity, card or signature.
- Sending email in your name, unless you tell me to send a specific one.
- The go or stop call at each gate.

**Standing rules**

- Nothing is spent, sent or published without your say.
- No claim that the product treats, cures, stops or prevents anything, anywhere.
- Every pre-order is refunded if a promise on the page is missed.

## Sources

- [APVMA stockfeed and petfood regulation](https://www.apvma.gov.au/registrations-and-permits/chemical-product-registration/stockfeed-petfood-regulation)
- [APVMA excluded product flowchart](https://www.apvma.gov.au/sites/default/files/2024-10/2024%20End%20product%20flowchart_0.pdf)
- [Bartier Perry, consumer law booklet](https://www.bartier.com.au/media/zzkdwtnb/bp0106_consumer-booklet_a5_03_spreads.pdf)
- [LegalVision, claims against a manufacturer](https://legalvision.com.au/when-can-a-consumer-claim-against-a-manufacturer/)
- [Supplier liability for goods made by others](https://www.mondaq.com/australia/product-liability-safety/305126/supplier-beware-tips-and-traps-for-australian-suppliers-of-goods-manufactured-by-others)
- [Guide to the sale of pre-packaged goods](https://industry.gov.au/publications/guide-sale-pre-packaged-goods)
- [NSW stock food regulation factsheet](https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0011/723476/Stock-Foods-Regulation-factsheet.pdf)
- [Tasmanian Biosecurity Regulations 2022](https://www.legislation.tas.gov.au/view/whole/html/inforce/current/sr-2022-083)
- [Unfair trading practices ban passes Parliament](https://www.smartcompany.com.au/business-advice/subscription-traps-and-unfair-trading-practices-ban-passes-parliament/)
- [Treasury, unfair trading tricks and traps to be banned](https://ministers.treasury.gov.au/ministers/andrew-leigh-2025/media-releases/unfair-trading-tricks-and-traps-be-banned)
- [ACCC, supplying products that are paid for](https://www.accc.gov.au/business/selling-products-and-services/supplying-products-or-services-that-are-paid-for)
- [ATO, registering for GST](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/registering-for-gst)
- [DTC pet marketing benchmarks 2026](https://foundrycro.com/blog/dtc-pet-marketing-benchmarks-2026/)
- [Pet subscription churn benchmark](https://eightx.co/blog/pet-subscription-churn-rate-benchmark)
- [Pet e-commerce churn benchmarks](https://finsi.ai/blog/pet-ecommerce-churn-benchmarks-2026/)
- [Supplement brand financial benchmarks](https://eightx.co/blog/supplements-financial-benchmark)
- [DTC benchmarks for a $3M brand](https://eightx.co/blog/dtc-benchmarks-3m-brand)
- [Petz Park case study](https://wayflyer.com/our-customers/petz-park)
- [Australia Post parcel charges, 1 July 2026](https://auspost.com.au/content/dam/auspost_corp/media/documents/post-guides/parcel-post-guide-ms102-other-nsw-n2.pdf)
