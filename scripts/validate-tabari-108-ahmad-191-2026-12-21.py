"""Inputs: REST 108 IDs (entries, analysis), 108:1 rows, Bazzar p366, Bukhari Arabic, Ahmad III:191 and 12575."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-ahmad-191-2026-12-21.json','tabari-108-tayalisi-sequence-2026-12-21.json']]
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
    return ' '.join(re.sub(r'L\d+:|[ً-ْـ؛;،؟,:."«»*\u200f-]','',s).split())
q,h,p,x=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
assert '١٩١/٣' in q and a['first'][1] in q
assert a['sources'][3]['anchor'] in h and 'فضربت بيدي' not in h
src=a['sources'][-1]
assert str(src['number']) in x
for s,end in zip([p,x],src['tails']):
    for key in src['anchors']+[end]:
        assert key in s,key
        s=s.split(key,1)[1]
for key in (5261,48457):
    assert a['third'][1] in clean(rows[key])
print('PASS counts hashes speech boundaries and name variants')
