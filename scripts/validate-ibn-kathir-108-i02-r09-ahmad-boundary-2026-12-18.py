"""Pass saved ABLibrary HTML for XL:32, XLIII:408 and 409 in order."""
import json,pathlib,re,sys
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-ahmad-boundary-2026-12-18.json','ibn-kathir-108-i02-r09-ahmad-409-2026-12-18.json']]
for k in ('controls','status','live','azim','nasaiPrint','index'):
    assert a[k]==b[k], k
assert a['ahmad']==dict(b['ahmad'],longer=None)
x,y,z=[re.sub('[ً-ْ]','',pathlib.Path(p).read_text().split('"articleBody":')[1]) for p in sys.argv[1:]]
for s,i in [(x,24030),(y,26402)]:
    assert all(t in s.split(str(i)+' -')[1][:300] for t in a['correction']['anchors'])
assert 'ما الكوثر' in z[:200] and 'أبي عبيدة' in z[:130]
assert z.index('24030') < z.index('( 1 )') < z.index('( 2 )') < z.index('مطرف :')
print('PASS')
