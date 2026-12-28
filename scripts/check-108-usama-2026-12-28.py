"""REST entries and analysis; Turki report with n3; Ibn Kathir report and assessment."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-usama-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
a,b=[re.sub('[ً-ْ]','',Path(p).read_text()).replace('أخبرنى','أخبرني') for p in sys.argv[3:]]
assert 'حزام بن عثمان' in t and 'حرام (٣) بن عثمان' in a
assert all('('+v+')' in a for v in d['sources'][0]['variants'].values())
for s in (a,b,k,t):
    part=s.split('عن أسامة بن زيد',1)[1]
    assert part.index('امرأته') < part.index(d['roles']['wife']) < part.index('يدعى الكوثر') < part.index('أجل') < part.index('زبرجد')
for s in (b,k):
    assert s.index('زبرجد') < s.index(d['sources'][1]['live48457']) < s.index('ولكن هذا سياق حسن')
assert 'At-Tirmidhi said, "Hasan Sahih." Then Allah says,' in r[11079]
print('PASS')
