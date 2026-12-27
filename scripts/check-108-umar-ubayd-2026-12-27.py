"""REST entries, analysis, Turki report across page break, Ibn Kathir excerpts."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-umar-ubayd-2026-12-27.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,:."]','',s.replace('ى','ي')).split())
t,k=[norm(Path(f).read_text()) for f in sys.argv[3:]]
a,b=[x['anchor'] for x in d['sources']]
via=' عن عطاء عن سعيد بن جبير عن ابن عباس قال الكوثر نهر في الجنة حافتاه '
end='ذهب وفضة يجري علي الياقوت والدر ماؤه أبيض من الثلج وأحلي من العسل'
assert a+via+end in t
assert a+via+'من '+end in norm(rows[5261])
for s in [k,norm(rows[48457])]:
    assert s.index('وقد صح عن ابن عباس') < s.index(b+via+end) < s.index('وروي العوفي') < s.index('عن ابن عمر قال قال رسول الله')
e=rows[11079]
assert 'river (in Paradise). Imam Ahmad recorded from Ibn `Umar' in e
assert 'banks are of gold and it runs over pearls. Its water is whiter than milk' in e
assert not re.search('silver|snow|rubies',e,re.I)
print('PASS')
