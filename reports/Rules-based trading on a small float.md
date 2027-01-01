# Rules-based trading pays 5–10% a year, so the float sets the income

People who make steady money from markets fall into three groups, and only one is open to a person with $5,000–$50,000: being paid to hold risk under fixed rules. Simulated on 12–30 years of real prices with costs, that earns about 5–10% a year. That is roughly $250–$500 a year on $5,000 and $2,500–$5,000 a year on $50,000, with losing years along the way. No rule tested beat simply holding a share index on total return; what the rules bought was much smaller falls. Short-term trading of forex, crypto or shares needs a win rate no study finds in ordinary traders.

All figures below are from `trading-sim/` in this repo (real daily prices from Yahoo and Deribit to December 2026, US dollars, before tax). This is general information, not personal financial advice.

## Who makes money, and how

| Group | Where the edge comes from | Open at $5k–$50k? |
|---|---|---|
| Market makers and high-speed firms (Jane Street, Citadel Securities, Virtu) | Collecting the gap between buy and sell prices millions of times, with speed, scale and retail order flow they pay brokers for ([Wikipedia](https://www.wikipedia.org/wiki/Proprietary_trader); [IFR](https://www.ifre.com/story/5133835/trading-firms-ride-prop-market-making-to-new-heights-dctjzljmpn)) | No |
| Rule-followers paid to hold risk: trend-following funds, option sellers, merger arbitrage funds | Accepting a risk others pay to avoid, sized by formula, run for decades. Trend-following fund index: Sharpe ratio 0.56 since 2000 against 0.51 for US shares ([CFM](https://cfm.com/?p=2891)). Merger arbitrage index: 7.3% a year, 1990–2022 ([Neuberger Berman](https://cd.nb.com/en/sg/insights/insights-merger-arbitrage-investing-when-deals-fall-through)) | Yes, in simple form |
| Small-niche operators | Deals too small for a fund to bother with: discounted share offers to existing holders, small floats, takeover spreads | Yes, but lumpy and unmeasured |
| The rare skilled short-term trader | Under 1% of Taiwanese day traders stayed reliably profitable the next year ([Barber, Lee, Liu, Odean](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)). The top 1% of retail forex and CFD accounts took 66.5% of all client profits ([Finance Magnates](https://www.financemagnates.com/forex/the-winning-few-top-1-of-retail-traders-cause-two-thirds-of-broker-losses/)) | In theory; see the break-even test below |

A fifth group earns from traders instead of from markets: course sellers, signal sellers and "funded account" firms. About 7% of people who buy a funded-account challenge are ever paid out (industry trackers, not audited: [Trader's Second Brain](https://traderssecondbrain.com/guides/prop-firm-statistics)).

## What short-term trading needs to break even

Simulated: 500 trades a year, 1% of the float risked on each, wins and losses the same size, and costs (spread, commission, slippage) of 7% of the amount risked.

| Win rate | Median result after one year | Chance of ending down |
|---|---|---|
| 50% (no edge) | −31% | 95% |
| 52% | −16% | 78% |
| 53.5% (break-even) | −3% | 54% |
| 55% | +13% | 28% |
| 60% | +87% | under 1% |

Costs alone take about 30% of the float a year. A 55% win rate on even bets, held for years, is the kind of edge the studies find in under 1% of traders.

## Five rule sets on real history

Each was run as a dollar account with a $3 minimum fee or 0.03% per trade plus 0.05% slippage (crypto: 0.25% per switch).

**Shares and funds, December 2006 to December 2026 (same 20 years for all four)**

| Rule | Return a year | Worst fall | 2008 | 2022 | Trades a year |
|---|---|---|---|---|---|
| Hold US shares | 10.6% | −51% | −37% | −18% | 0 |
| Hold 60% shares, 40% bonds | 8.0% | −29% | −17% | −17% | 1 |
| Trend: five asset classes, hold each only while above its 10-month average | 5.3% | −12% | −3% | −5% | 10 |
| Dual momentum: hold whichever of US or international shares did best over 12 months, or bonds if neither beat cash | 7.3% | −20% | −3% | −17% | 3 |

The rules did what they are built for: they avoided most of 2008. They gave up about a third to a half of the return to do it. Funds use this by borrowing to scale the smoother return back up; a small account mostly cannot.

**Selling options (the Cboe index that sells one-month puts on the S&P 500), 1996–2026:** 8.5% a year with a worst fall of −33%, against 10.2% and −51% for the shares. One contract needs roughly US$60,000 of cash behind it, so under $50,000 it is only reachable through a fund.

**Forex trend-following, seven major pairs, 2007–2026:** lost 1.0% a year before interest on the cash, with 8 losing years in 20 and a worst fall of −27%. Simple, well-known forex rules have had no edge for two decades. (The test ignores overnight interest between currencies.)

**Crypto trend: hold bitcoin only while above its 200-day average, otherwise cash.**

| Period | Rule | Just holding |
|---|---|---|
| 2015–2026, return a year | 56.5% | 56.8% |
| 2021–2026, return a year | 15.2% | 9.5% |
| Worst fall | −63% | −76% |
| 2022 | +2% | −64% |
| 2026 | +5% | −43% |

The rule's value is in the crashes. The early-years return is not coming back at that size, and a −63% fall is still in the record.

**Crypto "carry": own the coin, bet against it with a futures contract, collect the fee the futures buyers pay.** This is the closest thing to a mathematical free lunch, and the record shows it being competed away.

| Year | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| Bitcoin carry (Deribit) | 9.9% | 9.3% | 16.5% | −2.3% | 6.9% | 10.3% | 5.4% | 1.5% |
| US Treasury bills | 2.1% | 0.4% | 0.0% | 1.8% | 5.1% | 5.1% | 4.2% | 3.8% |

In 2026 it paid less than government bills while carrying the risk of the exchange failing.

## What $5,000, $20,000 and $50,000 would yield

Forward outcomes from 5,000 resampled paths of each rule's actual monthly returns. "Cautious" halves each rule's return above cash, a standard allowance for backtests flattering the future. "Low" and "high" are the 1-in-10 outcomes each side.

**After five years, cautious case (low / median / high)**

| Rule | $5,000 | $20,000 | $50,000 | Chance of being down |
|---|---|---|---|---|
| Hold US shares | $4,100 / $7,000 / $10,200 | $16,000 / $27,700 / $40,100 | $41,000 / $70,000 / $100,900 | 21% |
| Trend, five asset classes | $4,900 / $5,800 / $6,900 | $19,900 / $23,400 / $28,100 | $49,800 / $58,600 / $70,000 | 11% |
| Dual momentum | $4,600 / $6,400 / $8,600 | $18,800 / $25,300 / $34,200 | $46,900 / $64,100 / $86,900 | 16% |
| 80% trend funds, 20% bitcoin trend (2018–2026 record) | $4,500 / $6,700 / $10,400 | $17,700 / $26,400 / $40,700 | $44,200 / $67,600 / $104,300 | 19% |

**Median gain per year, cautious case to history-repeats case**

| Float | Trend | Dual momentum | Trend plus bitcoin trend | Hold shares |
|---|---|---|---|---|
| $5,000 | $160–$270 | $270–$540 | $330–$620 | $390–$740 |
| $20,000 | $690–$1,160 | $1,060–$2,110 | $1,270–$2,520 | $1,530–$2,940 |
| $50,000 | $1,730–$2,930 | $2,820–$5,120 | $3,520–$6,270 | $4,000–$7,210 |

In any single year the chance of a loss is 20–38% for every rule here.

Fixed fees matter only at the bottom: the ten-trade-a-year trend rule returned 5.0% on $5,000 against 5.4% on $50,000.

## Small niches that funds leave alone

None of these could be simulated from public price data, so treat the figures as leads.

- **Discounted share offers to existing holders (share purchase plans).** Listed companies raising money let each holder buy up to $30,000 of new shares at a discount, whatever the size of their holding ([King & Wood Mallesons](https://www.mallesons.com/au/en/insights/latest-thinking/the-recent-move-to-placements-and-spps-for-asx-200-entities-the-new0norm)). About 55% are oversubscribed and scaled back, and the only study found (1991–2005) says deeper discounts go with worse later performance ([Brown, Ferguson, Stone](https://opus.lib.uts.edu.au/handle/10453/10079)).
- **New floats.** First-day gains on the ASX average 5–15%, and about 19% for small floats against 2% for large ones, but gains fade to a 10% average loss by six months and good floats are hard to get an allocation in ([Morningstar](https://www.morningstar.com.au/stocks/chart-week-what-650-ipos-reveal-about-long-term-performance); [UWA](https://www.uwa.edu.au/news/article/2022/february/study-finds-smaller-initial-public-offerings-have-better-returns)).
- **Takeover spreads.** Buying a company after a takeover is announced and collecting the last few percent when it completes has earned funds about 6–7% a year with low swings ([Neuberger Berman](https://cd.nb.com/en/sg/insights/insights-merger-arbitrage-investing-when-deals-fall-through)). A small account holds a handful of deals, so one collapse hurts.

## What the numbers say to do

1. Treat a trading float as a savings engine earning 5–10% a year, not as an income. On these numbers it takes a float near $500,000 to produce $1,000 a week.
2. If the aim is the smoothest ride, the five-asset trend rule takes about 20 minutes a month and never fell more than 12% in 20 years.
3. If the aim is the most money, holding a share index won every comparison and needs no trades.
4. Leave forex alone. It was the only market tested where the standard rule lost money.
5. Cap crypto at a fifth of the float and only under the 200-day rule.
6. The next test worth running is the share purchase plan niche, using a list of recent ASX offers and their prices on the allotment date. It is the only lead here where being small is the advantage.

## Limits

- Returns are in US dollars. An Australian account also carries the exchange rate, which adds swings in both directions.
- Tax is not modelled. Rules that trade often lose the 12-month capital gains discount.
- The 20-year window was unusually good for US shares. Australian shares returned 8.2% a year from 2009 (VAS).
- Each rule uses one standard setting from the published literature; none was tuned to this data.
