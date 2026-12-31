"""REST entries, analysis, ScribeTools 0014 HTML, 115672.pdf. Hash verifies file, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ghayl-258-n1-2026-12-31.json').read_text())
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
s=' '.join(re.sub('<[^>]+>', ' ', Path(sys.argv[3]).read_text()).split())
assert hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()==i['sha256']
v=d['verb']['print']
assert v['body_line1']+' (١)'==d['verb']['anchors'][2]
assert '(١) '+v['bottom_note1']==d['verb']['anchors'][6]
assert v['body_line1']!=v['bottom_note1'].split()[-1]
pos=0
for anchor in d['verb']['anchors']:
    pos=s.index(anchor,pos)+len(anchor)
assert pos < s.index('٢٦٦ Scan')
j=i['siglum_identity']
assert '('+j['key']+')' in i['note4'] and j['anchor'].endswith('('+j['key']+')')
assert i['body263'] in d['barqi']['readings'][1] and i['note4'].split()[-1] in d['barqi']['readings'][0]
plain='عن عبد الرحمن الأعرج عن أسامة بن زيد'
for i,key in enumerate([5261,48457]):
    segment=clean(r[key]).split('ابن البرقي')[1]
    assert d['barqi']['readings'][i]+' '+plain in segment and g['link'] not in segment
assert not re.search('hamza|barqi|usama',r[11079],re.I)
assert d['controls']['holds']==48 and not d['status']['published']
print('PASS')
