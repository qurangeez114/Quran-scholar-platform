"""Inputs: REST 108 entries (id,content), analysis IDs, Arabic Bukhari 4964."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-shayban-4964-2026-12-21.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
def norm(t):
    return ' '.join(re.sub('[ً-ْ،؟.:ـ]','',t).split())
a=d['alignment']
ar=norm(rows[48457]).split('خيام اللؤلؤ',1)[1].split('وقال ابن جرير',1)[0]
en=rows[11079].split('In their version Anas said,')[1].split('Ahmad recorded')[0]
assert a['chain'] in ar and 'وهذا لفظ البخاري' in ar and a['english'] in en
for t in (ar,norm(en)):
    assert 'قباب اللؤلؤ المجوف' in t
b=norm(Path(sys.argv[3]).read_text())
assert all(d['sources'][1][k] in b for k in ('chain','text'))
assert 'هذا الكوثر' in b and 'خيام' not in b
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
print('PASS')
