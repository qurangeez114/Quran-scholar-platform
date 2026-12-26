"""REST 108 entries and analysis; offline only."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-jarir-questioner-2026-12-25.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
def norm(t):
    return ' '.join(re.sub('[ً-ْ،,:]','',t).split())
ik=norm(rows[48457].split(d['readings']['48457'])[1])
notice,aisha=ik.split('وقال البخاري حدثنا خالد بن يزيد',1)
assert d['sources'][0]['anchor'] in notice and 'فذكر مثله سواء' in notice
assert 'عن أبي عبيدة عن عائشة' in aisha[:120]
tab=norm(rows[5261]).split('حدثنا عمر بن عثمان بن عبد الرحمن الزهري')[1][:170]
assert 'أن أنس بن مالك' in tab and d['sources'][1]['anchor'] in tab
assert 'O `Umar.) Al-Bukhari recorded from Sa`id bin Jubayr that Ibn `Abbas' in rows[11079]
print('PASS')
