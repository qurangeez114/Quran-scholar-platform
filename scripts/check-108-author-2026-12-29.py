"""REST entries, analysis, Dar Ibn Kathir Anas and Ibn Abbas sections, Thahabi 538 excerpt."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-author-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
i,b=[' '.join(re.sub('[ً-ْ]','',Path(p).read_text()).split()) for p in sys.argv[3:]]
u=d['crosscheck']
assert i.index('ولفظ مسلم') < i.index('والباقي مثله') < i.index(u['gloss']) < i.index('ميزابان إلى الحوض')
assert i.index('قال أبو بشر') < i.index(u['reply']) < i.index(u['author']) < i.index('ميزابان من ذهب وفضة')
assert u['reading'] in b
assert k.index('وقد ورد في صفة الحوض') < k.index(d['spouts']['comment']) < k.index(w['transition'])
assert not re.search('ميزاب|spout|pipe|gutter|channel',r[11079],re.I)
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
