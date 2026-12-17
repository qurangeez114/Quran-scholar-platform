"""Compare scoped descriptions, optionally verifying the Salamah introduction PDF."""
import hashlib
import json
import sys
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-r09-hamidiyya-43-conflict-2026-12-17.json"
d = json.loads(path.read_text())
prior = json.loads(path.with_name("ibn-kathir-108-i02-r09-hamidiyya-register-2026-12-17.json").read_text())
assert d["register"] == prior["register"]
entry, editor = d["comparison"], d["salamah"]
matches = [g for g in d["register"]["groups"] if entry["number"] in g["numbers"]]
assert len(matches) == 1 and matches[0]["numbers"] == [43]
assert (matches[0]["volume_count"], entry["volumes"]) == (1, 2)
assert entry["leaves"] == 1044 and entry["lines"] is None
assert editor["lines"] == [35, 40]
assert all(editor[k] is None for k in ("date", "volumes", "shelfmark"))
assert not entry["plates_inspected"] and d["selected_copy"] is None
assert d["manuscript_leaf_verified"] is False
assert d["controls"] == prior["controls"] and d["controls"]["holds"] == 48
assert d["status"] == prior["status"] and not d["status"]["published"]
if len(sys.argv) == 2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == editor["sha256"]
print("PASS: conflicting volume counts retained; no date or shelfmark transferred")
