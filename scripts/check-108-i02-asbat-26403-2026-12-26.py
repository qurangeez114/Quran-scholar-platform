"""Inputs: REST S108 entries, analysis, Ahmad 26403 report body only, Nasai 6:523."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-asbat-26403-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.】]|【[0-9]+†','',s).split())
a,n=[norm(Path(f).read_text()) for f in sys.argv[3:]]
for src,s in zip(d['sources'],[a,n.split('( 11705 )')[1].split('( 11706 )')[0]]):
    assert src['anchor'] in s and 'قلت لعائشة' in s
    assert 'وسطها حافتاه در مجوف' in s and 'النجوم' not in s and 'الآنية' not in s
s=norm(rows[48457])
assert s.index('كعدد النجوم') < s.index('ورواه أحمد والنسائي من طريق مطرف به')
assert 'Mutarrif' not in rows[11079]
print('PASS')
