"""Validate Q04A staged source boundary; optional read-only row snapshot."""
import argparse
import hashlib
import json
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q04a-partial-book-2026-12-15.json"


def validate(cp, row=None):
    assert cp["claim_id"] == "108-Q04A" and cp["verse"] == "108:1"
    assert cp["finding"]["voice"] == "Ikrima reported"
    assert cp["finding"]["coverage"] == "partial_book_wording_only"
    assert cp["finding"]["route"] is None
    assert cp["finding"]["translation_change_proposed"] is False
    assert cp["status"] == dict(staged=True, independent_review=False, human_approval=False,
                                published=False, ui_validated=False)
    assert cp["actions"]["database_writes"] == cp["actions"]["holds_cleared"] == 0
    if row:
        assert row["id"] == cp["baseline"]["english_id"]
        assert row["source_url"] == "671"
        assert hashlib.sha256(row["content"].encode()).hexdigest() == cp["baseline"]["english_sha256"]


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("checkpoint", type=Path, nargs="?", default=DEFAULT)
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    cp = json.loads(a.checkpoint.read_text())
    validate(cp)
    if a.self_test:
        import copy
        for group, key, value in [("finding", "coverage", "full"),
                                  ("finding", "route", "Ikrima"),
                                  ("status", "published", True)]:
            bad = copy.deepcopy(cp)
            bad[group][key] = value
            try:
                validate(bad)
            except AssertionError:
                continue
            raise AssertionError("unsafe mutation accepted")
    print("PASS: Q04A staged boundary")
