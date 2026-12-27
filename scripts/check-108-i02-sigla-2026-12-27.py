"""REST entries, analysis, Tanwir opening with note 1, Fayd 553."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-sigla-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
t,m=[Path(f).read_text() for f in sys.argv[3:]]
a,b=d['sources']
body,note=t.split('(¬1) عزاه')
assert body.index(a['anchor']) < body.index('وقال الشارح') < body.index(a['body'])
assert a['note'] in note and a['note'] not in body
assert m.index('553 -') < m.index('(ض)') < m.index(b['anchor']) < m.index(b['body']) < m.index('لكن يعضده')
s=' '.join(re.sub('[ً-ْ،]','',rows[48457]).split())
c=s.split('قال السهيلي')[1].split('ثم قال البخاري')[0]
assert 'عن عائشة عن النبي' in c and 'رمز' not in c
assert not re.search('Mighwal|Suhayli|Suhaili',rows[11079],re.I)
print('PASS')
