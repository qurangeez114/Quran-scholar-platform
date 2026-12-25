"""REST 108 entries, analysis, Risala 13480 and notes through p137."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-zuhri-brothers-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،]','',s).split())
for k,r in d['readings'].items():
    assert r in rows[int(k)].split('كَأَعْنَاقِ الْجُزُر')[1][:350]
t=clean(rows[48457]).split('أبو سلمة الخزاعي')[1]
assert 'عبد الله بن مسلم بن شهاب عن أنس' in t[:160]
assert 'الزهري عن أخيه عبد الله عن أنس' in t[:520]
s=Path(sys.argv[3]).read_text()
a=d['sources'][-1]
assert a['reply'] in s and a['route'] in clean(s)
assert a['cross_reference'] in s and 'عبد الله بن مسلم عن أخيه' in clean(s)
assert 'الزهري عن أنس' in clean(s) and 'عمر بن الخطاب' in clean(s)
print('PASS')
