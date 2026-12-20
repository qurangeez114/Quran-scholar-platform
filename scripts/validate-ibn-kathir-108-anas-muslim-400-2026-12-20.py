"""Arguments: REST 108:1 JSON and Arabic texts of Muslim 400a and 400b."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-anas-muslim-400-2026-12-20.json','ibn-kathir-108-haydar-143-speakers-2026-12-20.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْ،,:."\u200f]','',s).split())
m,n,r,e=a['sources']
first,second=clean(rows[r['row']]).split('ولفظ مسلم')
assert first.index(r['plural'])<first.index('هكذا رواه الإمام أحمد')
assert second.index('في المسجد')<second.index('عدد النجوم فيختلج')<second.index(m['variant'])
en=rows[e['row']].split('This is the wording of Muslim')[0]
assert clean(en).index(e['expanded'])<clean(en).index(m['variant'])
assert e['english'] in en
s=clean(open(sys.argv[2]).read())
assert s.index(m['base'])<s.index('زاد ابن حجر')<s.index('في المسجد')<s.index(m['variant'])
assert e['expanded'] not in s and n['anchor'] in clean(open(sys.argv[3]).read())
print('PASS')
