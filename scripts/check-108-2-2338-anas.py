"""Pass REST entries, accuracy JSON, PDF and Bayan HTML respectively. Printed registers checked visually."""
import sys,json,re,hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-2-2338-anas-2027-01-02.json').read_text())
e,a,p,h=map(Path,sys.argv[1:])
r={x['id']:x['content'] for x in json.loads(e.read_text())}
assert len(r)==27 and json.loads(a.read_text())==[]
for i,v in d['live']['qurtubi_control_hashes'].items():
    assert hashlib.md5(r[int(i)].encode()).hexdigest()==v
assert 'ولا يصح' in re.sub('[\u064b-\u065fـ]','',r[48458]) and 11080 in r
assert hashlib.sha256(p.read_bytes()).hexdigest()==d['sha256']
t=' '.join(re.sub('[\u064b-\u065fـ،]','',re.sub('<[^>]+>',' ',h.read_text())).split())
assert t.index(d['anchor']) < t.index(d['reading'])
assert d['anchor']+' '+d['reading'] in t
assert 'or he said: from the Prophet' in t
assert 'غيره' in d['variant'] and 'أو قال غيره' not in t
print('PASS')
