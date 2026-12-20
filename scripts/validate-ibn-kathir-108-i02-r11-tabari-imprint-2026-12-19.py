"""Pass offline 108:1 JSON, then plain text extracts of catalogue and page 207."""
import json,pathlib,sys,re
root=pathlib.Path(__file__).resolve().parents[1]/'data/tafsir/staging'
a,b=[json.loads((root/f).read_text()) for f in ['ibn-kathir-108-i02-r11-tabari-imprint-2026-12-19.json','ibn-kathir-108-i02-r11-tabari-207-2026-12-19.json']]
for k in ('controls','live','status','route','hajr'):
    assert a[k]==b[k]
e=a['earlier']
title,page=[pathlib.Path(f).read_text() for f in sys.argv[2:]]
assert e['title_anchor'] in title
assert all(e['catalogue'] in s for s in (title,page))
assert str(e['exemplar_year_ah']) in e['catalogue'].split('عن نسخة')[1]
assert e['beirut_year'] is None and not e['original_bulaq_seen']
def norm(s):
    return ' '.join(re.sub('[^ء-ي ]','',s).split())
rows={r['id']:norm(r['content']) for r in json.load(open(sys.argv[1]))}
assert e['anchor'] in norm(page) and e['anchor'] in rows[5261]
assert e['anchor'] not in rows[48457]
print('PASS')
