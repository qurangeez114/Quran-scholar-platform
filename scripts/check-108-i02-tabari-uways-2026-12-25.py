"""REST entries, analysis and two Tabari report extracts in source order."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-tabari-uways-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(t):
    return ' '.join(re.sub('[ً-ْ،؟.:;,؛]','',t).split())
a,b=[Path(f).read_text() for f in sys.argv[3:]]
for t in (rows[5261],a,b):
    first,second=norm(t).split(d['opening'],1)[1].split('عمر بن عثمان',1)
    assert 'أن رجلا سأل النبي' in first and 'أويس' not in first
    assert second.lstrip().startswith(d['following']) and 'في الكوثر مثله' in second[:135]
assert 'الزهري عن أخيه عبد الله عن أنس أنه سأل' in norm(rows[48457])
print('PASS')
