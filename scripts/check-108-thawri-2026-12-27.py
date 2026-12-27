"""REST entries, analysis, Turki 24:682–684, Ibn Kathir p500 with n6."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-thawri-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:‌.﴿﴾()]','',s).split())
t,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a,b=d['sources']
via=a['anchor']
end=' عن ابن عباس قال الكوثر الخير الكثير'
for s in [t,norm(rows[5261])]:
    assert 'ابن بشار قال ثنا عبد الرحمن قال ثنا '+via+end in s
    assert 'ابن حميد قال ثنا مهران عن '+via+' عن ابن عباس إنا أعطيناك الكوثر قال الخير الكثير' in s
    assert 'أبو كريب قال ثنا وكيع عن '+via+' قال الكوثر الخير الكثير' in s
assert b['anchor']+' ٣٠/٢٠٧' in k
for s in [k,norm(rows[48457])]:
    assert '[وقال الثوري '+via.split(' ',1)[1]+end+']' in s
e=rows[11079].split('Al-Bukhari also recorded')[1]
assert 'abundant goodness." This explanation includes' in e
print('PASS')
