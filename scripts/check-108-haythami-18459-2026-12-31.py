"""REST entries, analysis, bn19.pdf, Khzanah 580 HTML. Digest verifies scan identity only."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-haythami-18459-2026-12-31.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
import html
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==d['bidaya440']['sha256']
s=clean(html.unescape(re.sub('<[^>]*>', ' ',Path(sys.argv[4]).read_text())).replace('ـ',''))
a=d['haythami']
body=s.split('١٨٤٥٩ - وعن أسامة بن زيد',1)[1].split('١٨٤٦٠ - وعن حذيفة',1)[0]
pos=0
for phrase in [d['dialogue']['live_wife'],a['quoted']+'»','يعني الأنصار',a['conjecture'],a['assessment']]:
    pos=body.index(phrase,pos)+len(phrase)
ik=clean(r[48457]).split('ابن البرقي',1)[1]
assert ik.index(d['barqi']['assessment']) < ik.index(d['barqi']['qualification'])
for key in (48457,5261,11079):
    assert 'حرام بن عثمان وهو متروك' not in clean(r[key])
assert not d['status']['published'] and d['controls']['holds']==48
print('PASS')
