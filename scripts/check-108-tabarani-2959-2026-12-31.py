"""REST entries, analysis, mtk03.pdf. Hash verifies file, not transcription."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-tabarani-2959-2026-12-31.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
t=d['tabarani']
assert hashlib.sha256(Path(sys.argv[3]).read_bytes()).hexdigest()==t['sha256']
assert t['extent']==d['dialogue']['extent'] and t['gloss_author'] is None
a=d['dialogue']
for key,end in [(48457,'حرام بن عثمان ضعيف'),(5261,'الهوامش')]:
    passage=clean(r[key]).split('ابن البرقي',1)[1].split(end,1)[0]
    assert passage.index(a['live_wife']) < passage.index(a['live_reply'])
    assert 'حوض' not in passage and 'صنعاء' not in passage
    assert t['live_surface'] in passage and t['surface'] not in passage
    assert t['outside'] not in passage and t['end'] not in passage
assert d['controls']['holds']==48 and not d['status']['published']
assert a['english_control'] in r[11079] and not re.search(r'\bUmara\b|\bAylah\b|\bSan[’\x27]a\b',r[11079],re.I)
print('PASS')
