"""REST entries, analysis, Turki and Dorar Arabic excerpts."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-turki-2026-12-30.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
u=d['barqi']
def clean(q):
    return norm(re.sub('[:".؟ـ]',' ',q))
for i,row in enumerate((t,k)):
    for text in (row,):
        q=clean(text).split('ابن البرقي')[1]
        segment=q.split('محمد بن جعفر بن أبي كثير')[1].split('عن عبد الرحمن الأعرج')[0]
        assert u['readings'][i] in segment and u['readings'][1-i] not in segment
        if i:
            assert q.index('وزبرجد ولؤلؤ') < q.index(u['assessment']) < q.index(u['qualification'])
for i in (3,4):
    q=clean(Path(sys.argv[i]).read_text())
    if i==3: assert 'حرام (٣)' in q
    assert d['turki']['reading']+' عن عبد الرحمن الأعرج' in q.replace(' (٣)','')
assert u['assessment'] not in norm(t)
assert 'Hasan Sahih." Then Allah says,' in r[11079]
assert not re.search('hamza|barqi|usama',r[11079],re.I)
print('PASS')
