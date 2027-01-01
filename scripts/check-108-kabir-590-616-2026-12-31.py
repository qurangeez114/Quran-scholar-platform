"""Inputs: REST entries, analysis, mtk24.pdf. Requires PyMuPDF."""
import sys,json,hashlib,fitz
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-kabir-590-616-2026-12-31.json').read_text())
entries,analysis,pdf=map(Path,sys.argv[1:])
rows=json.loads(entries.read_text())
r={x['id']:x['content'] for x in rows}
v=d['live']
assert len(rows)==len(r)==27 and json.loads(analysis.read_text())==[]
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
# Pin visually read page images, not OCR or scholarly approval.
k=d['kabir']
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==k['sha256']
with fitz.open(stream=pdf.read_bytes(),filetype='pdf') as doc:
    for n,h in k['images'].items():
        img=doc.extract_image(doc[int(n)-1].get_images()[0][0])
        assert hashlib.sha256(img['image']).hexdigest()==h,n
assert 'والصواب' in k['590'][2] and 'وقال الناس' in k['616'][2]
print('PASS')
