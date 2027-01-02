"""Pass REST entries, accuracy JSON, PDF and Bayan 2339 and 2340 HTML respectively. Printed registers checked visually."""
import sys,json,re,hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-2-2339-scope-2027-01-02.json').read_text())
e,a,p,h,j=map(Path,sys.argv[1:])
r={x['id']:x['content'] for x in json.loads(e.read_text())}
assert len(r)==27 and json.loads(a.read_text())==[]
for i,v in d['live']['qurtubi_control_hashes'].items():
    assert hashlib.md5(r[int(i)].encode()).hexdigest()==v
assert 'ولا يصح' in re.sub('[\u064b-\u065fـ]','',r[48458]) and 11080 in r
assert hashlib.sha256(p.read_bytes()).hexdigest()==d['sha256']
def body(file):
    html=file.read_text().split('Previous hadith')[0]
    return ' '.join(re.sub('[\u064b-\u065fـ،]','',re.sub('<[^>]+>',' ',html)).split())
t,u=body(h),body(j)
assert t.index(d['anchor']) < t.index('فصل لربك وانحر') < t.index(d['reading'])
assert 'at the chest' in t and 'وفي إسناده ضعف' not in t
assert u.index('عن أبي الزبير') < u.index('فقال:') < u.index('وأصح أثر') < u.index('وروي عن علي') < u.index('تحت السرة') < u.index('وفي إسناده ضعف')
assert d['reading'] not in u
print('PASS')
