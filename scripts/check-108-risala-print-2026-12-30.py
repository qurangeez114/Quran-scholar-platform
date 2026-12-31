"""REST entries, analysis, Risala vol 6 PDF. Requires PyMuPDF. Checks image identity, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-risala-print-2026-12-30.json').read_text())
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
import fitz
scan=d['print4947']
pdf=Path(sys.argv[3])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==scan['sha256']
with fitz.open(pdf) as doc:
    for page in ('15','16'):
        image=doc.extract_image(doc[int(page)-1].get_images()[0][0])['image']
        assert hashlib.sha256(image).hexdigest()==scan['images'][page]
assert scan['body15']==h['alternate']!=d['print4952']['body235']
assert scan['chain']==h['chain']
assert all(x not in scan['chain'] for x in scan['editorial16'])
plain='عن عبد الرحمن الأعرج عن أسامة بن زيد'
for i,key in enumerate([5261,48457]):
    segment=clean(r[key]).split('ابن البرقي')[1]
    assert d['barqi']['readings'][i]+' '+plain in segment and g['link'] not in segment
assert not re.search('hamza|barqi|usama',r[11079],re.I)
assert d['controls']['holds']==48 and not d['status']['published']
print('PASS')
