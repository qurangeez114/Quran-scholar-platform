"""Pass the Ottoman register PDF to check its digest as well."""
import hashlib
import json
import sys
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-r09-hamidiyya-register-2026-12-17.json"
d = json.loads(path.read_text())
prior = json.loads(path.with_name("ibn-kathir-108-i02-r09-hamidiyya-catalog-2026-12-16.json").read_text())
assert d["secondary"] == prior["lead"] and d["secondary"]["raw"] == "42 / 3"
a, b = d["register"]["groups"]
assert a["numbers"] == [41, 42] and a["volume_marks"] == [1, 2]
assert b["numbers"] == [43] and b["meaning"] == "another copy"
assert all(len(g["numbers"]) == g["volume_count"] for g in (a, b))
assert d["selected_copy"] is None and d["manuscript_leaf_verified"] is False
assert d["controls"] == prior["controls"] and d["controls"]["holds"] == 48
assert d["status"] == prior["status"] and not d["status"]["published"]
if len(sys.argv) == 2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == d["register"]["sha256"]
print("PASS: 41–42 distinct from 43; no manuscript selected")
