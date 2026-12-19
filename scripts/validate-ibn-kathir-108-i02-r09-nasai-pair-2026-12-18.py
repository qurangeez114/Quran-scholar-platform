import json,pathlib,unicodedata,re
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-nasai-pair-2026-12-18.json','ibn-kathir-108-i02-r09-awwama-471-2026-12-18.json']]
for k in ('controls','status','live','azim','awwamaPrint','index'):
    assert a[k]==b[k], k
x,y=a['nasai']
assert x['item']==a['azim']['notes']['8']==a['awwamaPrint']['editorNote']['nasai']
assert y['item']==a['index']['nasai']
def norm(row):
    s=''.join(c for c in unicodedata.normalize('NFD',' '.join(row['anchors'])) if c.isalpha() or c==' ')
    return re.sub(r'\b(انا|اخبرنا|نا|حدثنا)\b','',s).split()
assert norm(x)==norm(y)
assert norm(x).count('بطنان')==2 and norm(x)[-4:]==['وسطها','حافتاه','در','مجوف']
print('PASS')
