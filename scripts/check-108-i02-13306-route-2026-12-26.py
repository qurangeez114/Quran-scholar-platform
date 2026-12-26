"""Inputs: REST S108 entries, analysis and Arnaut 21:30–31 transcription."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-13306-route-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def bare(s):
    return re.sub('[ً-ْ]','',s)
s=bare(Path(sys.argv[3]).read_text()).split('١٣٣٠٦-')[1].split('١٣٣٠٧-')[0]
a=d['sources'][-1]
assert a['anchor'] in s and a['reply'] in s
assert 'أخو ابن شهاب' in s
assert 'عن عبد الله بن مسلم بن شهاب، عن أنس' in bare(rows[48457])
for k,t in d['readings'].items():
    assert t in rows[int(k)] and bare(t)!=a['reply']
print('PASS')
