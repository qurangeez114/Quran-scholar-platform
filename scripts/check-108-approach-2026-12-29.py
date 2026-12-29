"""REST entries, analysis, vocalized Nasai 904, Ibn Kathir p497, vocalized Muslim 400a."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-approach-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
n=d['nasai']
a,i,m=[Path(p).read_text() for p in sys.argv[3:]]
u=d['approach']
assert u['nasai'] in a and u['muslim'] in m
def plain(s):
    return ' '.join(re.sub('[ً-ْ]','',s).split())
assert 'عدد الكواكب ترده على أمتي فيختلج' in plain(a)
assert 'هو حوض '+u['live'] in plain(m)
for s in (plain(i),k):
    left,right=s.split(w['transition'],1)
    assert left.index(w['ahmad']) < left.index(u['live']) < left.index('ميزابان')
    assert 'هو حوض '+u['live'] in right
e=plain(r[11079])
assert e.index('هو حوض '+u['live']) < e.index(u['english'])
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
