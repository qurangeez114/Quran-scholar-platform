"""REST entries, analysis, Bughya 0033 HTML, Khzanah 580 HTML, mtk03.pdf. Scan readings checked visually."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-bughya-658-2026-12-31.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
import html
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
assert hashlib.sha256(Path(sys.argv[5]).read_bytes()).hexdigest()==d['tabarani']['sha256']
assert a['print_conjecture']==a['conjecture'].replace(':','')
assert not a['print_closing_guillemet'] and a['gloss_speaker'] is None
for key in (48457,5261):
    section=clean(r[key]).split('ابن البرقي',1)[1].split(a['assessment'],1)[0]
    assert a['quoted'] not in section and 'يا بنت قهد' not in section
b=d['bughya']
page=Path(sys.argv[3]).read_text().split('data-page="658"',1)[1].split('</section>',1)[0]
page=clean(html.unescape(re.sub('<[^>]*>', ' ',page)))
report,notes=page.split('١٨٤٥٩ - رواه الطبراني',1)
assert 'الكبير رقم (٢٩٥٩)' in notes and b['editor_inference'] in notes
for num,(reading,variant) in zip('١٢٣',b['variants']):
    assert reading+' ('+num+')' in report
    assert num+' - في الكبير: '+variant+'.' in notes
for key in (48457,5261):
    assert 'فأظنه أخطأك' in clean(r[key]).split('ابن البرقي',1)[1]
print('PASS')
