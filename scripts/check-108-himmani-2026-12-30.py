"""Pass REST entries, analysis, IlmPro 238 and Ghaylaniyyat 258 excerpts."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-himmani-2026-12-30.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
g=d['gap']
h=d['reprise']
a,b=[clean(re.sub(r'【[^】]+】|^L[0-9]+:|°|:', '',Path(f).read_text(),flags=re.M)) for f in sys.argv[3:5]]
assert '238 وفي كتابي' in a and '٢٥٨ - وفي كتابي' in b
for text in (a,b):
    first,last=text.split(h['marker'],1)
    assert first.index(g['link']) < first.index(h['first'])
    tail=last.split(h['last'],1)
    assert len(tail)==2 and 'المسور' not in tail[0] and 'بنت حمزة' not in tail[0]
assert b.index('٢٥٩ -') < b.index('بنت حمزة')
plain='عن عبد الرحمن الأعرج عن أسامة بن زيد'
for i,key in enumerate([5261,48457]):
    segment=clean(r[key]).split('ابن البرقي')[1]
    assert d['barqi']['readings'][i]+' '+plain in segment and g['link'] not in segment
assert not re.search('hamza|barqi|usama',r[11079],re.I)
assert d['controls']['holds']==48 and not d['status']['published']
print('PASS')
