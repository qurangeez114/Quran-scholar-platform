"""Inputs: REST 108 entries, analysis and Bayhaqi text including 122 and 132."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-bayhaqi-122-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.]','',s).split())
s=norm(Path(sys.argv[3]).read_text())
a=d['sources'][1]
p=s.split('122 - ')[1].split('123 - ')[0]
assert p.index('أبو أويس') < p.index(a['anchor']) < p.index('الكوثر') < p.index('فقال أبو بكر') < p.index('لفظهما سواء') < p.index('الدراوردي') < p.index(a['variant'])
assert 'عن ثوبان' in s.split('132 - ')[1][:200]
for k,name in [(48457,'سعد'),(5261,'مسعدة')]:
    t=norm(rows[k])
    assert 'إبراهيم بن '+name in t[:t.index('أبو بكر')][-350:]
assert 'Abu Bakr' not in rows[11079]
print('PASS')
