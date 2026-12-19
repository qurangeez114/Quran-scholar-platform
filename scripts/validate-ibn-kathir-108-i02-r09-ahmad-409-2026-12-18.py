"""Pass saved ABLibrary 13324/409 HTML."""
import json,pathlib,unicodedata,sys
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-ahmad-409-2026-12-18.json','ibn-kathir-108-i02-r09-nasai-346-2026-12-18.json']]
for k in ('controls','status','live','azim','nasaiPrint','index'):
    assert a[k]==b[k], k
w=a['ahmad']
s=pathlib.Path(sys.argv[1]).read_text().split('"articleBody":')[1]
def norm(t):
    return ''.join(c for c in unicodedata.normalize('NFD',t) if c.isalnum())
assert norm(s).startswith(str(w['item'])) and w['item']==a['nasaiPrint']['note4']['ahmad']
assert all(norm(t) in norm(s[:500]) for t in w['anchors'])
assert str(w['longer']) in s[:600]
assert w['alternate']['number']==w['collision']['number']!=w['item']
print('PASS')
