# trading-sim

Backtests of rule-based trading on real price history, with costs, at floats of
$5,000, $20,000 and $50,000. The write-up is
`reports/Rules-based trading on a small float.md`.

    python3 fetch.py   # downloads daily prices (Yahoo) and funding rates (Deribit) into data/
    python3 sim.py     # writes results.json

No API keys. Nothing here places orders or connects to a broker account.

Limits to keep in mind when reading `results.json`:

- Returns are in US dollars and before tax.
- ETF costs are $3 minimum or 0.03% per trade plus 0.05% slippage; crypto 0.25% per switch.
- The forex test ignores overnight interest between the two currencies.
- "half" forward scenarios cut each strategy's return above cash in half, because
  backtests overstate what comes next. "hist" scenarios assume history repeats.
