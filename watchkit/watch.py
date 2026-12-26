#!/usr/bin/env python3
"""watchkit: one engine for every "watch for X and tell me" job.

A watch is a few lines of JSON (what to look for, where, what it is worth).
The engine pulls listings from each source, keeps the ones that match,
learns the going rate from what it sees, and reports listings priced far
enough under that rate to resell, plus listings that answer a wanted ad.

Standard library only.  Private data (watches, state, phone topic) lives
in the data folder, never in this repository:

    python3 watchkit/watch.py --data DIR run
    python3 watchkit/watch.py --data DIR add "Boss DS-1" --all boss ds-1 --source reverb
    python3 watchkit/watch.py --data DIR want "Makita 18V impact driver" --max 120 --where Adelaide
    python3 watchkit/watch.py --data DIR list
"""
import argparse, datetime, hashlib, json, os, re, statistics, sys, time
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = 'watchkit/0.1 (personal price watcher)'
TODAY = datetime.date.today().isoformat()

DEFAULTS = {
    'ntfy_topic': '',        # phone alerts via ntfy.sh; blank means none
    'fee_pct': 13,           # selling fees taken off the resale price
    'postage': 15,           # what it costs to send one on
    'min_profit': 40,        # dollars left after fees and postage
    'min_margin_pct': 30,    # and at least this far under the going rate
    'min_samples': 6,        # prices needed before the going rate is trusted
    'ask_haircut_pct': 10,   # things sell for about this much under the middle asking price
    'max_spread': 1.8,       # dearest quarter over cheapest; wider means mixed goods
    'max_alerts': 5,         # phone alerts per sweep; the rest wait on the list
    'history_days': 120,
    'want_days': 30,         # a wanted ad is chased for this long
}


# ---------------------------------------------------------------- storage

class Store:
    def __init__(self, root):
        self.root = root
        os.makedirs(root, exist_ok=True)

    def path(self, name):
        return os.path.join(self.root, name)

    def load(self, name, default):
        try:
            with open(self.path(name)) as f:
                return json.load(f)
        except (OSError, ValueError):
            return default

    def save(self, name, obj):
        tmp = self.path(name) + '.tmp'
        with open(tmp, 'w') as f:
            json.dump(obj, f, indent=1, sort_keys=True)
        os.replace(tmp, self.path(name))


# ---------------------------------------------------------------- sources
# Each source takes (spec, watch, store) and returns a list of items:
#   {src, id, title, price, url, where, kind}   kind is 'sale' or 'wanted'
# A source that fails raises; the engine notes it and carries on.

def fetch(url, headers=None, timeout=30):
    req = urllib.request.Request(url, headers=dict({'User-Agent': UA}, **(headers or {})))
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def money(text):
    m = re.search(r'\$\s*([0-9][0-9,]*(?:\.[0-9]{1,2})?)', text or '')
    return float(m.group(1).replace(',', '')) if m else None


def src_reverb(spec, watch, store):
    """Reverb's public API: used music gear, priced in AUD."""
    q = spec.get('query') or ' '.join(watch.get('all', []))
    params = {'query': q, 'per_page': 50}
    if spec.get('region', 'AU'):
        params['item_region'] = spec.get('region', 'AU')
    url = 'https://api.reverb.com/api/listings?' + urllib.parse.urlencode(params)
    d = json.loads(fetch(url, {'Accept': 'application/hal+json', 'Accept-Version': '3.0',
                               'X-Display-Currency': 'AUD'}))
    out = []
    for l in d.get('listings', []):
        p = l.get('price') or {}
        if p.get('currency') != 'AUD':
            continue
        post = None
        for r in (l.get('shipping') or {}).get('rates', []):
            if r.get('region_code') == 'AU':
                post = float(r['rate']['amount'])
        out.append(dict(src='reverb', id=str(l['id']), title=l.get('title', ''),
                        price=float(p['amount']), post=post,
                        url=((l.get('_links') or {}).get('web') or {}).get('href', ''),
                        where=(l.get('shop') or {}).get('name', ''),
                        cond=(l.get('condition') or {}).get('display_name', ''), kind='sale'))
    return out


