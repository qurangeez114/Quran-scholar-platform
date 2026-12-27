"""Supply REST entries, analysis, Munawi, Dorar and Takmil excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-address-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
m,r,t=[Path(f).read_text() for f in sys.argv[3:]]
for src,s in zip(d['sources'],[m,r,t]):
    assert src['anchor'] in s
assert m.index('وقفا؛ وانقطاعا') < m.index('لكن يعضده') < m.index('إن الله أعطاني')
assert 'سمعتَ' in r and '551' in r and '(553)' in t
a=' '.join(re.sub('[ً-ْ،]','',rows[48457]).split())
c=a.split('قال السهيلي')[1].split('ثم قال البخاري')[0]
assert 'عن عائشة عن النبي' in c and 'إذا جعلت' not in c
assert not re.search('Mighwal|Suhayli|Suhaili',rows[11079],re.I)
print('PASS')
