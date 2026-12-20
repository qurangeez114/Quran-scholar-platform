"""Pass 108:1 REST JSON."""
import json,pathlib,re,sys,hashlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-suhayli-sound-2026-12-19.json','ibn-kathir-108-i02-r11-english-gap-2026-12-19.json']]
for k in ('controls','live','status'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
s=' '.join(re.sub('[ً-ْ،]','',rows[48457]).split())
assert s.count('قال السهيلي: ورواه الدارقطني مرفوعا من طريق '+' عن '.join(a['route'])+' عن النبي ﷺ')==1
assert a['sources'][1]['anchor'] not in s
assert rows[11079].count(' '.join(b['english']['adjacent']))==1
print('PASS')
