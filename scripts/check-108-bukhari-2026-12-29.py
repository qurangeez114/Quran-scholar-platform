"""REST entries, analysis, Bukhari 6578 and 4966 Arabic report bodies."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-bukhari-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
a,b=[re.sub(r'【\d+†|】|[ً-ْ،‏.]','',Path(p).read_text()).strip() for p in sys.argv[3:]]
u=d['bukhari']
for s in (a,b):
    assert s.index('ابن عباس') < s.index('قال أبو بشر قلت لسعيد') < s.index('فقال سعيد')
    assert s.endswith(u['answer']) and 'ميزاب' not in s
assert 'أخبرنا أبو بشر وعطاء بن السائب' in a and 'الخير الكثير' in a
assert 'حدثنا أبو بشر عن سعيد' in b and 'الكثير' not in b
assert k.index('أخبرنا أبو بشر') < k.index(u['answer']) < k.index('عن أبي بشر وعطاء بن السائب')
e=r[11079]
assert e.index('Abu Bishr said') < e.index('Sa`id replied') < e.index('part of the goodness') < e.index('the abundant goodness')
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
