"""REST entries, analysis and Islamweb 9071 Arabic text including third report."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-fath4966-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
def norm(s):
    return ' '.join(re.sub('[ً-ْ،]','',s).split())
s=d['basinScan']
u=d['fath']
q=norm(Path(sys.argv[3]).read_text())
assert q.index(u['display']) < q.index('الحديث الثالث حديث ابن عباس') < q.index(u['restatement']) < q.index('هذا تأويل من سعيد') < q.index(u['gloss'])
assert all(n not in q.split(u['display'])[1].split('فقال سعيد')[0] for n in ['إسحاق','قتادة'])
assert not re.search('Ishaq|Qatadah?',r[11079].split('Abu Bishr said')[1].split('Sa`id replied')[0],re.I)
p=norm(k).split(d['formula']['tafsir'])[1].split('فقال سعيد')[0]
assert 'قال أبو بشر: قلت لسعيد بن جبير: فإن '+s['margin10']+' يزعمون' in p
assert not re.search('إسحاق|قتادة',p)
assert s['main'] not in p and d['scan']['question'] not in p
assert 'people are claiming' in r[11079].split('Abu Bishr said')[1].split('Sa`id replied')[0]
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
