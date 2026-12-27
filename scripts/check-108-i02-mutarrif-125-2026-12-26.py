"""Inputs: REST S108 entries, analysis, Bayhaqi 124–126 and Bukhari 4965."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-mutarrif-125-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.】]|【[0-9]+†','',s).split())
b,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
x,y=d['sources']
p,q=b.split('124 - ')[1].split('126 - ')[0].split('125 - ')
assert p.index('عدد النجوم') < p.index(x['notice'])
assert x['route'] in q and x['variant'] in q and 'وسط الجنة' in q
assert 'النجوم' not in q and 'الآنية' not in q
assert k.index('كعدد النجوم') < k.index(y['notice'])
s=norm(rows[48457])
assert s.index('ثم قال البخاري '+y['notice'].replace('زكرياء','زكريا')) < s.index('ورواه أحمد والنسائي من طريق مطرف')
assert 'Mutarrif' not in rows[11079]
print('PASS')
