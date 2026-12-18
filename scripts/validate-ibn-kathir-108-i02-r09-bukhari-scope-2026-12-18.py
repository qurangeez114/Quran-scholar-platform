"""Pass a JSON list of id/content records from the four Ibn Kathir rows."""
import hashlib, json, re, sys
from pathlib import Path
stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a, prior = [json.loads((stage / name).read_text()) for name in ['ibn-kathir-108-i02-r09-bukhari-scope-2026-12-18.json','ibn-kathir-108-i02-r09-risala-11641-2026-12-18.json']]
for key in ('live','controls','status','route','risala','kubra','scan','folio'):
    assert a[key] == prior[key], key
rows = {r['id']:r['content'] for r in json.loads(Path(sys.argv[1]).read_text())}
b, live = a['bukhari'], a['live']
ar = rows[live['arabic_id']]
assert hashlib.md5(ar.encode()).hexdigest() == live['arabic_md5']
ar = ' '.join(re.sub('[\u064b-\u065f]', '', ar).split())
block = ar.split('حدثنا خالد بن يزيد الكاهلي، حدثنا إسرائيل')[1].split('.')[0]
assert 'أبي عبيدة، عن عائشة' in block and live['normalized'] in block
assert live['normalized'].replace('[عظيم] ', '') == b['answer']
assert b['banks'] in block and b['vessels'] in block and 'بطنان' not in block
assert 'مطرف' in b['parallel'] and 'مطرف' not in block
for i in live['ibn_kathir_english_ids']:
    en = rows[i]
    assert hashlib.md5(en.encode()).hexdigest() == live['ibn_kathir_content_md5_each']
    assert re.search('domes of hollowed pearl.{1,35}Jibril.{1,100}wording of Al-Bukhari', en)
    assert not re.search("a['’‘ ]?ish[aā]|abu [‘’']?ubaid", en, re.I)
print('PASS: four live hashes and report-specific markers; no semantic completeness inference')
