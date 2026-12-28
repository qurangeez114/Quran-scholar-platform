"""REST entries, analysis, Bidaya assessment, Ghaylaniyyat 238 and Mustadrak 4939 opening without notes."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-usama-gap-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b,c=[' '.join(re.sub('[ً-ْ،,:°]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
for src,s in zip(d['gap'],[a,b,c]):
    assert src['anchor'] in s
assert 'وفي كتابي' in b and 'المسور بن مخرمة' in a
for s in [k,t]:
    assert 'عن عبد الرحمن الأعرج عن أسامة بن زيد' in re.sub('[،,]','',s)
assert 'At-Tirmidhi said, "Hasan Sahih." Then Allah says,' in r[11079]
print('PASS')
