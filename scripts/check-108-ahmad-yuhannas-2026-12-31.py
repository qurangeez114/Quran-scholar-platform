"""REST entries, analysis, Kabir PDF, Dhad HTML."""
import sys,json,hashlib,re,html
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-ahmad-yuhannas-2026-12-31.json').read_text())
entries,analysis,pdf,dhad=map(Path,sys.argv[1:])
rows=json.loads(entries.read_text())
r={x['id']:x['content'] for x in rows}
v=d['live']
assert len(rows)==len(r)==27 and json.loads(analysis.read_text())==[]
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==d['kabir']['sha256']
s=' '.join(html.unescape(re.sub('<[^>]*>',' ',dhad.read_text())).split())
a=d['ahmad']
segment=s.split(a['dhad_route'],1)[1].split('فقدمت إليه برمة',1)[0]
name,question,reply=[segment.index(a[key].replace('أن ','ان ')) for key in ('name','question','reply')]
assert name<question<reply
assert not any(x in segment for x in ['الكوثر','صنعاء','محمد بن يحيى بن حبان','يرده قومك'])
assert 'يحنس' not in r[48457]
print('PASS')
