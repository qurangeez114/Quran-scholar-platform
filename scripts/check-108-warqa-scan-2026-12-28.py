"""Pass REST entries, analysis and Wikimedia volume 7 PDF. Optional fourth argument: output crop PNG (PyMuPDF)."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-warqa-scan-2026-12-28.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
scan=d['scan']
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==scan['sha256']
assert all(x['anchor']=='وقال عطاء' for x in d['ahmad'])
assert 'وقال عطاء عن محارب' in scan['manual_reading']
assert scan['rejected_extraction'] not in scan['manual_reading']
assert 'حدثنا ورقاء قال ... وقال عطاء [بن السائب] عن محارب' in ' '.join(k.split())
assert 'runs over pearls. Its water is whiter than milk' in r[11079]
if len(sys.argv)==5:
    import fitz
    with fitz.open(sys.argv[3]) as pdf:
        pdf[scan['page']-1].get_pixmap(matrix=fitz.Matrix(4,4),clip=fitz.Rect(*scan['crop_points'])).save(sys.argv[4])
print('PASS')
