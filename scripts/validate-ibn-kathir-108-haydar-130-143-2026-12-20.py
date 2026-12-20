"""Arguments: REST 108:1 JSON, Haydar 130, Haydar 143, Islamweb 604."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-haydar-130-143-2026-12-20.json','ibn-kathir-108-bayhaqi-nahhal-178-2026-12-20.json']]
for k in ('controls','live','status','claim','opening','identity','report_143_seen'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def read(i):
    return ' '.join(re.sub('[ً-ْ،,:°"]','',open(sys.argv[i]).read()).split())
for i,r in enumerate(a['haydar']['reports']):
    key=str(r['id']).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
    s=read(i+2).split(key+' - أخبرنا ')[1]
    for x in r['anchors']:
        s=s.split(x,1)[1]
assert a['comparison604']['name']+' ثنا '+a['opening']['shared'][0] in read(4)
assert not a['haydar']['equivalent'] and not a['zaghlul_143_seen']
print('PASS')
