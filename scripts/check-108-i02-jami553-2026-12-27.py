"""Supply REST entries, analysis, numbered 551–554 rows and Dorar header."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-jami553-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
j,r=[Path(f).read_text() for f in sys.argv[3:]]
a,b=d['sources']
lines=[s for s in j.splitlines() if re.search(r'55[1-4]\s*\|',s)]
assert len(lines)==4
for num,line,name in zip(range(551,555),lines,['ابن عباس','ابي هريرة','عائشة','انس']):
    assert str(num)+' اذا' in line and 'عن '+name in line
    assert ('خرير الكوثر' in line)==(num==553)
lemma,notes=lines[2].split('[',1)
assert a['anchor'] in lemma and a['sigla'] in notes.split(']',1)[1]
assert b['anchor'] in r and 'ابن أبي نجيح' in r and 'عن عائشة قالت' in r
s=' '.join(re.sub('[ً-ْ،]','',rows[48457]).split())
c=s.split('قال السهيلي')[1].split('ثم قال البخاري')[0]
assert 'عن عائشة عن النبي' in c and 'إذا جعلت' not in c
assert not re.search('Mighwal|Suhayli|Suhaili',rows[11079],re.I)
print('PASS')
