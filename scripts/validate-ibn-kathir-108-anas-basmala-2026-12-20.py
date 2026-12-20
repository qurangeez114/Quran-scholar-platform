"""Arguments: REST 108:1 JSON, Ahmad 11996, Muslim 400a, Quran.com 58–69, KSU openings."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-anas-basmala-2026-12-20.json','ibn-kathir-108-anas-question-2026-12-20.json']]
for k in ('controls','live','status','claim','sources','ahmad'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def clean(s):
    return ' '.join(re.sub('[ً-ْـ،,:."«»*\u200f]','',s).split())
def read(i):
    return clean(open(sys.argv[i]).read())
t=a['recitation']
pairs=[(read(2),read(3))]
for source in (clean(rows[48457]),read(5)):
    pairs.append(source.split('ولفظ مسلم',1))
for first,second in pairs:
    for s,key,end,exclude in [(first,'ahmad','هل تدرون','فصل لربك'),(second,'muslim','أتدرون','حتى ختمها')]:
        body=s.split('فقرأ',1)[1].split(end,1)
        assert len(body)==2 and exclude not in body[0]
        assert body[0].index(t['basmala'])<body[0].index('أعطيناك')<body[0].index(t[key])
for s in (clean(rows[11079]),read(4)):
    intro,rest=s.split(t['english'],1)
    assert intro.index(t['basmala'])<intro.index('just revealed')
    body,after=rest.split('أتدرون',1)
    assert t['basmala'] not in body and 'Name of Allah' not in body
    assert body.index('الكوثر')<body.index('فصل لربك وانحر')<body.index('إن شانئك')
print('PASS')