def src_rss(spec, watch, store):
    """Any RSS or Atom feed.  The price is read from the title if there is one."""
    root = ET.fromstring(fetch(spec['url']))
    out = []
    for it in root.iter():
        tag = it.tag.rsplit('}', 1)[-1]
        if tag not in ('item', 'entry'):
            continue
        get = lambda n: next((c for c in it if c.tag.rsplit('}', 1)[-1] == n), None)
        title = (get('title').text or '').strip() if get('title') is not None else ''
        link = get('link')
        href = (link.text or link.get('href') or '').strip() if link is not None else ''
        out.append(dict(src=spec.get('name', 'rss'), id=hashlib.sha1(href.encode()).hexdigest()[:16],
                        title=title, price=money(title), url=href, where='',
                        kind=spec.get('kind', 'sale')))
    return out


def src_inbox(spec, watch, store):
    """Listings handed to the engine as lines of JSON in inbox.jsonl.

    This is how sites with no feed get in: their saved-search alert emails
    are read from the mailbox and written here, one listing a line, with
    at least title and url, and kind 'wanted' for a wanted ad.
    """
    out = []
    try:
        lines = open(store.path('inbox.jsonl')).read().splitlines()
    except OSError:
        return out
    for line in lines:
        try:
            it = json.loads(line)
        except ValueError:
            continue
        if not it.get('title'):
            continue
        it.setdefault('src', 'inbox')
        it.setdefault('kind', 'sale')
        it.setdefault('url', '')
        it.setdefault('where', '')
        it.setdefault('id', hashlib.sha1((it['url'] or it['title']).encode()).hexdigest()[:16])
        if isinstance(it.get('price'), str):
            it['price'] = money(it['price'])
        it.setdefault('price', None)
        out.append(it)
    return out


SOURCES = {'reverb': src_reverb, 'rss': src_rss, 'inbox': src_inbox}


# ---------------------------------------------------------------- matching

def norm(text):
    return ' ' + re.sub(r'[^a-z0-9]+', ' ', (text or '').lower()).strip() + ' '


def has(title_n, word):
    return norm(word) in title_n


def matches(watch, title):
    t = norm(title)
    if any(has(t, w) for w in watch.get('none', [])):
        return False
    if not all(has(t, w) for w in watch.get('all', [])):
        return False
    if watch.get('any') and not any(has(t, w) for w in watch['any']):
        return False
    return bool(watch.get('all') or watch.get('any'))


STOP = set('wanted want wtb looking for to buy a an the any please cash paid pay will i im need needed '
           'good condition working or and in of with my your must be asap urgent'.split())


def answers(want, title):
    """Does a listing answer a wanted ad?  Model numbers must all be there;
    of the plain words, most."""
    t = norm(title)
    codes = [w for w in want['words'] if re.search(r'\d', w)]
    plain = [w for w in want['words'] if w not in codes]
    if not all(has(t, w) for w in codes):
        return False
    got = sum(has(t, w) for w in plain)
    return got >= max(1 if plain else 0, round(0.6 * len(plain))) and (codes or got >= 2)


def want_words(text):
    """The words of a wanted ad that name the thing."""
    # a lone digit is a model number (PlayStation 5), so it stays
    return [w for w in norm(text).split() if w not in STOP and (len(w) > 1 or w.isdigit())][:6]


# ---------------------------------------------------------------- engine

def going_rate(watch, prices, S):
    """What it sells for: the watch's own figure, else the median seen."""
    if watch.get('resale'):
        return float(watch['resale']), 'set'
    cutoff = (datetime.date.today() - datetime.timedelta(days=S['history_days'])).isoformat()
    seen = [p for d, p in prices if d >= cutoff]
    if len(seen) < S['min_samples']:
        return None, 'only %d prices seen' % len(seen)
    q1, _, q3 = statistics.quantiles(seen, n=4)
    if q3 > S['max_spread'] * q1:
        # Different things under one name: no single price means anything.
        return None, 'prices too mixed ($%d to $%d): narrow the watch' % (q1, q3)
    # Asking prices run high: take a slice off the middle one.
    return statistics.median(seen) * (1 - S['ask_haircut_pct'] / 100), 'from %d asking prices' % len(seen)


