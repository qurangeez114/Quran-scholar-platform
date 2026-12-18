import json, pathlib
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-fath-604-2026-12-18.json','ibn-kathir-108-i02-r09-hamidiyya-catalogue-2026-12-18.json']]
for k in ('controls','status','live','azim','key','lead'):
    assert a[k]==b[k], k
r=a['parallel']
assert len(r['via_abu_ishaq'])==3
assert 'عظيم' not in r['lemma'] and '[عظيم]' in a['live']['normalized']
for name,term in [('Mutarrif ibn Tarif','بطنان'),('Abu al-Ahwas','بفناء')]:
    assert [k for k,v in r['via_abu_ishaq'].items() if term in v]==[name]
print('PASS')
