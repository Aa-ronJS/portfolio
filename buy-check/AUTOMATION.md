# buy-check automation

What runs without Aaron, and the one-off setup each part needs.

| Job | How | Runs | Needs |
|---|---|---|---|
| Sold and for-sale numbers | `market.py collect` via eBay's official Browse API | Hourly, GitHub Action | eBay developer keys (below) |
| Buy list kept current | `market.py buylist` | Sundays, same Action | 14 days of collected data |
| eBay buy-now listings under top price, and auctions closing within a day | `market.py deals` | Daily, same Action | A buy list |
| Supply test: buys a week the market really offers | `market.py supply` | On request | Three weeks of watching |
| Auction catalogues read, Australia-wide, delivered lots only | `/source` with `page_text.js` | Each morning, scheduled task | Nothing |
| Listing, repricing, pack list | `/batch` with the week's photos | Once a week | Aaron's photos |
| Gumtree and Marketplace (optional) | `/source` reads alert emails in Outlook | Each morning | Saved searches with email alerts |
| Photo verdict | `/buy-check` | On demand | Nothing; skips screenshots once a search has data |

## The same answer today: backtest

eBay already holds the sold history. Claude cannot read it (eBay bans
robots and the sold API is partners only) but Aaron can, in Seller Hub
Product Research. `research-links.md` has a link per watched search;
he pastes each page with `/backtest`, Claude writes the numbers into
`history.txt`, and `market.py backtest` does the arithmetic: what the
rules would pay, and how many real sales in the last 90 days went for
that or less. That is a ceiling, since someone else won those sales.
The market watch then keeps the numbers current without him.

## How sold prices are built

eBay bans robots on its website (its robots.txt says so, and it blocks
them) and its sold-items API is partners only. Its Browse API is open
to any developer account but shows only live listings. So `market.py`
watches live listings and records two events:

- an auction with at least one bid is followed from look to look and
  settled once its end time passes: a sale at the last price seen. That
  is a floor on the final price, which errs on the safe side. GitHub
  runs the "hourly" schedule only every few hours, so many auctions are
  last seen hours before they close; those count as sales, but
  `supply` only counts an auction as winnable when the last look was
  within two hours of the end
- a fixed-price listing present one day and absent the next: counted as
  sold at its asking price. A listing the seller simply withdrew is
  counted too, so this half runs a little generous. Only used when all
  results fitted on one page.

A search needs 14 days of watching before its numbers are used; until
then `/buy-check` falls back to screenshots. Not yet run against the
real eBay API: the tests use a fake one. First real run will show
whether any field name needs adjusting.

## Setup, once

1. **eBay keys.** developer.ebay.com, sign in with the eBay account,
   create a Production keyset. Copy the App ID (Client ID) and Cert ID
   (Client Secret).
2. **Give them to GitHub, not to Claude.** Repo Settings, Secrets and
   variables, Actions: add `EBAY_CLIENT_ID` and `EBAY_CLIENT_SECRET`.
3. **Merge this branch to master.** GitHub only runs scheduled Actions
   from the default branch.
4. **eBay shipping settings.** Handling time 5 business days, eBay
   labels with Sendle pickup.
5. **Morning task.** Ask Claude: "schedule /source every morning".

## Rules that do not bend

- Never fetch eBay, Gumtree or Facebook pages by robot, directly or
  through a scraping service. `page_text.js` refuses them.
- Claude never bids, buys or messages sellers. It lists; Aaron acts.
- Keys live in GitHub secrets only. Never in the repo or the chat.
