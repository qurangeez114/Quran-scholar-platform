"""REST 108 entries and analysis, Risala 13306 and Qurtuba 13330 Arabic text."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-risala-13306-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،]','',s).split())
for k,r in d['readings'].items():
    assert r in rows[int(k)].split('كَأَعْنَاقِ الْجُزُر')[1][:350]
assert 'عبد الله بن مسلم بن شهاب عن أنس' in clean(rows[48457]).split('أبو سلمة الخزاعي')[1][:160]
a,b=[Path(f).read_text() for f in sys.argv[3:]]
r=d['sources'][-2]['reply']
assert r in a and len(set(map(clean,[r,*d['readings'].values()])))==3
for num,t in [('13306',a),('13330',b)]:
    assert num in t and d['sources'][-1]['chain'] in clean(t)
    assert clean(r) in clean(t)
print('PASS')
