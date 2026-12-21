"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, volume excerpt, Hadeeth 202623–25 excerpts."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-bazzar-sequence-2026-12-21.json','tabari-108-sidra-bazzar-2026-12-21.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
data=json.load(open(sys.argv[3]))
assert [r['id'] for r in data if r['scholar_key']=='tabari']==[5261]
rows={r['id']:r['content'] for r in data}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'L\d+:|[ً-ْـ،,:."«»*\u200f-]','',s).split())
q,*pages=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
for j,(vol,num,url,key) in enumerate(a['sequence']):
    section=q.split(vol,1)[1].split(str(int(vol)+1).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')),1)[0]
    assert key in section and num in pages[j] and key in pages[j],key
    for s in (section,pages[j]):
        if j==0:
            assert 'أحمد بن المقدام' in s and 'سمعت أبي يحدث عن قتادة عن أنس' in s
        if j==1:
            assert 'حدثناه قال لما عرج' in s and 'فضربت بيدي' not in s
        if j==2:
            assert 'محمد بن معمر' in s and 'روح بن عبادة' in s
assert 'أثرا عظيما' in clean(rows[5261])
print('PASS counts hashes paired sequence and chain boundaries')
