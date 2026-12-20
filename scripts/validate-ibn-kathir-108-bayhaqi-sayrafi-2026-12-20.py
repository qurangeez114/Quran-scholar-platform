"""Arguments: REST 108:1 JSON, IlmPro 122, Siyar 17:350, Ansab 517."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-bayhaqi-sayrafi-2026-12-20.json','ibn-kathir-108-bayhaqi-130-opening-2026-12-20.json']]
for k in ('controls','live','status','claim','opening','report_143_seen','alias_verified'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def read(i):
    return ' '.join(re.sub('[ً-ْ،,:°"]','',open(sys.argv[i]).read()).split())
o=a['opening']
u=a['identity']
assert ' و'.join(o['joint'])+' قالا ثنا '+' ثنا '.join(o['shared']) in read(2)
assert u['literal']==o['joint'][1] and not u['confirmed']
assert all(k in read(3) for k in [u['candidate'],u['byname'],'والده أبو عمرو',u['teacher'],'أبو بكر البيهقي'])
assert o['shared'][0] in read(4) and 'المعروف بالأصم' in read(4)
print('PASS')
