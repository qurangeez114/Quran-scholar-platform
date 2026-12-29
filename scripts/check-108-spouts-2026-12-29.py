"""REST entries, analysis, Ibn Kathir p497 and full Arabic Muslim 2300, 2301a."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-spouts-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
i,a,b=[' '.join(re.sub('[ً-ْ]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
u=d['spouts']
for s in (i,k):
    assert s.index('وقد ورد في صفة الحوض') < s.index(u['comment']) < s.index('وأن عليه آنية عدد نجوم السماء') < s.index(w['transition'])
assert a.index('أبي ذر') < a.index('ما آنية الحوض') < a.index(u['vessels']) < a.index(u['dharr']) < a.index('وأحلى من العسل')
assert b.index('ثوبان') < b.index('وسئل عن شرابه') < b.index(u['thawban']) < b.index('والآخر من ورق')
assert all('الكوثر' not in s for s in (a,b))
assert not re.search('ميزاب|spout|pipe|gutter|channel',r[11079],re.I)
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
