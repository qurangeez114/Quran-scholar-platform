"""REST entries, analysis, Arabic excerpts Nasai 904, Kubra 11702 and 11638."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-nasai-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
n=d['nasai']
assert len(sys.argv)==6
for i,path in enumerate(sys.argv[3:]):
    s=re.sub('[ً-ْ]','',Path(path).read_text())
    pos=-1
    for name in n['route']:
        pos=s.index(name,pos+1)
    opening=s[pos:s.index('بسم الله',pos)]
    assert ('في المسجد' in opening)==bool(i)
    assert ('فقلت له' if i else 'فقلنا له') in opening
    assert re.search(r'(?<!\w)'+n['opening' if i else 'sunanDisplay'],opening) and 'لقد' not in opening
u=d['announcement']
assert u['ahmad'] in k and '"'+u['muslim']+'"' in k
assert u['embedded'] in re.sub('[ً-ْ]','',r[11079])
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
