"""Inputs: REST 108 entries, analysis, Tabari and Ibn Kathir witness texts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-waki-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.]','',s.replace('ى','ي')).split())
t,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
pearl,count=d['sources'][0]['anchors']
banks,marker=d['sources'][1]['anchors']
via=' عن أبي إسحاق عن أبي عبيدة عن عائشة'
for s in [t,norm(rows[5261])]:
    a=s.index('وكيع عن سفيان'+via)
    b=s.index('وكيع عن إسرائيل'+via,a)
    assert pearl in s[a:b] and 'شاطئاه' not in s[a:b] and count not in s[a:b]
    assert count in s[b:s.index('وكيع',b+5)]
for s in [k,norm(rows[48457])]:
    a=s.index('وكيع عن سفيان وإسرائيل'+via)
    assert a<s.index(banks,a)<s.index(marker,a)<s.index(count,a)<a+250
assert not re.search('Waki|Sufyan|Israel',rows[11079],re.I)
print('PASS')
