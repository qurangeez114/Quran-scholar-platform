"""REST 108 entries and analysis, Quran.com English reply and Quranpedia Arabic reply."""
import json, hashlib, sys
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-umar-gloss-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
en,ar=[Path(f).read_text() for f in sys.argv[3:]]
r=d['readings']
assert '"'+r['48457']+'"' in ar and '"'+r['48457']+'"' in rows[48457]
g=d['span']
reply=rows[g['row']].split('«'+r['11079']+'»')[1].split('Al-Bukhari recorded')[0].strip()
assert reply in en
prefix,gloss,suffix=reply.partition(g['text'])
assert prefix.endswith(g['left']) and suffix.startswith(g['right'])
assert gloss and prefix+gloss+suffix==reply and reply.count(gloss)==1
print('PASS')
