"""Arguments: REST 108:1 JSON, PDF list item 4, HTML imprint and report note."""
import re,json,sys,hashlib,pathlib
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-bayhaqi-zaghlul-2026-12-20.json','ibn-kathir-108-bayhaqi-locators-2026-12-20.json']]
for k in ('controls','live','status','claim','locator_review','alias_verified'):
    assert a[k]==b[k]
rows={r['id']:r['content'] for r in json.load(open(sys.argv[1]))}
v=a['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(key)].encode()).hexdigest()==h,key
def read(i):
    return ' '.join(re.sub('[ً-ْ]','',open(sys.argv[i]).read()).split())
for i in (2,3):
    block=read(i).split('العاقبة')[0]
    for key in ('publisher','city','edition','ah','ce','editor'):
        assert str(a['imprint'][key]) in block,key
assert a['imprint']['title'] in read(2)
note=read(3).split('ورواه عيسى بن عبد الله عن ابن أبي نجيح')[-1]
assert a['note']['anchor'] in note and 'زغلول' not in note
assert not a['report_143_seen'] and not a['alias_verified']
print('PASS')