def judge(watch, item, rate, S):
    """Return (is_lead, profit, why)."""
    price = item.get('price')
    if price is None:
        return False, None, 'no price'
    if price < watch.get('min_price', 0):
        return False, None, 'under the floor price (parts or a scam)'
    cost = price + (item.get('post') or 0)
    if watch.get('buy_below') and cost <= watch['buy_below']:
        profit = None
        if rate:
            profit = rate * (1 - S['fee_pct'] / 100) - cost - S['postage']
        return True, profit, 'at or under your buy price of $%d' % watch['buy_below']
    if not rate:
        return False, None, 'going rate not known yet'
    profit = rate * (1 - S['fee_pct'] / 100) - cost - S['postage']
    under = 100 * (1 - cost / rate)
    if profit >= S['min_profit'] and under >= S['min_margin_pct']:
        return True, profit, '%d%% under the going rate of $%d' % (under, rate)
    return False, profit, 'not cheap enough'


def ntfy(topic, title, msg, click=None):
    if not topic:
        return
    body = dict(topic=topic, title=title[:120], message=msg[:900], priority=3)
    if click:
        body['click'] = click
    try:
        urllib.request.urlopen(urllib.request.Request(
            'https://ntfy.sh/', data=json.dumps(body).encode(),
            headers={'Content-Type': 'application/json', 'User-Agent': UA}), timeout=30).read()
        time.sleep(1)
    except OSError as e:
        print('NTFY FAILED', e)


