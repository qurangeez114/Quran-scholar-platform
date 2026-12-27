"""Supply REST entries, analysis, Tafsir p500 and Bidaya 17:453 excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-mighwal-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ]','',s).split())
t,b=[norm(Path(f).read_text()) for f in sys.argv[3:]]
for src,s in zip(d['sources'],[t,b]):
    assert src['anchor'] in s
for s in [t,norm(rows[48457])]:
    assert s.index('يسمع نظير ذلك') < s.index('قال السهيلي') < s.index('مالك بن مغول')
assert b.index('قال السهيلي') < b.index('مالك بن مغول') < b.index('أي نظيره')
assert 'الروض الأنف للسهيلي (١/٢٤١)' in t
assert not re.search('Mighwal',rows[11079],re.I)
print('PASS')
