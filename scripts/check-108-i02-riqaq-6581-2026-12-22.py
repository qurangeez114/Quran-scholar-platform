"""REST 108 entries, analysis, Arabic 6581, Bulaq and Ilmiyya cross-reference passages."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-riqaq-6581-2026-12-22.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
def norm(t):
    return ' '.join(re.sub('[ً-ْ،؟.:ـ]','',t).split())
a=d['alignment']
ar=norm(rows[48457]).split('خيام اللؤلؤ',1)[1].split('وقال ابن جرير',1)[0]
assert 'ومسلم من حديث '+a['chain'] in ar
assert a['english'] in rows[11079].split('In their version Anas said,')[1].split('Ahmad recorded')[0]
b,x,y=[norm(Path(f).read_text()) for f in sys.argv[3:]]
assert all(d['cross_reference'] in t for t in (x,y))
assert all(t in b for t in d['openings']) and 'هريرة' not in b and 'هذا الكوثر' in b
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
print('PASS')
