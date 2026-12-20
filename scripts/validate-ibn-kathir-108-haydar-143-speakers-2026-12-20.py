"""Arguments: REST 108:1 JSON, Haydar 143 with gloss, Bukhari 6584 Arabic."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-haydar-143-speakers-2026-12-20.json','ibn-kathir-108-haydar-130-143-2026-12-20.json']]
for k in ('controls','live','status','claim','haydar','zaghlul_143_seen'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def read(i):
    return ' '.join(re.sub('[ً-ْ،,:°"]','',open(sys.argv[i]).read()).split())
t=a['speaker_check']
for i,order in [(2,['base','questioner','addition','haydar_reading','gloss']),(3,['questioner','addition','bukhari_reading'])]:
    s=read(i)
    for k in order:
        s=s.split(t[k],1)[1]
assert t['gloss'] not in read(3)
print('PASS')
