"""REST rows, analysis, Salim 65 and 67, Asasila 67 and 68 (one excerpt per edition), Ibn Kathir note 1."""
import json, sys, re, hashlib
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-sifa67-2026-12-30.json').read_text())
rows,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
r={x['id']:x['content'] for x in rows}
assert len(rows)==len(r)==27 and analysis==[]
v=d['live']
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
k,t=[re.sub('[ً-ْ]','',r[i]) for i in (48457,5261)]
w=d['sources'][0]
def norm(s):
    return ' '.join(re.sub('[ً-ْ،,]','',s).split())
s=d['basinScan']
a,b=[norm(Path(f).read_text()) for f in sys.argv[3:5]]
h=d['hannad']
body=h['chain']+' قالت: '+h['opening']+' خرير الكوثر '+h['ending']
c=d['collision']
note=norm(Path(sys.argv[5]).read_text()).split(c['note'])[1]
assert 'عن أبي جعفر الرازي عن مجاهد عن عائشة مرفوعا' in note
for line,ed,num in zip((a,b),c['editions'],('٦٥','٦٨'),strict=True):
    q=line.split('٦٧ - ')[1].split('٦٨ - ')[0]
    for token in ed['anchors']:
        q=q.split(token,1)[1]
    r65=line.split(num+' - ')[1].split('في أذنيه')[0]+'في أذنيه'
    assert r65.startswith(d['sifa']['chain']) and r65.endswith(d['sifa']['ending'])
    assert 'قالت' in r65 and 'النبي' not in r65 and 'رسول الله' not in r65
assert 'عن مجاهد عن رجل عن عائشة' in norm(t)
assert all(body in norm(row) for row in (k,t))
assert 'وهذا منقطع بين ابن أبي نجيح وعائشة' in norm(k)
assert 'قال السهيلي: ورواه الدارقطني مرفوعا '+d['raw']['chain']+' عن النبي' in norm(k)
assert not re.search('suhayl|suhail|daraqu|daraqut',r[11079],re.I)
assert 'عن ابن أبي نجيح عن عائشة قالت: من أحب أن يسمع خرير الكوثر' in norm(t)
assert not re.search('fingers? in|rushing sound',r[11079],re.I)
assert 'عن قتادة عن أنس بن مالك' in norm(k)
assert 'عن أبي إسحاق عن أبي عبيدة عن عائشة' in norm(k)
assert 'قالت: نهر [عظيم] أعطيه نبيكم' in norm(k)
assert 'O Jibril! What is this" He replied: "This is Al-Kawthar.' in r[11079]
assert not re.search('a.?[iy]sha',r[11079],re.I)
assert all(str(x['source_url'])=='671' for x in rows if x['id'] in (13239,38030))
print('PASS')
