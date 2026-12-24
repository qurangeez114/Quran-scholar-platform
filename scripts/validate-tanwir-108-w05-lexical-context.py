"""Validate W05 scope and optional read-only row snapshot."""
import argparse
import hashlib
import json
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/tanwir-108-w05-lexical-context-2026-12-15.json"


def validate(cp, row=None):
    assert cp["claim_id"] == "108-W05" and cp["verse"] == "108:2"
    assert cp["finding"]["voice"] == "anonymous alternative introduced by wa-yuqal"
    assert cp["finding"]["route"] is None
    assert cp["finding"]["translation_change_proposed"] is False
    assert cp["status"] == dict(staged=True, independent_review=False, human_approval=False,
                                published=False, ui_validated=False)
    assert cp["safeguards"]["database_writes"] == cp["safeguards"]["holds_cleared"] == 0
    assert cp["safeguards"]["active_holds"] == 48
    if row:
        assert row["id"] == cp["live"]["english_id"]
        assert row["source_url"] == cp["live"]["source_url"] == "68"
        assert hashlib.sha256(row["content"].encode()).hexdigest() == cp["live"]["sha256"]
        assert "pray to your Lord on the day of immolation and offer a sacrifice" in row["content"]


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("checkpoint", type=Path, nargs="?", default=DEFAULT)
    p.add_argument("--row", type=Path)
    p.add_argument("--self-test", action="store_true")
    a = p.parse_args()
    cp = json.loads(a.checkpoint.read_text())
    row = json.loads(a.row.read_text()) if a.row else None
    validate(cp, row)
    if a.self_test:
        import copy
        for group, key, value in [("finding", "route", "Ibn Abbas"),
                                  ("status", "published", True),
                                  ("safeguards", "holds_cleared", 1)]:
            bad = copy.deepcopy(cp)
            bad[group][key] = value
            try:
                validate(bad, row)
            except AssertionError:
                continue
            raise AssertionError("unsafe mutation accepted")
    print("PASS: W05 lexical context boundary")
