"""REST entries and analysis, Arabic Bayhaqi 128 through start of 130 and Ahmad 5913."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-bayhaqi-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b=[' '.join(re.sub('[ً-ْ،:]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
w=d['bayhaqi']
m,n=a.split('١٢٨ -')[1].split('١٣٠ -')[0].split('١٢٩ -')
assert w['route128'] in m and 'المرجان صدق ابن عباس' in m
assert w['route129'] in n and 'صدق ابن عباس' not in n
assert n.index('هو الخير الكثير') < n.index(w['speech129']) < n.index('أشد بياضا من الثلج')
assert 'ريح المسك قال صدق ابن عباس' in b and w['closing_speaker'] is None
assert 'ورقاء قال ... وقال عطاء' in k and 'runs over pearls. Its water is whiter than milk' in r[11079]
print('PASS')
