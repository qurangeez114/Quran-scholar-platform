"""REST entries, analysis and Ibn Kathir p501 closing paragraph through 108:2 opening."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ata-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
for s in (k,re.sub('[ً-ْ]','',Path(sys.argv[3]).read_text())):
    assert w['river']+' '+w['basin'] in s
    assert w['nextVerse'] in s.split(w['basin'])[1][:60]
before,after=r[11079].split('At-Tirmidhi said, "Hasan Sahih." Then Allah says,')
assert 'a pond where my Ummah' in before and 'Ata' in after
assert not re.search(r'\b(?:Ata|Mujahid)\b',before,re.I)
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
