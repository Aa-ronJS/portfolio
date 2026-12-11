"""python3 watchkit/test_watch.py : the engine against made-up listings, no network."""
import json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
import watch

d = tempfile.mkdtemp()
st = watch.Store(d)
st.save('watches.json', {'settings': {'min_samples': 4}, 'watches': [
    {'id': 'drill', 'name': 'Makita DHP481', 'all': ['makita', 'dhp481'], 'none': ['faulty'], 'min_price': 40},
    {'id': 'mixed', 'name': 'Anything Makita', 'all': ['makita']},
    {'id': 'fixed', 'name': 'Weber Q', 'all': ['weber', 'q'], 'buy_below': 100, 'resale': 250}]})
rows = [('Makita DHP481 hammer drill skin', 150), ('makita dhp481 18v', 160), ('Makita DHP481 drill', 155),
        ('MAKITA DHP481 Z', 170), ('Makita DHP481 kit', 165), ('Makita dhp481 skin only', 150), ('Makita DHP481 barely used', 60), ('Makita DHP481 faulty', 20),
        ('Makita DHP481 chuck key', 5), ('Makita 36V mower', 900), ('Weber Q 2200', 90), ('Weber Q 3200', 300)]
with open(st.path('inbox.jsonl'), 'w') as f:
    for i, (t, p) in enumerate(rows):
        f.write(json.dumps({'title': t, 'price': '$%d' % p, 'url': 'http://x/%d' % i}) + '\n')
    f.write(json.dumps({'title': 'WANTED: Weber Q 3200 bbq', 'kind': 'wanted', 'max': 400, 'where': 'Adelaide',
                        'url': 'http://x/w'}) + '\n')
    f.write('not json\n')
fresh = watch.run(st, quiet=True)
got = {(x['kind'], x['title']) for x in fresh}
assert ('cheap', 'Makita DHP481 barely used') in got, got          # far under the going rate
assert ('cheap', 'Weber Q 2200') in got, got                       # under the set buy price
assert ('match', 'Weber Q 3200') in got, got                       # answers the wanted ad, for less
assert not any('faulty' in t or 'chuck' in t for _, t in got), got  # excluded word, under the floor
assert not any(x['watch'] == 'Anything Makita' for x in fresh), got  # mixed prices are not trusted
last = st.load('last.json', {})
assert 'too mixed' in [w for w in last['watches'] if w['id'] == 'mixed'][0]['how']
assert watch.run(st, quiet=True) == []                              # nothing is reported twice
dem = st.load('demand.json', {})
assert dem['3200 bbq weber']['n'] == 1 and dem['3200 bbq weber']['pays'] == [400], dem
print('ok')
