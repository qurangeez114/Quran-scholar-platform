"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Muslim 164a and index §128 texts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-ascent-index-2026-12-20.json','ibn-kathir-108-shayban-2026-12-20.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[3]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(f):
    return ' '.join(re.sub(r'【[0-9]+†|[】ً-ْـ،,:."«»*\u200f-]','',pathlib.Path(f).read_text()).split())
m,i=map(clean,sys.argv[4:])
assert 'سعيد عن قتادة عن أنس بن مالك لعله قال عن مالك بن صعصعة' in m
assert a['sources'][-1]['anchor'] in m.split('أربعة أنهار')[1] and 'الكوثر' not in m
entry=i.split('[١٢٨]')[1].split('[١٢٩]')[0]
assert a['bukhari'][1] in entry and 'هذا الكوثر' in entry
print('PASS counts, hashes, chain qualification and index')
