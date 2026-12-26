"""Inputs: REST S108 entries, analysis and AB Library 5643 p523 plain text."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-nasai-11703-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def bare(s):
    return re.sub('[ً-ْ]','',s)
s=' '.join(Path(sys.argv[3]).read_text().split())
a=d['sources'][-1]
parts=re.findall(r'\( 11703 \) (.*?) \( 11704 \)',s)
assert parts
for p in parts:
    assert 'عن شعيب حدثنا الليث' in p and a['anchor'] in p
    assert 'قال عمر' in p and p.endswith('قال '+a['reply']) and 'يا عمر' not in p
assert 'عن عبد الله بن مسلم بن شهاب، عن أنس' in bare(rows[48457])
assert a['reply']+' يا عمر' in bare(rows[11079])
print('PASS')
