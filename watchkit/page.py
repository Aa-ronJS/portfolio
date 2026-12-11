#!/usr/bin/env python3
"""Builds W/page.html from W/data: leads, the in-demand list, open wanted ads.

The page also carries the sweep's own files (scripts and state) in a
<script id="store"> block, so a wiped container is rebuilt from the page.

    python3 page.py W                      # W/tools and W/data in, W/page.html out
    python3 page.py --restore page.html W  # put the files back
"""
import base64, gzip, html, json, os, statistics, sys

if '--restore' in sys.argv:
    i = sys.argv.index('--restore')
    src, dest = open(sys.argv[i + 1]).read(), sys.argv[i + 2]
    blob = src.split('<script type="application/json" id="store">')[1].split('</script>')[0]
    for path, b in json.loads(blob).items():
        full = os.path.join(dest, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, 'wb').write(gzip.decompress(base64.b64decode(b)))
        print('restored', path)
    sys.exit()

W = sys.argv[1]
e = html.escape


def J(name, default):
    try:
        return json.load(open(os.path.join(W, 'data', name)))
    except (OSError, ValueError):
        return default


leads, wants, demand, last, cfg = J('leads.json', []), J('wants.json', []), J('demand.json', {}), J('last.json', {}), J('watches.json', {})
notes = J('notes.json', {})   # written by the daily session: {"headline": "...", "save": ["search to save", ...]}
store = {}
for folder in ('tools', 'data'):
    for name in sorted(os.listdir(os.path.join(W, folder))):
        if name.endswith(('.py', '.json')):
            p = os.path.join(W, folder, name)
            store[folder + '/' + name] = base64.b64encode(gzip.compress(open(p, 'rb').read())).decode()

d = lambda n: '$%s' % format(round(n), ',')
link = lambda url, text: '<a href="%s">%s</a>' % (e(url), e(text)) if url else e(text)


def lead_card(x):
    tone = 'match' if x['kind'] == 'match' else 'cheap'
    new = '<span class="new">New</span>' if x.get('found') == last.get('date') else ''
    post = ' + %s post' % d(x['post']) if x.get('post') else ''
    profit = '<p class="in">About %s in it.</p>' % d(x['profit']) if x.get('profit') is not None else ''
    want = ' &middot; ' + link(x['want_url'], 'The wanted ad') if x.get('want_url') else ''
    return '''<article class="lead %s"><header><span class="chip">%s%s</span><span class="price">%s%s</span></header>
<h2>%s</h2><p>%s. %s</p>%s<p class="links">%s%s</p></article>''' % (
        tone, 'Answers a wanted ad' if tone == 'match' else 'Under the going rate', new, d(x['price']), post,
        link(x['url'], x['title']), e(x['watch']), e(x['why'][:1].upper() + x['why'][1:]), profit, link(x['url'], 'Listing'), want)


hot = sorted((v for v in demand.values() if v['n'] >= 2), key=lambda v: (-v['n'], v['what']))[:40]


def hot_row(v):
    pays = 'pays about %s' % d(statistics.median(v['pays'])) if v.get('pays') else 'no price named'
    places = sorted({a['where'] for a in v.get('ads', []) if a.get('where')})
    return '<li><b>%s</b> &middot; asked for %d times &middot; %s%s</li>' % (
        e(v['what']), v['n'], pays, places and ' &middot; ' + e(', '.join(places[:4])) or '')


def want_row(w):
    bits = [w.get('max') and 'pays ' + d(w['max']), w.get('where'), w.get('since')]
    return '<li>%s <span class="dim">%s</span></li>' % (link(w.get('url'), w['title']), e(' · '.join(b for b in bits if b)))


def watch_row(w):
    rate = w.get('rate') and 'going rate ' + d(w['rate']) or 'going rate not known'
    return '<li><b>%s</b> &middot; %d listings &middot; %s <span class="dim">(%s)</span></li>' % (
        e(w['name']), w.get('hits', 0), rate, e(w.get('how', '')))


