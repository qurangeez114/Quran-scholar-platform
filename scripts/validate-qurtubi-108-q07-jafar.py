#!/usr/bin/env python3
"""Validate staged Ja'far clause against optional local row snapshots."""
import hashlib
import json
import sys
from pathlib import Path
p = Path(__file__).resolve().parents[1]
d = json.loads((p / "data/tafsir/staging/qurtubi-108-q07-jafar-2026-12-15.json").read_text(encoding="utf8"))
assert d["claim_id"] == "108-Q07"
assert d["legacy_source_id"] == "671"
assert d["status"]["independent_review"] == "pending" and not d["status"]["published"]
assert d["holds"]["cleared"] == 0 and d["holds"]["active"] == 48
if len(sys.argv) > 1:
    rows = {r["id"]: r["content"] for r in json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))}
    for id_, sha in zip(d["entry_ids"], d["sha256"]):
        assert hashlib.sha256(rows[id_].encode()).hexdigest() == sha
    for key in ("arabic_anchor", "arabic_detail"):
        assert d[key] in rows[13240]
    for key in ("english_anchor", "english_detail"):
        assert d[key] in rows[38031]
print("Ja'far checkpoint PASS")
