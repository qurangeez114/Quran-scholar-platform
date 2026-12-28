"""REST entries and analysis, Bazzar 1289 text, following comment, Ghaylaniyyat 238 text without markup."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-bazzar-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,n,g=[' '.join(re.sub('[ً-ْ،,:°]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
w=d['bazzar']
assert a.index(w['opening']) < a.index(w['junction']) < a.index('أن رسول الله') < a.index(w['narrative']) < a.index(w['topic'])
assert 'الكوثر' not in a and 'عن امرأة حمزة' not in a
assert w['comment'] in n and 'عن خولة من وجه آخر' in n
assert w['junction']+' عن امرأة حمزة' in g and 'الكوثر' in g
for s in (k,t):
    p=re.sub('[،,]','',s).split('عن عبد الرحمن الأعرج عن أسامة بن زيد')[1].split('أخبرني أبو عمارة')[0]
    assert 'امرأته' in p and 'خولة' not in p
assert 'At-Tirmidhi said, "Hasan Sahih." Then Allah says,' in r[11079]
print('PASS')
