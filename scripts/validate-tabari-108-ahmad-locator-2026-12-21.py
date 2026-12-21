"""Pass REST entries IDs, analysis IDs, 108:1 rows (JSON), then single-report text files for Numeric, HadithWeb and Risala respectively. Run without -O."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['tabari-108-ahmad-locator-2026-12-21.json','tabari-108-said-pebbles-2026-12-21.json']]
for k in ('controls','live','status','claim'):
    assert a[k]==b[k]
assert [len(json.load(open(f))) for f in sys.argv[1:3]]==[27,0]
data=json.load(open(sys.argv[3]))
rows={r['id']:r['content'] for r in data}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub(r'[ً-ْـ؛;،؟,:."«»*\u200f-]','',s).split())
x,z,y=[clean(pathlib.Path(f).read_text()) for f in sys.argv[4:]]
for t,num,src in zip((x,z),('13015','13629'),a['sources'][3:5]):
    assert all(i in t for i in (num,'عبد الوهاب بن عطاء',src['verb']+' سعيد',src['gift'],'الكوثر','رضراضه اللؤلؤ'))
assert '١٣٦٢٩' in y and all(i in y for i in a['sources'][-1]['anchors']) and 'الكوثر' not in y
print('PASS counts, five hashes and three edition-specific locators')
