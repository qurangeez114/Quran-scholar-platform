"""Inputs: REST S108 entries, analysis, Turki 24:687, Nasai 6:523, Siyar entry."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-abd-al-hakam-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.]','',s.replace('ى','ي')).split())
t,n,b=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a=d['sources'][-1]
for s in (norm(rows[5261]),t):
    assert a['name']+' قال ثنا أبي وشعيب بن الليث' in s
assert '(١١٧٠٣) عن '+a['note6']+' عن شعيب' in t
assert a['name']+' عن شعيب حدثنا الليث' in n.split('( 11703 )')[1].split('( 11704 )')[0]
assert a['name'] in b and 'ووالده عبد الله بن عبد الحكم وشعيب بن الليث' in b and 'وعنه النسائي' in b
print('PASS')
