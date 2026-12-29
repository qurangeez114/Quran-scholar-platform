import json
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a = json.loads((stage / 'ibn-kathir-108-i02-r09-ahmad-26403-2026-12-17.json').read_text())
prior = json.loads((stage / 'ibn-kathir-108-i02-r09-nasai-11705-2026-12-17.json').read_text())
for key in ('following','live','controls','status','route','location'):
    assert a[key] == prior[key], key
assert a['comparison'] == prior['source']
assert prior['chain'].split(' عن ')[1:] == ['مطرف','أبي إسحاق','أبي عبيدة']
opening, ish, ub = a['chain'].split(' عن ')
assert opening == 'حدثنا أسباط بن محمد قال حدثنا مطرف'
assert (ish, ub) == ('أبي إسحاق السبيعي','أبي عبيدة بن عبد الله')
assert not a['legacy_page_verified']
print('PASS: route, location dialogue, holds and pagination boundary')
