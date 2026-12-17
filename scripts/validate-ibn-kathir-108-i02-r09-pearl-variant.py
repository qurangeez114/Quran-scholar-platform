import json
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-pearl-variant-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-ahmad-26403-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','legacy'):
    assert a[key] == prior[key], key
r, w = a['risala'], a['islamweb']
assert r['url'] == prior['source'] and w['siglum'] is None
assert r['reading'].split()[1] == 'در'
assert w['reading'] == r['reading'].replace('در', r['rejected'])
assert a['live_bukhari'].endswith(' در مجوف') and not a['legacy_page_verified']
print('PASS: variant, witness separation and holds')
