"""Arguments: REST entries, analysis, NYU PDF, Kashf HTML section 0009."""
import sys, json, hashlib, re, html
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-majma-18456-2026-12-31.json').read_text())
entries,analysis,pdf,kashf=map(Path,sys.argv[1:])
r={x['id']:x['content'] for x in json.loads(entries.read_text())}
v=d['live']
assert len(r)==27 and json.loads(analysis.read_text())==[]
for key,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(r[int(key)].encode()).hexdigest()==h
# Print readings inspected visually; pin exact scan.
m=d['majma']
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==m['sha256']
s=kashf.read_text().split('data-page="179"',1)[1].split('</section>',1)[0]
s=' '.join(re.sub('[ً-ْ،]','',html.unescape(re.sub('<[^>]*>',' ',s))).split())
note=s.split('٣٤٨٦',1)[1].split('٣٤٨٧')[0]
a,b=note.split('وحديث أسامة')
assert 'من حديث خولة' in a and 'لأحمد والطبراني' in a
assert m['digital_only_numbers']['18456'][1:] in a and 'حرام بن عثمان' in b
assert 'رجالهما رجال الصحيح' not in b
print('PASS')
