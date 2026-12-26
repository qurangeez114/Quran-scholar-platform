"""Inputs: S108 REST entries, analysis and Dorar Vzzm7gUf sources text."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-abu-bakr-13311-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.]','',s).split())
s=norm(Path(sys.argv[3]).read_text())
for num in ('13311','1614'):
    p=s.split(num+' - ')[1].split('يا أبا بكر')[0]
    assert 'ثابت عن أنس' in p and 'الكوثر' not in p
    assert p.index(d['sources'][-1]['anchor']) < p.index('فقال أبو بكر') < p.index('ثلاثا')
for k in (48457,5261):
    t=norm(rows[k])
    assert 'أعناقها مثل أعناق الجزر' in t.split('أبو بكر')[0][-60:]
    assert 'البخت' not in t and 'يا أبا بكر' not in t
assert 'Abu Bakr' not in rows[11079] and 'Umar said' in rows[11079]
print('PASS')