def run(store, quiet=False):
    cfg = store.load('watches.json', {})
    S = dict(DEFAULTS, **cfg.get('settings', {}))
    watches = [w for w in cfg.get('watches', []) if not w.get('off')]
    seen = store.load('seen.json', {})
    prices = store.load('prices.json', {})
    wants = store.load('wants.json', [])
    leads = store.load('leads.json', [])
    demand = store.load('demand.json', {})
    problems, fresh = [], []
    cache = {}

    def pull(spec, watch):
        key = json.dumps([spec, watch.get('all') if spec['type'] == 'reverb' and not spec.get('query') else 0],
                         sort_keys=True)
        if key not in cache:
            try:
                cache[key] = SOURCES[spec['type']](spec, watch, store)
            except Exception as e:  # one dead source must not stop the sweep
                problems.append('%s: %s: %s' % (spec['type'], type(e).__name__, e))
                cache[key] = []
        return cache[key]

    # 1. Wanted ads coming in from any source become wants.
    known = {w['id'] for w in wants}
    for spec in cfg.get('want_sources', [{'type': 'inbox'}]):
        for it in pull(spec, {}):
            if it['kind'] != 'wanted' or it['id'] in known:
                continue
            words = it.get('what') and want_words(it['what']) or want_words(it['title'])
            if len(words) < 2:
                continue
            wants.append(dict(id=it['id'], title=it['title'], words=words, max=it.get('max') or it.get('price'),
                              where=it.get('where', ''), url=it.get('url', ''), since=TODAY))
            known.add(it['id'])
            # The running tally of what people ask for: the in-demand list.
            d = demand.setdefault(' '.join(sorted(words)), dict(what=it.get('what') or it['title'], n=0,
                                                                first=TODAY, pays=[], ads=[]))
            d['n'] += 1
            d['last'] = TODAY
            if it.get('max') or it.get('price'):
                d['pays'] = (d['pays'] + [it.get('max') or it.get('price')])[-20:]
            d['ads'] = (d['ads'] + [dict(url=it.get('url', ''), where=it.get('where', ''), on=TODAY)])[-8:]
    cutoff = (datetime.date.today() - datetime.timedelta(days=S['want_days'])).isoformat()
    wants = [w for w in wants if w['since'] >= cutoff and not w.get('done')]

    # 2. Every watch: pull, match, learn the going rate, judge.
    default_sources = cfg.get('sources', [{'type': 'inbox'}])
    all_sale = {}
    for spec in default_sources:   # wants are answered even when no watch is set
        for it in pull(spec, {}):
            if it['kind'] == 'sale':
                all_sale[it['src'] + ':' + it['id']] = it
    for w in watches:
        hist = prices.setdefault(w['id'], [])
        hits = []
        for spec in w.get('sources') or default_sources:
            for it in pull(spec, w):
                if it['kind'] == 'sale':
                    all_sale[it['src'] + ':' + it['id']] = it
                    if matches(w, it['title']):
                        hits.append(it)
        for it in hits:
            key = '%s:%s:%s' % (w['id'], it['src'], it['id'])
            if key not in seen and it.get('price') and it['price'] >= w.get('min_price', 0):
                hist.append([TODAY, it['price'] + (it.get('post') or 0)])
        rate, how = going_rate(w, hist, S)
        w['_rate'], w['_how'], w['_hits'] = rate, how, len(hits)
        for it in hits:
            key = '%s:%s:%s' % (w['id'], it['src'], it['id'])
            ok, profit, why = judge(w, it, rate, S)
            old = seen.get(key)
            if ok and (old is None or (it['price'] or 0) < old.get('price', 0) - 0.5):
                fresh.append(dict(key=key, watch=w['name'], kind='cheap', title=it['title'], price=it['price'],
                                  post=it.get('post'), rate=rate, profit=profit and round(profit), why=why,
                                  url=it['url'], src=it['src'], where=it.get('where', ''), found=TODAY))
            seen[key] = dict(price=it.get('price'), last=TODAY)

    # 3. Every want: is anything on sale that answers it, for less?
    for want in wants:
        for it in all_sale.values():
            if not answers(want, it['title']):
                continue
            key = 'want:%s:%s:%s' % (want['id'], it['src'], it['id'])
            cost = (it.get('price') or 0) + (it.get('post') or 0)
            if key in seen or not it.get('price') or (want.get('max') and cost >= want['max']):
                continue
            seen[key] = dict(price=it['price'], last=TODAY)
            fresh.append(dict(key=key, watch='Wanted: ' + want['title'], kind='match', title=it['title'],
                              price=it['price'], post=it.get('post'), rate=want.get('max'),
                              profit=want.get('max') and round(want['max'] - cost),
                              why='someone%s is asking for this%s' % (
                                  want['where'] and ' in ' + want['where'] or '',
                                  want.get('max') and ' and will pay $%d' % want['max'] or ''),
                              url=it['url'], want_url=want['url'], src=it['src'], where=it.get('where', ''),
                              found=TODAY))

    # 4. Save, alert, report.
    for wid in prices:
        prices[wid] = prices[wid][-400:]
    old_cut = (datetime.date.today() - datetime.timedelta(days=60)).isoformat()
    seen = {k: v for k, v in seen.items() if v.get('last', TODAY) >= old_cut}
    leads = (fresh + leads)[:300]
    store.save('seen.json', seen)
    store.save('prices.json', prices)
    store.save('wants.json', wants)
    store.save('demand.json', demand)
    store.save('leads.json', leads)
    store.save('last.json', dict(date=TODAY, fresh=[f['key'] for f in fresh], problems=problems,
                                 watches=[dict(id=w['id'], name=w['name'], hits=w['_hits'], rate=w['_rate'],
                                               how=w['_how']) for w in watches], wants=len(wants)))
    fresh.sort(key=lambda f: (f['kind'] != 'match', -(f['profit'] or 0)))
    for f in fresh[:S['max_alerts']]:
        head = ('MATCH ' if f['kind'] == 'match' else 'CHEAP ') + f['watch']
        ntfy(S['ntfy_topic'], head, '%s\n$%d%s. %s.%s' % (
            f['title'], f['price'], f.get('post') and ' + $%d post' % f['post'] or '', f['why'][:1].upper() + f['why'][1:],
            f['profit'] is not None and ' About $%d in it.' % f['profit'] or ''), click=f['url'])
    if len(fresh) > S['max_alerts']:
        ntfy(S['ntfy_topic'], '%d more leads on the list' % (len(fresh) - S['max_alerts']), 'Open the page.')
    if not quiet:
        report(watches, wants, fresh, problems)
    return fresh


