"""Inputs: S108 REST entries, analysis, Turki 24:687–688 and Nasai 6:523 plain text."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-yunus-layth-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.]','',s).split())
t,n=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a=d['sources'][-1]
for s in (norm(rows[5261]),t):
    full,y=s.split('عمر بن عثمان بن عبد الرحمن')[0].rsplit('حدثنا يونس',1)
    full=full.rsplit('عن يزيد بن الهاد',1)[1].split('آكلها أنعم منها')[0]
    assert norm(a['body']) in full and norm(a['body']) in y
    assert 'عبد الوهاب' not in full and 'عبد الوهاب' in y
    assert 'قال عمر' in full and 'قال عمر' not in y and a['ending'] in y
for number in ('١١٧٠٣','١٣٣٠٦'):
    assert norm(a['apparatus']) in t.split('('+number+')')[-1][:190]
assert d['sources'][-2]['anchor'] in n.split('( 11703 )')[1].split('( 11704 )')[0]
print('PASS')
