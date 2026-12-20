"""Arguments: REST 108:1 JSON, Alreq publication table, Islamweb 130 text."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-bayhaqi-130-opening-2026-12-20.json','ibn-kathir-108-bayhaqi-zaghlul-2026-12-20.json']]
for k in ('controls','live','status','claim','report_143_seen','alias_verified'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
for row in a['catalog']['editions']:
    assert any(all(str(x) in line for x in row) for line in open(sys.argv[2]))
s=' '.join(re.sub('[ً-ْ،:«»"]','',open(sys.argv[3]).read()).split())
o=a['opening']
assert ' و'.join(o['joint'])+' '+o['join']+' ثنا '+' ثنا '.join(o['shared']) in s
for x in a['parallel']['anchors']:
    s=s.split(x,1)[1]
print('PASS')
