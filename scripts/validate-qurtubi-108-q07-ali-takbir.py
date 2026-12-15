#!/usr/bin/env python3
"""Validate Q07 checkpoint against optional local read-only snapshots."""
import json, hashlib, sys
from pathlib import Path
d = json.loads((Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q07-ali-takbir-2026-12-15.json").read_text(encoding="utf-8"))
assert d["claim_id"] == "108-Q07" and d["legacy_source_id"] == "671"
assert not d["status"]["published"] and d["status"]["independent_review"] == "pending"
assert d["holds"]["cleared"] == 0 and d["holds"]["active"] == 48
if len(sys.argv) > 1:
    rows = {r["id"]:r["content"] for r in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))}
    for id_, sha in zip(d["entry_ids"], d["sha256"]):
        assert hashlib.sha256(rows[id_].encode()).hexdigest() == sha
    assert d["arabic_anchor"] in rows[13240]
    assert d["english_anchor"] in rows[38031]
print("Q07 PASS")
