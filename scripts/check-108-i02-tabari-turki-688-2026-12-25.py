"""Pass S108 REST entries JSON, analysis JSON and plain text of al-Turki 24:688."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-tabari-turki-688-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(t):
    return ' '.join(re.sub('[ً-ْ،؟.:;,؛]','',t).replace('ى','ي').split())
s=d['sources'][-1]
body, note=norm(Path(sys.argv[3]).read_text()).split(norm(s['anchor']),1)
live=norm(rows[5261])
for t in (live,body):
    assert t.index(d['opening']) < t.index(d['following'])
    assert 'ابن أبي أويس' not in t.split(d['opening'])[1].split(d['following'])[0]
assert '['+d['opening']+' أخبره] (٢)' in body
assert note.index(s['qualification']) < note.index('عن ابن شهاب الزهري أن أخاه عبد الله')
print('PASS')