open_wants = sorted(wants, key=lambda w: (w.get('since', ''), w.get('max') or 0), reverse=True)
save = notes.get('save') or []
page = '''<!DOCTYPE html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Flip Watch</title>
<meta name="claude:search" content="A private watch list for buying and reselling second-hand goods. It lists items for sale under the going rate, items that answer wanted ads, the things people ask for most often, and the open wanted ads. One column of cards and plain lists, updated by a daily sweep.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap">
<style>
/* Layout: one column; leads as cards, the rest as plain lists. Same family as the block watch pages. */
:root { --bg:#f3f3f1; --card:#ffffff; --fg:#1b1d21; --muted:#5d626b; --line:#d9dadd; --match:#1f6f8b; --cheap:#3d7a3a; --warn:#b07a1c;
  --display:"Archivo", "Helvetica Neue", Arial, sans-serif; --body:"Inter", system-ui, -apple-system, sans-serif; }
@media (prefers-color-scheme: dark) { :root { --bg:#111317; --card:#1a1d22; --fg:#e8eaee; --muted:#9ba1ab; --line:#2d3138; --match:#5db8d6; --cheap:#74c26e; --warn:#e0a548; color-scheme:dark } }
* { box-sizing:border-box }
body { margin:0; background:var(--bg); color:var(--fg); font:15px/1.5 var(--body); }
main { max-width:720px; margin:0 auto; padding:24px 16px 48px; display:grid; gap:14px; }
h1 { font:800 1.9rem/1.1 var(--display); margin:0; letter-spacing:-.01em; }
.sub { color:var(--muted); margin:4px 0 0; }
.note { background:var(--card); border:1px solid var(--line); border-radius:6px; padding:12px 16px; margin:0; }
.lead { background:var(--card); border:1px solid var(--line); border-left:5px solid var(--cheap); border-radius:6px; padding:14px 16px; display:grid; gap:6px; min-width:0; }
.lead.match { border-left-color:var(--match) }
.lead header { display:flex; flex-wrap:wrap; justify-content:space-between; gap:8px; align-items:baseline; }
.lead p { margin:0 }
.chip { font:700 .72rem/1 var(--display); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); }
.new { margin-left:8px; color:var(--cheap); }
.price { font-weight:600; font-variant-numeric:tabular-nums; }
.in { font-weight:600; color:var(--cheap); }
h2 { font:700 1.1rem/1.25 var(--display); margin:0; text-wrap:balance; overflow-wrap:anywhere; }
h3 { font:700 .8rem var(--display); letter-spacing:.08em; text-transform:uppercase; margin:14px 0 0; color:var(--muted); }
a { color:inherit; text-underline-offset:3px; }
a:focus-visible { outline:2px solid var(--match); outline-offset:2px; }
.links { display:flex; flex-wrap:wrap; gap:8px; font-weight:600; }
ul { margin:0; padding-left:18px; display:grid; gap:4px; overflow-wrap:anywhere; }
.dim, .plain { color:var(--muted); font-size:.92rem; }
.warn { color:var(--warn); font-weight:500; }
</style></head><body>
<main>
  <div><h1>Flip Watch</h1>
  <p class="sub">Things people are asking for, and things for sale cheap enough to sell on. Last sweep %(date)s. %(nw)d open wanted ads, %(nl)d leads.</p></div>
  %(headline)s
  <h3>Leads</h3>
  %(leads)s
  <h3>Asked for more than once</h3>
  %(hot)s
  %(save)s
  <h3>Open wanted ads</h3>
  %(wants)s
  <h3>Watches</h3>
  %(watches)s
  %(problems)s
  <section class="plain"><h3>How it works</h3><ul>
  <li>Wanted ads come from Gumtree's alert emails. Each is chased for %(days)s days.</li>
  <li>Anything asked for twice or more goes on the in-demand list, with what askers say they will pay.</li>
  <li>A lead answers a wanted ad for less than the asker will pay, or sits far enough under the going rate to clear fees and postage.</li>
  <li>The going rate is worked out from asking prices, not sold prices. A lead means "look at this".</li>
  </ul></section>
</main>
<script type="application/json" id="store">%(store)s</script>
</body></html>
''' % dict(
    date=e(last.get('date') or 'not run yet'), nw=len(wants), nl=len(leads),
    headline=notes.get('headline') and '<p class="note">%s</p>' % e(notes['headline']) or '',
    leads=''.join(lead_card(x) for x in leads[:40]) or '<p class="plain">None yet. A lead needs something for sale that answers a wanted ad or a watch.</p>',
    hot=hot and '<ul>%s</ul>' % ''.join(hot_row(v) for v in hot) or '<p class="plain">Nothing has come up twice yet. This fills in over the first week or two.</p>',
    save=save and '<h3>Searches worth saving on Gumtree</h3><ul>%s</ul>' % ''.join('<li>%s</li>' % e(x) for x in save) or '',
    wants=open_wants and '<ul>%s</ul>' % ''.join(want_row(w) for w in open_wants[:80]) or '<p class="plain">None in yet.</p>',
    watches=last.get('watches') and '<ul>%s</ul>' % ''.join(watch_row(w) for w in last['watches']) or '<p class="plain">None set. A watch is added for each item that keeps being asked for.</p>',
    problems=last.get('problems') and '<p class="warn">Sources that failed on the last sweep: %s</p>' % e('; '.join(last['problems'])) or '',
    days=dict({'want_days': 30}, **cfg.get('settings', {}))['want_days'],
    store=json.dumps(store).replace('</', '<\\/'))
open(os.path.join(W, 'page.html'), 'w').write(page)
print('page', len(page), 'bytes;', len(leads), 'leads;', len(wants), 'wants; store', list(store))
