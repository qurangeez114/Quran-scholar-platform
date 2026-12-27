"""Inputs: REST entries, analysis and three source excerpts in checkpoint order."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-bayhaqi130-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ]','',s).split())
t,b,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
for src,s in zip(d['sources'],[t,b,k]):
    assert src['anchor'] in s
assert '130 -' in b and 'إصبعه في أذنيه إلا سمع ذلك النهر' in b and 'عن عائشة' not in b
assert '[عن مجاهد]، عن رجل' in k
assert 'أصبعيه في أذنيه إلا سمع خرير ذلك النهر' in norm(rows[5261])
assert 'وهذا منقطع بين ابن أبي نجيح وعائشة' in norm(rows[48457])
assert not re.search(r'finger|\bears?\b',rows[11079],re.I)
print('PASS')
