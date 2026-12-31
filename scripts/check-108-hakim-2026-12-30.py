"""Pass REST entries, analysis, 4914, Risala 4947 with notes, Ghaylaniyyat note excerpts."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-hakim-2026-12-30.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
g=d['gap']
h=d['hakim']
a,b,c=[clean(Path(f).read_text().replace('(1)','')) for f in sys.argv[3:6]]
a=a.split('4914 -')[1]
b=b.split('٤٩٤٧ -')[1]
body,note=b.split('إسناده ضعيف جدا',1)
for text,key,other in [(a,'reading','alternate'),(body,'alternate','reading')]:
    assert text.index(h['chain']) < text.index(h[key])
    assert h[other] not in text
assert 'وإنما هو الأعرج' in note and 'وإنما هو المسور بن مخرمة' in note
assert '«بنت حمزة» بدل «امرأة حمزة»' in c
plain='عن عبد الرحمن الأعرج عن أسامة بن زيد'
for i,key in enumerate([5261,48457]):
    segment=clean(r[key]).split('ابن البرقي')[1]
    assert d['barqi']['readings'][i]+' '+plain in segment and g['link'] not in segment
assert not re.search('hamza|barqi|usama',r[11079],re.I)
assert d['controls']['holds']==48 and not d['status']['published']
print('PASS')
