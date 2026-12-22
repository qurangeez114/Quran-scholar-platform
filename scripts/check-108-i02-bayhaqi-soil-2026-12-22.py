"""REST 108 entries, analysis and Arabic Bayhaqi 114 with both chains."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-bayhaqi-soil-2026-12-22.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
def norm(t):
    return ' '.join(re.sub('[ً-ْ،؟.:ـ°,]','',t).split())
a=norm(rows[48457]).split('أبو أيوب العباسي')[1].split('وقال أحمد')[0]
b=norm(Path(sys.argv[3]).read_text())
assert d['sources'][-1]['anchor'] in b
c=d['comparison']
for t,key in [(a,'ibn_jarir'),(b,'bayhaqi')]:
    assert 'إبراهيم بن سعد حدثني محمد بن عبد الله' in t
    assert 'أخي ابن شهاب عن أبيه عن أنس' in t
    assert c['soil']+' '+c[key] in t and 'فقال أبو بكر' in t
en=rows[11079].split(d['alignment']['english'])[1]
assert en.startswith(' Ahmad recorded from Anas') and 'Umar said' in en[:500]
assert 'ترابه' not in norm(en[:500])
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
print('PASS')
