"""Arguments: REST entries, analysis, Turki report and Dorar #68 excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-rajul-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.«»‌]','',s).split())
t,i=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a,b=['عن ابن أبي نجيح '+x['anchor'] for x in d['sources']]
for s,word in [(t,'إصبعيه'),(norm(rows[5261]),'أصبعيه')]:
    assert a+' قالت الكوثر نهر في الجنة ليس أحد يدخل '+word+' في أذنيه إلا سمع خرير ذلك النهر' in s
assert b in i and a not in i and 'فليضع إصبعيه' in i
assert 'وكيع عن أبي جعفر الرازي عن ابن أبي نجيح عن عائشة قالت من أحب' in norm(rows[48457])
assert not re.search(r'finger|\bears?\b',rows[11079],re.I)
print('PASS')
