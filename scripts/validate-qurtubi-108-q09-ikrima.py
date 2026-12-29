#!/usr/bin/env python3
import hashlib, json, sys
from pathlib import Path
p = Path(__file__).resolve().parents[1]
d = json.loads((p / "data/tafsir/staging/qurtubi-108-q09-ikrima-2026-12-15.json").read_text(encoding="utf8"))
assert d["claim_id"] == "108-Q09" and d["legacy_source_id"] == "671"
assert not d["status"]["published"] and d["status"]["independent_review"] == "pending"
assert d["holds"]["cleared"] == 0 and d["holds"]["active"] == 48
if len(sys.argv) > 1:
    rows = {r["id"]: r["content"] for r in json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))}
    for id_, sha in zip(d["entry_ids"], d["sha256"]):
        assert hashlib.sha256(rows[id_].encode()).hexdigest() == sha
    assert d["arabic_anchor"] in rows[13241] and d["english_anchor"] in rows[38032]
print("Q09 report PASS")
