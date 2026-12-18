"""Pass musnfsha18.pdf. Checks scan identity and cross-references, not OCR."""
import hashlib,json,pathlib,sys
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-awwama-471-2026-12-18.json','ibn-kathir-108-i02-r09-awwama-index-2026-12-18.json']]
for k in ('controls','status','live','azim','musannaf','printWitness','index'):
    assert a[k]==b[k], k
w=a['awwamaPrint']
assert hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest()==w['sha256']
assert w['item']==a['index']['awwama']!=a['printWitness']['item']
e=w['editorNote']
assert e['bukhari']==a['azim']['notes']['7']==a['index']['bukhari']
assert e['nasai']==a['azim']['notes']['8']!=a['index']['nasai']
assert e['suspended'] in a['parallel']['via_abu_ishaq'] and e['connected'] not in a['parallel']['via_abu_ishaq']
print('PASS')
