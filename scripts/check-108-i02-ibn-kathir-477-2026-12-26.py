"""Inputs: REST 108 entries, analysis, IslamHouse vol 14 page 477 text."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-ibn-kathir-477-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def bare(s):
    return re.sub('[ً-ْ]','',s)
s=Path(sys.argv[3]).read_text()
a,b=s.split('حدثنا أبو سلمة الخزاعي، حدثنا الليث',1)
q=d['sources'][-1]['anchor']
assert q in a.split('فقال أبو بكر:')[-1] and 'فقال أبو بكر:' in a
assert q in b.split('رواه ابن جرير')[0].split('قال عمر:')[1]
for k,t in d['readings'].items():
    assert t in rows[int(k)] and (bare(t)==q)==(k=='11079')
assert 'The one who eats them' in rows[11079]
assert 'أكلها أنعم منها يا عمر' in bare(rows[48457])
print('PASS')
