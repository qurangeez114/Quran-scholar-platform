"""Pass REST entries, analysis, Bidaya 19:440–441 and Fawaid 238 excerpts."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-miswar-2026-12-30.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
g=d['gap']
history,parallel=[clean(Path(f).read_text().replace('°','')) for f in sys.argv[3:5]]
plain='عن عبد الرحمن الأعرج عن أسامة بن زيد'
report,comment=history.split('هذا حديث',1)
assert plain in report and g['link'] not in report
assert comment.index(g['judgment']) < comment.index('وذكر أبو بكر الشافعي') < comment.index(g['citation'])
assert 'وفي كتابي' in parallel and g['link']+' عن امرأة حمزة' in parallel
for i,key in enumerate([5261,48457]):
    segment=clean(r[key]).split('ابن البرقي')[1]
    assert d['barqi']['readings'][i]+' '+plain in segment and g['link'] not in segment
assert not re.search('hamza|barqi|usama',r[11079],re.I)
assert d['controls']['holds']==48 and not d['status']['published']
print('PASS')
