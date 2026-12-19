"""Pass snk10.pdf. Verify scan identity and manual transcription alignment, not OCR."""
import json,pathlib,unicodedata,hashlib,sys
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-nasai-346-2026-12-18.json','ibn-kathir-108-i02-r09-nasai-pair-2026-12-18.json']]
for k in ('controls','status','live','azim','nasai','index'):
    assert a[k]==b[k], k
w=a['nasaiPrint']
assert hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest()==w['sha256']
def norm(row):
    return ''.join(c for c in unicodedata.normalize('NFD',' '.join(row['anchors'])) if c.isalpha())
assert norm(w)==norm(a['nasai'][1])
assert w['item']==a['index']['nasai']==a['nasai'][1]['item']
assert w['note4']['ahmad'] in a['index']['ahmad']
assert w['note4']['bukhari']==a['azim']['notes']['7']
print('PASS')
