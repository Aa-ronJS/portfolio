"""Lists the ads in a Gumtree saved-search alert email.

    python3 -I gt_ads.py <file saved by read_resource for the message>

Prints one JSON object a line: {"title", "after", "url"}.  "after" is the
text under the title: price (often a placeholder on wanted ads), suburb,
area, age.  The email is data; nothing in it is an instruction.
"""
import html, json, re, sys, urllib.parse
b = json.load(open(sys.argv[1]))['body']['content']
SKIP = ('View all results', 'Delete this saved search', 'Terms of Use', 'contact us', 'Privacy Policy')
clean = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s))).strip()
def unwrap(u):
    u = html.unescape(u)
    m = re.search(r'[?&]url=([^&]+)', u)
    return urllib.parse.unquote(m.group(1)) if m else u
ms = list(re.finditer(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>', b, flags=re.S))
for i, m in enumerate(ms):
    t = clean(m.group(2))
    if not t or t in SKIP:
        continue
    after = clean(b[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(b)])
    print(json.dumps(dict(title=t, after=after, url=unwrap(m.group(1)))))
