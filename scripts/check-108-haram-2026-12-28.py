"""REST entries, analysis, Jarh 1261 opening and Tabarani 2959 opening."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-haram-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b=[re.sub('[ً-ْ]','',Path(p).read_text()).replace('أخبرنى','أخبرني') for p in sys.argv[3:]]
a,b=[' '.join(re.sub('[،,:]','',s).replace('عبدالرحمن','عبد الرحمن').split()) for s in (a,b)]
bio=d['biography']
assert a.index(bio['head']) < a.index(bio['name_note']) < a.index('سمعت أبي يقول ذلك') < a.index(bio['addition']) < a.index('ليس بثقة')
assert d['parallel']['anchor']+' عن عبد الرحمن الأعرج عن أسامة بن زيد' in b
assert 'حمزة بن عبد المطلب' in b
for s,name in [(k,'حرام'),(t,'حزام')]:
    p=s.split('عن أسامة بن زيد')[0][-130:]
    assert 'محمد بن جعفر بن أبي كثير' in p and 'عبد الرحمن الأعرج' in p and name+' بن عثمان' in p
assert 'حرام بن عثمان ضعيف' in k
assert 'At-Tirmidhi said, "Hasan Sahih." Then Allah says,' in r[11079]
print('PASS')
