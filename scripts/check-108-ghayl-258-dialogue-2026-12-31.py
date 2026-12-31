"""REST entries, analysis, ScribeTools 0014 HTML, 115672.pdf. Hash verifies file, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ghayl-258-dialogue-2026-12-31.json').read_text())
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
p=d['part']
assert p['number'] in j['partial_parts'] and p['continuous_coverage'] is None
assert p['heading_page'] < p['first'][0] < p['target'][0] < p['local_gap'][0] < p['last'][0] < p['closing'][0] < p['following'][0]
assert p['first'][1] < p['target'][1] < p['local_gap'][1] < p['last'][1] == p['following'][3]-1
assert s.index('٢٥٩ -') < s.index('٢٦٥ Scan') < s.index('ليست في (جـ)',s.index('٢٦٥ Scan')) < s.index('٢٦٦ Scan')
a=d['dialogue']
for key,end in [(48457,'حرام بن عثمان ضعيف'),(5261,'الهوامش')]:
    passage=clean(r[key]).split('ابن البرقي',1)[1].split(end,1)[0]
    assert passage.index(a['live_wife']) < passage.index(a['live_reply'])
    assert 'حوض' not in passage and 'صنعاء' not in passage
body=clean(s.split('٢٦٤ Scan',1)[1].split('٢٥٩ -',1)[0])
first,repeat=body.split('وحدثناه الحماني')
assert first.index(a['body264']) < first.index(a['summary'])
assert 'عن امرأة حمزة عن النبي' in repeat and 'حوض' not in repeat
assert a['english_control'] in r[11079] and not re.search(r'\bUmara\b|\bAylah\b|\bSan[’\x27]a\b',r[11079],re.I)
print('PASS')
