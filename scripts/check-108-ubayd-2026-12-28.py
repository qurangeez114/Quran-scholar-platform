"""REST entries, analysis, al-Istiab 3324 and al-Isaba 368 Ubayd excerpts (Arabic text)."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ubayd-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b=[' '.join(re.sub('[ً-ْ]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
w=d['ubayd']
assert a.index(w['reporter']) < a.index(w['scene']) < a.index(w['speech']) < a.index('مال الله')
assert b.index(w['route']) < b.index(w['visitor']) < b.index(w['answer']) < b.index(w['hearing']) < b.index('مال الله')
for excerpt in (a,b):
    assert not re.search('الكوثر|حوضك|نهر',excerpt)
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
for s in (k,t):
    p=re.sub('[،,]','',s).split('عن عبد الرحمن الأعرج عن أسامة بن زيد')[1].split('ولؤلؤ')[0]
    assert 'امرأته' in p and 'يعني أرضه' in p and 'فتبعته' not in p and 'خولة' not in p
assert 'At-Tirmidhi said, "Hasan Sahih." Then Allah says,' in r[11079]
print('PASS')
