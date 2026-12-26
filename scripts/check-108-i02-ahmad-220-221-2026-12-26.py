"""Inputs: S108 REST entries, analysis, Dorar Qurtuba extract and Arnaut transcription."""
import json, hashlib, sys, re
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[1]/'data/tafsir/staging/108-i02-ahmad-220-221-2026-12-26.json').read_text())
data,analysis=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
rows={r['id']:r['content'] for r in data}
assert len(data)==len(rows)==27 and analysis==[]
v=d['live']
for k,h in {**v['qurtubi_control_hashes'],48457:v['arabic_md5'],5261:v['tabari_md5'],11079:v['ibn_kathir_content_md5_each']}.items():
    assert hashlib.md5(rows[int(k)].encode()).hexdigest()==h
q,a=[re.sub('[ً-ْ،:]','',Path(f).read_text()) for f in sys.argv[3:]]
assert q.index('قرطبة') < q.index('3/ 220') < q.index('13330-')
assert a.index('٢٢٠/٣') < a.index('١٣٣٠٦-') < a.index('٢٢١/٣')
for src,s in zip(d['sources'][-2:],[q.split('13330-')[1],a.split('١٣٣٠٦-')[1]]):
    r=s[:470]
    assert 'أبو سلمة الخزاعي '+src['verb'] in r
    assert 'عن عبد الله بن مسلم عن ابن شهاب عن أنس' in r
    assert r.index('الكوثر') < r.index('الجزر') < r.index('أكلتها أنعم منها يا عمر')
assert r.index('الكوثر') < r.index('٢٢١/٣') < r.index('الجزر')
assert '3:220' not in rows[11079] and d['proposal']['before'] in rows[11079]
print('PASS')