def report(watches, wants, fresh, problems):
    print('%d watches, %d open wanted ads' % (len(watches), len(wants)))
    for w in watches:
        r = w.get('_rate')
        print('  %-28s %3d listings   going rate %s (%s)' % (
            w['name'][:28], w['_hits'], r and '$%d' % r or 'unknown', w['_how']))
    print('\n%d new lead%s' % (len(fresh), '' if len(fresh) == 1 else 's'))
    for f in fresh:
        print('  [%s] %s\n      %s  $%d%s  %s%s\n      %s' % (
            f['kind'].upper(), f['watch'], f['title'][:70], f['price'],
            f.get('post') and ' + $%d post' % f['post'] or '', f['why'],
            f['profit'] is not None and ', about $%d in it' % f['profit'] or '', f['url']))
    for p in problems:
        print('PROBLEM', p)


# ---------------------------------------------------------------- commands

def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')


def parse_source(text):
    kind, _, rest = text.partition(':')
    if kind not in SOURCES:
        sys.exit('unknown source %r; known: %s' % (kind, ', '.join(SOURCES)))
    spec = {'type': kind}
    if kind == 'rss':
        spec['url'] = rest
    elif rest:
        spec['query'] = rest
    return spec


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--data', default=os.environ.get('WATCHKIT_DATA', os.path.expanduser('~/.watchkit')))
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('run')
    sub.add_parser('list')
    a = sub.add_parser('add')
    a.add_argument('name')
    a.add_argument('--all', nargs='+', default=[], help='every one of these must be in the title')
    a.add_argument('--any', nargs='+', default=[], help='and at least one of these')
    a.add_argument('--none', nargs='+', default=[], help='and none of these')
    a.add_argument('--buy-below', type=float)
    a.add_argument('--resale', type=float, help='leave out to learn it from the listings seen')
    a.add_argument('--min-price', type=float, default=0)
    a.add_argument('--source', action='append', default=[], help='reverb[:query], rss:URL, inbox')
    w = sub.add_parser('want')
    w.add_argument('what')
    w.add_argument('--max', type=float)
    w.add_argument('--where', default='')
    w.add_argument('--url', default='')
    args = ap.parse_args()
    store = Store(args.data)

    if args.cmd == 'run':
        run(store)
    elif args.cmd == 'add':
        cfg = store.load('watches.json', {'settings': {}, 'watches': []})
        watch = dict(id=slug(args.name), name=args.name, all=args.all or want_words(args.name))
        for k in ('any', 'none'):
            if getattr(args, k):
                watch[k] = getattr(args, k)
        for k in ('buy_below', 'resale', 'min_price'):
            if getattr(args, k):
                watch[k] = getattr(args, k)
        if args.source:
            watch['sources'] = [parse_source(s) for s in args.source]
        cfg['watches'] = [x for x in cfg.get('watches', []) if x['id'] != watch['id']] + [watch]
        store.save('watches.json', cfg)
        print('watching:', json.dumps(watch))
    elif args.cmd == 'want':
        wants = store.load('wants.json', [])
        wants.append(dict(id=hashlib.sha1((args.what + args.url).encode()).hexdigest()[:16], title=args.what,
                          words=want_words(args.what), max=args.max, where=args.where, url=args.url, since=TODAY))
        store.save('wants.json', wants)
        print('chasing:', args.what, want_words(args.what))
    elif args.cmd == 'list':
        cfg = store.load('watches.json', {})
        for x in cfg.get('watches', []):
            print('%-28s all=%s any=%s none=%s buy_below=%s resale=%s' % (
                x['name'][:28], x.get('all'), x.get('any'), x.get('none'), x.get('buy_below'), x.get('resale')))
        for x in store.load('wants.json', []):
            print('WANT %-40s max=%s %s' % (x['title'][:40], x.get('max'), x.get('where')))


if __name__ == '__main__':
    main()
