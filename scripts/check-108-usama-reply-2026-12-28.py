"""Pass REST entries, analysis, Tabarani vol 3 PDF and optional output crop path (PyMuPDF)."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-usama-reply-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
scan=d['scan']
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==scan['sha256']
for s in (k,t):
    part=s.split('أخبرني أبو عمارة')[1].split('ولؤلؤ',1)
    assert len(part)==2 and 'حوضك' not in part[1][:100]
    assert part[0].index('أجل') < part[0].index('وعرضه') < part[0].index('يعني أرضه') < part[0].index('ياقوت')
    assert scan['reading'] not in part[0]
assert 'At-Tirmidhi said, "Hasan Sahih." Then Allah says,' in r[11079]
# Reproduce the visual check; the file hash alone cannot validate transcription.
if len(sys.argv)==5:
    import fitz
    with fitz.open(sys.argv[3]) as pdf:
        pdf[scan['page']-1].get_pixmap(matrix=fitz.Matrix(4,4),clip=fitz.Rect(*scan['crop'])).save(sys.argv[4])
print('PASS')
