"""REST entries, analysis, Ibn Kathir p497 and Muslim 400a Arabic and Abu Dawud 4747 Arabic (vocalized)."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-announcement-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
a,m=[' '.join(re.sub('[ً-ْ]','',Path(p).read_text()).split()) for p in sys.argv[3:5]]
e=re.sub('[ً-ْ]','',r[11079])
b=re.sub('[ً-ْ]','',Path(sys.argv[5]).read_text())
u=d['announcement']
for s in (a,k):
    left,right=s.split(w['transition'],1)
    assert '"'+u['ahmad']+'"' in left and '"'+u['muslim']+'"' in right
for s,expected in [(m,u['muslim']),(b,u['ahmad'])]:
    assert re.findall(r'"\s*([^"]*آنفا سورة)\s*"',s.replace('\u200f',''))==[expected.replace('علي','على')]
assert '«'+u['embedded']+'»' in e and u['english'] in e
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
