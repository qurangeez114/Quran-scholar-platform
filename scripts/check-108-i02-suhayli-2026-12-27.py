"""Supply REST entries, analysis and Rawd excerpt."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-suhayli-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،:]','',s).split())
r=norm(Path(sys.argv[3]).read_text())
a=d['sources'][0]['anchor']
assert r.index('ابن أبي نجيح عن عائشة') < r.index('رواية يونس') < r.index('الدارقطني', r.index('رواية يونس')) < r.index(a) < r.index('فقلت يا رسول الله وكيف ذلك')
s=norm(rows[48457]).split('قال السهيلي')[1].split('ثم قال البخاري')[0]
assert 'الدارقطني مرفوعا من طريق '+a+' عن النبي' in s and 'وكيف ذلك' not in s
assert not re.search('Mighwal|Suhayli|Suhaili',rows[11079],re.I)
print('PASS')
