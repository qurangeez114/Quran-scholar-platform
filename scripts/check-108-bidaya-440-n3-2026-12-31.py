"""REST entries, analysis, mtk03.pdf, Khzanah 85 HTML, bn19.pdf, Babelmadina 3511 HTML. Hash verifies file, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-bidaya-440-n3-2026-12-31.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
t=d['tabarani']
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==t['sha256']
assert t['extent']==d['dialogue']['extent'] and t['gloss_author'] is None
a=d['dialogue']
for key,end in [(48457,'حرام بن عثمان ضعيف'),(5261,'الهوامش')]:
    passage=clean(r[key]).split('ابن البرقي',1)[1].split(end,1)[0]
    assert passage.index(a['live_wife']) < passage.index(a['live_reply'])
    assert 'حوض' not in passage and 'صنعاء' not in passage
    assert t['live_surface'] in passage and t['surface'] not in passage
    assert t['outside'] not in passage and t['end'] not in passage
assert d['controls']['holds']==48 and not d['status']['published']
assert a['english_control'] in r[11079] and not re.search(r'\bUmara\b|\bAylah\b|\bSan[’\x27]a\b',r[11079],re.I)
import html
s=clean(html.unescape(re.sub('<[^>]*>', ' ',Path(sys.argv[4]).read_text())).replace('ـ',''))
c=d['crosswalk']
prev,body=s.split(c['previous']+' - ',1)[1].split(c['digital']+' - ',1)
body=body.split(c['next']+' - ',1)[0]
assert 'الزموا هذا الدعاء' in prev and t['opening'] not in prev
pos=0
for anchor in [t['opening'],a['live_wife'],t['surface']+' '+a['live_reply'],a['request'],t['extent'],t['end']+'»',t['outside'],'حمزة بن عمرو الأسلمي']:
    pos=body.index(anchor,pos)+len(anchor)
assert t['live_surface'] not in body
w=d['wife']
assert w['print']+' '+w['context'] in body and w['live'] not in body
for key in (48457,5261):
    clause=clean(r[key]).split('ابن البرقي',1)[1].split('فقالت',1)[0]
    assert w['live']+' '+w['context'] in clause.replace('-','')
    assert w['print'] not in clause and 'خولة' not in clause
assert not w['identity_confirmed']
b=d['bidaya440']
assert hashlib.sha256(Path(sys.argv[5]).read_bytes()).hexdigest()==b['sha256']
digital=clean(html.unescape(re.sub('<[^>]*>', ' ',Path(sys.argv[6]).read_text())))
assert b['digital'] in digital and b['print'] == b['digital'].replace('وكانا','وكانت')
assert b['print'].replace('- ','') == w['live']+' '+w['context']
for key in (48457,5261):
    assert b['digital'].replace('- ','') not in clean(r[key]).replace('-','')
n=d['spelling440']
assert n['body'] in body and n['body'] in digital
assert n['copies'] in n['note3'] and not n['independent_of_cited_source']
for key,reading in [(48457,n['body']),(5261,'أخبرنا '+n['copies']+' بن عثمان')]:
    chain=clean(r[key]).split('ابن البرقي',1)[1].split('عن أسامة بن زيد',1)[0]
    assert reading+' عن عبد الرحمن الأعرج' in chain
print('PASS')
