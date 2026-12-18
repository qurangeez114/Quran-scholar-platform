import json, pathlib, re, unicodedata
root = pathlib.Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
a,b=[json.loads((root / f).read_text()) for f in ['ibn-kathir-108-i02-r09-musannaf-2026-12-18.json','ibn-kathir-108-i02-r09-fath-604-2026-12-18.json']]
for k in ('controls','status','live','azim','parallel','key','lead'):
    assert a[k]==b[k], k
def norm(s):
    return ' '.join(re.sub('[،,.]', '', ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))).split())
x,y=[norm(row['excerpt']) for row in a['musannaf']]
assert x==y and x.startswith(norm('حدثنا أبو الأحوص عن أبي إسحاق عن أبي عبيدة عن عائشة'))
assert norm('نهر بفناء الجنة') in x and norm('الأباريق والآنية') in x
assert 'عظيم' not in x and '[عظيم]' in a['live']['normalized']
print('PASS')
