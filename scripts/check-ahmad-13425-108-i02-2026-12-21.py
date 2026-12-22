"""Arguments: REST entries IDs, analysis IDs, entries id/content, Arabic 13425 text without notes."""
import json, hashlib, re, sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/ahmad-13425-108-i02-2026-12-21.json').read_text())
ids,analysis,data=[json.loads(Path(f).read_text()) for f in sys.argv[1:4]]
rows={r['id']:r['content'] for r in data}
assert len(ids)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
raw=Path(sys.argv[4]).read_text()
assert 'بِيَدَيَّ' in raw
s=' '.join(re.sub('[ً-ْـ،:"]','',raw).split())
a,b=s.split('من كتابه قرأت')
src=d['sources'][-1]
assert all(t in a for t in ['١٣٤٢٥',src['route'],*src['main']])
assert all(t in b for t in src['book'][1:]) and 'رضراضه' not in b
print('PASS')
