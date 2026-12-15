"""Check W07 staged attribution against an optional read-only snapshot."""
import argparse
import hashlib
import json
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/tanwir-108-w07-speaker-boundary-2026-12-15.json"


def validate(cp, row=None):
    assert cp["claim_id"] == "108-W07" and cp["verse"] == "108:3"
    assert cp["finding"]["route"] is None
    assert cp["finding"]["speaker"] == "unnamed plural in وذلك أنهم قالوا"
    assert cp["status"] == dict(staged=True, independent_review=False, human_approval=False,
                                published=False, ui_validated=False)
    assert cp["actions"]["database_writes"] == cp["actions"]["holds_cleared"] == 0
    assert cp["preflight"]["active_holds"] == 48
    if row:
        assert row["id"] == cp["live"]["id"] and row["source_url"] == "68"
        assert hashlib.sha256(row["content"].encode()).hexdigest() == cp["live"]["sha256"]
        assert "they said:" in row["content"]
        assert row["content"].count("\ufffd") > 0


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("checkpoint", nargs="?", type=Path, default=DEFAULT)
    p.add_argument("--row", type=Path)
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    cp = json.loads(a.checkpoint.read_text())
    row = json.loads(a.row.read_text()) if a.row else None
    validate(cp, row)
    if a.self_test:
        import copy
        for group, key, value in [("finding", "route", "Ibn Abbas"),
                                  ("status", "published", True), ("actions", "holds_cleared", 1)]:
            bad = copy.deepcopy(cp)
            bad[group][key] = value
            try:
                validate(bad, row)
            except AssertionError:
                continue
            raise AssertionError("unsafe mutation accepted")
    print("PASS: W07 speaker boundary")
