"""Arguments: REST 108:1 rows, extracted study text (chapter 2)."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-sound-2111-2026-12-19.json','ibn-kathir-108-suhayli-sound-2026-12-19.json']]
for k in ('controls','live','status','route','direct_daraqutni_verified'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،]','',s).split())
note=a['sources'][-1]
s=clean(open(sys.argv[2]).read()).split('الحديث رقم (٢١١١)',1)[1]
base,support=s.split('وللحديث شاهد مرفوع',1)
assert note['base'] in base and note['support'] in support[:60]
assert note['anchor'] in support and a['upper_chain'] is None
route=' عن '.join(a['route'])
assert route in support and route in clean(rows[48457])
print('PASS')
