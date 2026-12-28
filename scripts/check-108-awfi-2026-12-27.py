"""REST entries, analysis, Mawsua 85242–44 with notes, Tabari and Ibn Kathir excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-awfi-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:.﴿﴾()]','',s.replace('ى','ي').replace('صلى الله عليه وسلم','ﷺ').replace('صلي الله عليه وسلم','ﷺ')).split())
m,t,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a,b,c=[norm(x['anchor']) for x in d['sources']]
first=m.split('٨٥٢٤٢')[1].split('٨٥٢٤٣')[0]
assert a in first and b in first and 'حافتاه' not in first and 'عمقه' not in first
assert '٢٤/ ٦٨١' in m and 'حافتاه ذهب وفضة' in m.split('٨٥٢٤٤')[1]
for s in [t,norm(rows[5261])]:
    assert 'محمد بن سعد قال ثني أبي قال ثني عمي قال ثني أبي عن أبيه عن ابن عباس إنا أعطيناك الكوثر قال '+b in s
for s in [k,norm(rows[48457])]:
    assert 'وأحلي من العسل '+c+' وقال ابن جرير حدثني يعقوب' in s
assert 'river (in Paradise). Imam Ahmad recorded from Ibn `Umar' in rows[11079]
print('PASS')
