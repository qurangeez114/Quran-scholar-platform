"""REST entries, analysis, Arabic Dawud 4747, Ibn Kathir p497, Muslim 400a."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-relation-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
a,i,m=[' '.join(re.sub('[ً-ْ]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
u=d['relation']
assert u['dawud'] in a and u['muslim'] not in a
assert u['muslim'] in m and u['dawud'] not in m
for s in (i,k):
    assert s.index(w['ahmad']) < s.index(u['comment']) < s.index(w['transition']) < s.index(u['muslim'])
e=re.sub('[ً-ْ]','',r[11079])
assert e.index(u['muslim']) < e.index(d['approach']['english'])
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
