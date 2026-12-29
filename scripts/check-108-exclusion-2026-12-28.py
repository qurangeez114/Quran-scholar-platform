"""REST entries, analysis, Ibn Kathir p497 and Muslim 400a Arabic, Nawawi gloss."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-exclusion-2026-12-28.json').read_text())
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
for s in (a,k):
    assert s.index(w['ahmad']) < s.index('ترد عليه أمتي') < s.index('ميزابان') < s.index(w['transition'])
    assert w['basin'] not in s.split(w['transition'])[0]
for s in (a,k,m,e):
    assert s.index(w['muslim']) < s.index(w['basin']) < s.index('آنيته عدد النجوم')
assert e.index(w['basin']) < e.index('has promised me') < e.index('a pond where my Ummah will be brought')
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
c=d['counts']
for s in (a,k):
    assert s.index(c['ahmad']) < s.index(c['commentary']) < s.index(w['transition'])
assert c['note'] in a
for s in (a,k,m,e):
    clause=s.split(w['basin'],1)[1].split('فيختلج',1)[0]
    assert clause.replace('(٢)','').strip(' ،') == (c['embedded'] if s==e else c['muslim'])
assert e.index(c['embedded']) < e.index(c['english'])
u=d['exclusion']
for s in (a,k):
    assert c['ahmad']+'، '+u['ahmad'] in s.split(w['transition'])[0]
for s in (a,k,m,e):
    assert s.split(w['basin'],1)[1].split('فأقول',1)[0].strip(' ،').endswith(u['muslim'])
assert u['english']+' and I will say' in e
assert u['gloss'] in re.sub('[ً-ْ]','',Path(sys.argv[5]).read_text())
print('PASS')
