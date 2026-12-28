"""Pass Sura 108 REST GET exports for entries and accuracy analysis, respectively, then book 149 Arabic from 19507 through footnote 1."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-hatim-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
s=re.sub('[ً-ْ]','',Path(sys.argv[3]).read_text())
entry,notes=s.split('١٩٥٠٧',1)[1].split('١٩٥٠٨',1)
w=d['witness']
assert w['anchor'] in entry and 'ورقاء' in entry and 'اللبن' in entry
assert 'فضيل' not in entry and '«١»' in entry and '(١) '+w['note'] in notes
a,b=k.split('وهكذا رواه الترمذي، وابن ماجه، وابن أبي حاتم',1)
assert 'عطاء [بن السائب] عن محارب' in ' '.join(a.split())
assert 'من طريق محمد بن فضيل' in b and not w['independent_confirmation']
assert 'Ibn Abi Hatim and Ibn Jarir' in r[11079]
print('PASS')
