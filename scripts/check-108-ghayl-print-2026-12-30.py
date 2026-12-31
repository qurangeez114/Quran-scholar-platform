"""REST entries, analysis, 115672.pdf, digital 258 body excerpts. Hash verifies file, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ghayl-print-2026-12-30.json').read_text())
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
i=d['print258']
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==i['sha256']
b=clean(Path(sys.argv[4]).read_text())
link=d['hamza']
assert g['link']+' '+i['start264'] in b
assert i['end263']+' '+i['start264'] in b
assert i['repeat264']==link['short']
assert i['body263'] in d['barqi']['readings'][1] and i['note4'].split()[-1] in d['barqi']['readings'][0]
first,again=b.split('وحدثناه الحماني',1)
assert d['reprise']['first'] in first
assert link['short'] in again.split('٢٥٩')[0]
assert link['first'] not in b
assert link['first'].replace(' عن حمزة بن عبد المطلب','')==d['reprise']['first']
plain='عن عبد الرحمن الأعرج عن أسامة بن زيد'
for i,key in enumerate([5261,48457]):
    segment=clean(r[key]).split('ابن البرقي')[1]
    assert d['barqi']['readings'][i]+' '+plain in segment and g['link'] not in segment
assert not re.search('hamza|barqi|usama',r[11079],re.I)
assert d['controls']['holds']==48 and not d['status']['published']
print('PASS')
