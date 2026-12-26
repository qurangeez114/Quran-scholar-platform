"""Inputs: REST S108 entries, analysis, Risala 21:139 and HadithWeb 13688 excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-13484-variants-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
r,h=[re.sub('[ً-ْ]','',Path(f).read_text()) for f in sys.argv[3:5]]
assert 'في (م) و (س) و (ق): أكلتها' in r and 'ونسخة في (ق)' in r
for t,num,word in [(r,'١٣٤٨٤','آكلها'),(h,'13688','أكلتها')]:
    line=next(x for x in t.splitlines() if num+' -' in x.replace('】',''))
    assert 'أخيه عبد الله بن مسلم' in line and word in line.split('فذكره')[1]
print('PASS')
