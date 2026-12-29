#!/usr/bin/env python3
"""Validate the staged Q04B checkpoint; no network or database access."""
import argparse
import hashlib
import json
from pathlib import Path

CHECKPOINT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q04b-review-2026-12-15.json"

def validate(doc):
    assert doc["claim_id"] == "108-Q04B"
    assert doc["surah"] == 108
    assert doc["baseline"]["arabic"]["entry_id"] == 13239
    assert doc["baseline"]["english"]["entry_id"] == 38030
    assert doc["baseline"]["legacy_source_id"] == "671"
    assert doc["evidence"]["arabic_anchor"] == "الرابع : القرآن ; قاله الحسن"
    assert doc["evidence"]["role"] == "reported_opinion"
    assert doc["evidence"]["oral_chain"] is None
    assert doc["evidence"]["english_coverage"] == "absent_from_stored_english"
    assert doc["status"]["independent_review"] == "pending"
    assert doc["status"]["human_approval"] == "pending"
    assert doc["status"]["published"] is False
    assert doc["holds"]["cleared"] == 0
    assert doc["holds"]["baseline_active_holds"] == 48

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=Path, help="Optional local JSON array of read-only row snapshots")
    args = parser.parse_args()
    doc = json.loads(CHECKPOINT.read_text(encoding="utf-8"))
    validate(doc)
    if args.rows:
        rows = {r["id"]: r for r in json.loads(args.rows.read_text(encoding="utf-8"))}
        for lang in ("arabic", "english"):
            expected = doc["baseline"][lang]
            row = rows[expected["entry_id"]]
            assert str(row["source_url"]) == doc["baseline"]["legacy_source_id"]
            assert hashlib.sha256(row["content"].encode("utf-8")).hexdigest() == expected["sha256"], lang
        assert doc["evidence"]["arabic_anchor"] in rows[13239]["content"]
        assert doc["evidence"]["arabic_anchor"] not in rows[38030]["content"]
    print("Q04B checkpoint valid" + ("; row hashes and Arabic anchor match" if args.rows else ""))

if __name__ == "__main__":
    main()
