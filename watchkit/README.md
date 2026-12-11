# watchkit

One engine for every "watch for X and tell me" job, so a new watcher is a
line of settings and not a new script. Built for buying under the going
rate and selling on, and for answering wanted ads.

    python3 watchkit/watch.py --data DIR add "Boss DS-1 pedal" --all boss ds-1 --none adapter --min-price 30 --source reverb
    python3 watchkit/watch.py --data DIR want "Shure SM58 microphone" --max 150 --where Adelaide
    python3 watchkit/watch.py --data DIR run
    python3 watchkit/test_watch.py        # offline check, made-up listings

`DIR` holds the watches, the state and the phone topic. Keep it out of
this repository (it is public). A scheduled session keeps `DIR` in its
scratchpad and backs it up to a private artifact, the same way the block
sweeps do.

## What a sweep does

1. Pulls listings from each source.
2. Turns incoming wanted ads into wants, chased for 30 days.
3. For each watch, keeps listings whose title has every `all` word, one
   `any` word if given, and no `none` word.
4. Works out the going rate: `resale` if the watch sets one, otherwise the
   middle asking price it has seen, less 10%. If the prices are too spread
   out the watch is covering different things and gets no rate until it is
   narrowed.
5. Reports a listing once, as **CHEAP** (at or under `buy_below`, or far
   enough under the going rate to clear fees, postage and `min_profit`) or
   **MATCH** (it answers a wanted ad for less than the asker will pay).
6. Sends the best five to the phone (ntfy) and writes `leads.json`.

Settings and their defaults are at the top of `watch.py`.

Wanted ads are also tallied in `demand.json`: anything asked for more
than once is the in-demand list. `page.py W` builds the page from
`W/data` and packs `W/tools` and `W/data` into it, so the published page
is the backup (`page.py --restore page.html W` puts them back).

## Sources

| Source   | What it reads                                  | State        |
|----------|------------------------------------------------|--------------|
| `reverb` | Reverb's public API (used music gear, in AUD)  | live         |
| `rss`    | any RSS or Atom feed, price read from the title | live         |
| `inbox`  | `DIR/inbox.jsonl`, one listing a line          | live, needs a feeder |

A new source is one function in `watch.py` that returns a list of
`{src, id, title, price, url, where, kind}` and a line in `SOURCES`.

`inbox` is the way in for sites with no feed. Gumtree and eBay turn
automated readers away, so they are not scraped. Their saved-search
alert emails are read from the mailbox instead and each ad is written to
`inbox.jsonl` (`"kind": "wanted"` for a wanted ad, with `max` if the
asker names a price).

## Limits worth knowing

- The going rate comes from asking prices, not sold prices. Treat a
  CHEAP lead as "look at this", not as a guaranteed margin, until the
  watch has a `resale` figure checked against real sales.
- Keep watches narrow: one model, not one brand. `--none` is for the
  accessories and parts that share the name; `--min-price` drops them
  too.
