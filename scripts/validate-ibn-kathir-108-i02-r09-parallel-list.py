import json, re
from pathlib import Path

d = json.loads((Path(__file__).resolve().parents[1] / 'data/tafsir/staging/ibn-kathir-108-i02-r09-parallel-list-2026-12-17.json').read_text())
tail = re.sub('[ً-ٟ]', '', d['bukhari_arabic_tail'])
row = d['row_unvocalized'].removeprefix('ثم قال البخاري: ').rstrip('.').replace('،', '')
assert tail.split()[1] == 'زكرياء'
assert tail.replace('زكرياء', 'زكريا') == row
assert row.split(' عن ') == ['رواه زكريا وأبو الأحوص ومطرف', 'أبي إسحاق']
assert 'من طريق مطرف' in d['following'] and 'أحمد' not in tail
assert d['controls']['holds'] == 48 and not d['status']['published']
print('PASS: parallel list, spelling delta, citation boundary')
