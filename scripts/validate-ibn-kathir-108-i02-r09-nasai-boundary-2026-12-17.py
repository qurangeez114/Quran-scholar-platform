"""Run with a saved Rafed HTML response from positive_witness."""
import json, re, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-nasai-boundary-2026-12-17.json','ibn-kathir-108-i02-r09-nasai-lacuna-2026-12-17.json']]
for key in ('live','controls','status','route','index','terminal_gap','per_copy_725','positive_witness','following'):
    assert a[key] == prior[key], key
html = Path(sys.argv[1]).read_text(encoding='utf8')
def page(num):
    body = html.split(f'id="pg{num}">',1)[1].split('class="pgnum"',1)[0]
    return [' '.join(re.sub('<[^>]+>', '', s).split()) for s in body.split('<p class=rfdLine>',1)]
(first, notes), (second, gloss) = map(page, a['pages'])
chain = first.split('[٧٢٥]')[1]
answer, following = second.split(a['next_report'])
assert chain.endswith('عن أبي عبيدة قال :') and '١٧٧٩٥' in notes
assert answer.startswith('قلت لعائشة') and a['answer'] in answer
assert 'أنس بن مالك' in following and 'أنس بن مالك' not in chain + answer
assert a['commentary'] not in answer and a['commentary'] in gloss and '٨ / ٧٣٢' in gloss
assert a['folio'] is None
print('PASS: 725 page join, gloss and 726 separated')
