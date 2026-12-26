"""Inputs: S108 REST entries, analysis, Nihaya 5:83 transcription."""
import json, hashlib, sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-nihaya-83-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
s=Path(sys.argv[3]).read_text()
a=d['sources'][-1]
entry='ومنه الحديث «'+a['quotation']+'» أي '+a['gloss']+'.'
assert entry in s and a['speaker'] is None
assert d['sources'][0]['anchor']==a['gloss']+' كذا في النهاية'
ar=rows[48457].split('قَالَ عُمَرُ:')[-1]
assert ar.index('إِنَّهَا لَنَاعِمَةٌ') < ar.index(d['readings']['48457'])
en=rows[11079]
assert en.index(d['proposal']['before']) < en.index(d['readings']['11079']) < en.index('more beautiful than them')
print('PASS')
