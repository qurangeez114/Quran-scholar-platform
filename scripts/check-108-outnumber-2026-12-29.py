"""REST entries, analysis, Arabic Nasai 904, Kubra 11702, Ibn Kathir p497, Muslim 400a."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-outnumber-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
n=d['nasai']
c=d['counts']
a,b,i,m=[' '.join(re.sub('[ً-ْ]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
for s in (a,b):
    pos=-1
    for anchor in n['route']+[c['nasai'],'ترده','أمتي']:
        pos=s.index(anchor,pos+1)
for s in (k,i):
    left,right=s.split('ولفظ مسلم',1)
    assert left.index('ترد عليه أمتي') < left.index(c['ahmad']) < left.index('يختلج')
    assert right.index('ترد عليه أمتي') < right.index(c['muslim']) < right.index('فيختلج')
assert m.index('ترد عليه أمتي') < m.index(c['muslim']+' فيختلج')
e=re.sub('[ً-ْ]','',r[11079])
assert e.index('ترد عليه أمتي') < e.index(c['embedded']) < e.index('my Ummah will be brought') < e.index(c['english'])
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
