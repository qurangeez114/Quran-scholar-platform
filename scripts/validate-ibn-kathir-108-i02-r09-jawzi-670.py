"""Check transcription delta and optionally pin the visually inspected scan."""
import hashlib
import json
import sys
from pathlib import Path

stage = Path(__file__).resolve().parents[1] / 'data/tafsir/staging'
prior = (stage / 'ibn-kathir-108-i02-r09-hamidiyya-opening-lines-2026-12-17.json').read_bytes()
record = json.loads((stage / 'ibn-kathir-108-i02-r09-jawzi-670-2026-12-17.json').read_text())
assert hashlib.sha1(b'blob %d\0' % len(prior) + prior).hexdigest() == record['prior_blob']
for key in ('claim', 'route', 'verse', 'live', 'controls', 'status'):
    assert record[key] == json.loads(prior)[key], key
live = record['live']['normalized'].split()
assert live.pop(1) == '[عظيم]'
assert live == record['scan']['normalized'].split() == 'نهر أعطيه نبيكم'.split()
if len(sys.argv) == 2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == record['scan']['sha256']
    print('Scan digest matched')
print('R09: one bracketed adjective; controls unchanged')
