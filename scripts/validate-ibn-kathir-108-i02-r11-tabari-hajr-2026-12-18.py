"""Pass taftabry24.pdf and offline 108:1 JSON. Manual scan reading, not OCR."""
import json,pathlib,hashlib,sys,unicodedata
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-i02-r11-tabari-hajr-2026-12-18.json','ibn-kathir-108-i02-r11-corroboration-2026-12-18.json']]
for k in ('controls','live','status','route','sources','secondPrint'):
    assert a[k]==b[k]
w=a['hajr']
assert hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest()==w['sha256']
rows={r['id']:r['content'] for r in json.load(open(sys.argv[2]))}
def norm(i):
    return ' '.join(''.join(c if c.isalpha() else ' ' for c in rows[i] if not unicodedata.combining(c)).split())
s,t=norm(48457),norm(5261)
left,right='يا أم المؤمنين ','وما بطنان الجنة'
assert left+w['restoration']['span']+' '+right in s
assert left+right in t and not w['restoration']['independent']
one,two=w['routes']
start=t.index(one['via']+' عن أبي إسحاق')
first=t[start:t.index('حدثنا وكيع عن إسرائيل',start)]
assert one['anchor'] in first and 'شاطئاه' not in first
i=t.index(two['via']+' عن أبي إسحاق')
assert two['anchor'] in t[i:i+115]
print('PASS')
