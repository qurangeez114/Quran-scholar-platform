"""Pass 07_69117.pdf. Checks scan identity and digital alignment, not OCR."""
import hashlib,json,pathlib,sys,unicodedata
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-musannaf-print-2026-12-18.json','ibn-kathir-108-i02-r09-musannaf-2026-12-18.json']]
for k in ('controls','status','live','azim','musannaf','key','lead'):
    assert a[k]==b[k], k
w=a['printWitness']
assert hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest()==w['sha256']
assert (w['volume'],w['page'],w['item'])==(7,45,34099)
def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha())
for r in a['musannaf']:
    assert all(norm(t) in norm(r['excerpt']) for t in w['anchors'][1:])
    assert 'عظيم' not in norm(r['excerpt'])
print('PASS')
