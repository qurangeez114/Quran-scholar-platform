#!/usr/bin/env python3
"""Check staged Q07 route boundary without database access."""
import json
import sys
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q07-abu-salih-2026-12-15.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["claim_id"] == "108-Q07"
assert d["status"]["published"] is False
assert d["status"]["independent_review"] == "pending"
assert d["holds"]["cleared"] == 0
assert d["legacy_source_id"] == "671"
if len(sys.argv) > 1:
    import hashlib
    rows = {r["id"]: r["content"] for r in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))}
    for id_, sha in zip(d["entry_ids"], d["sha256"]):
        assert hashlib.sha256(rows[id_].encode()).hexdigest() == sha
    assert d["arabic_anchor"] in rows[13240]
    assert d["english_anchor"] in rows[38031]
print("Q07 checkpoint PASS")
