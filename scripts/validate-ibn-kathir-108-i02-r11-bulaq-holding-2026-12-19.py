"""Pass UTF-8 CiNii record text and offline 108:1 JSON rows."""
import json,pathlib,hashlib,sys
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-i02-r11-bulaq-holding-2026-12-19.json','ibn-kathir-108-i02-r11-tabari-imprint-2026-12-19.json']]
for k in ('controls','live','status','route','hajr','earlier'):
    assert a[k]==b[k]
w=a['holding']
s=' '.join(pathlib.Path(sys.argv[1]).read_text().split())
lo,hi=w['partRange']
assert lo<=w['targetPart']<=hi and not w['page_verified']
assert f"الجزء {lo}-{hi} {w['shelfmark']} {w['item']}" in s
assert f"{w['parts']} v. in {w['bindings']}" in s
for t in (w['ncid'],w['imprint'],w['place'],'النيسابوري','الطبري'):
    assert t in s,t
rows={r['id']:r['content'] for r in json.load(open(sys.argv[2]))}
for i,k in [(5261,'tabari_md5'),(48457,'arabic_md5'),(11079,'ibn_kathir_content_md5_each')]:
    assert hashlib.md5(rows[i].encode()).hexdigest()==a['live'][k]
print('PASS')
