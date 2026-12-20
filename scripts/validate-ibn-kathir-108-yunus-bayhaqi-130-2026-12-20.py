"""Arguments: 108:1 REST JSON, Dorar 130 only, Khzanah 19."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-yunus-bayhaqi-130-2026-12-20.json','ibn-kathir-108-yunus-415-editors-2026-12-20.json']]
for k in ('controls','live','status','claim','edition_check','print_verified'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def read(i):
    return ' '.join(re.sub('[ً-ْ،,:]','',open(sys.argv[i]).read()).split())
s=read(2)
assert 'أنس' not in s and 'خرير' not in s
for anchor in a['parallel']['anchors']:
    s=s.split(anchor,1)[1]
z=read(3).split('يونس عن عيسى بن عبد الله التميمي')[1].split('نا يونس عن يزيد')[0]
assert 'عن أنس بن مالك' in z and 'وقالت عائشة هو في نهر في الجنة' in z and 'سمع خرير ذلك النهر' in z
print('PASS')
