"""REST entries, analysis, Ibn Kathir Ibn Humayd through note 10, book 136 metadata."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-shaqiq10-2026-12-29.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
s=d['basinScan']
for arg,key in [(3,'variant'),(4,'edition')]:
    q=norm(Path(sys.argv[arg]).read_text())
    for token in d[key]['anchors']:
        q=q.split(token,1)[1]
for row in (k,t):
    segment=norm(row).split('عن شمر بن عطية عن شقيق أو مسروق')[1].split('وما بطنان الجنة')[0]
    assert 'قلت لعائشة' in segment
    assert ('حدثيني عن الكوثر' in segment)==(row==k)
assert 'عن قتادة عن أنس بن مالك' in norm(k)
assert 'عن أبي إسحاق عن أبي عبيدة عن عائشة' in norm(k)
assert 'قالت: نهر [عظيم] أعطيه نبيكم' in norm(k)
assert 'O Jibril! What is this" He replied: "This is Al-Kawthar.' in r[11079]
assert not re.search('a.?[iy]sha',r[11079],re.I)
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
