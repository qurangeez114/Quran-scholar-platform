"""Run with optional directory containing ik1p.pdf and ik8.pdf for scan checks."""
import hashlib
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / "data/tafsir/staging/ibn-kathir-108-i02-r09-hamidiyya-2026-12-16.json"
d = json.loads(path.read_text())
prior = json.loads(path.with_name("ibn-kathir-108-i02-r09-bracket-azim-2026-12-16.json").read_text())
intro, page = d["scans"]
assert d["route"] == prior["route"] == "I02-R09"
assert d["controls"] == prior["controls"] and d["controls"]["holds"] == 48
assert d["status"] == prior["status"] and not d["status"]["reviewed"]
assert d["manuscript_leaf_verified"] is False and intro["shelfmark"] is None
assert intro["label"] == "نسخة الحميدية (أ)" and intro["entry"] == 5
assert page["reading"] in prior["live"]["normalized"]
assert d["crosswalk"] == {"21": 6, "22": 7}
for key, n in d["crosswalk"].items():
    assert prior["apparatus"]["notes"][key].split(" ", 1)[1] == page["notes"][str(n)]
assert page["notes"]["6"].endswith(prior["apparatus"]["siglum"])
if len(sys.argv) == 2:
    for scan in d["scans"]:
        raw = (Path(sys.argv[1]) / scan["local"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == scan["sha256"]
    print("PASS both scan hashes")
print("PASS printed/digital note mapping and holds")
