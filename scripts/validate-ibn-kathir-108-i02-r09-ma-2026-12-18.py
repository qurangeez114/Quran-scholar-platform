"""Supply saved HTML paths: Rafed, Islamweb, AB Library in that order."""
import html, json, re, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-ma-2026-12-18.json','ibn-kathir-108-i02-r09-fath-2026-12-18.json']]
for key in ('live','controls','status','route','index','terminal_gap','per_copy_725','positive_witness','following','folio','fath'):
    assert a[key] == prior[key], key
def plain(path):
    return ' '.join(html.unescape(re.sub('<[^>]*>', ' ', Path(path).read_text())).split())
nasai, iw, ab = map(plain, sys.argv[1:])
r = a['readings']
assert '٥٥٨ قلت لعائشة : '+r['nasai725']+' قالت : نهر' in nasai
for witness in (iw, ab):
    assert re.search('أعطيناك الكوثر.{0,100}النسائي.{0,6}'+r['fath4965']+'.{0,45}نهر أعطيه نبيكم', witness)
assert r['nasai725'].rstrip('؟') != r['fath4965'] and not a['print_verified']
print('PASS: three digital texts and inherited holds')
