"""Check W07 encoding evidence against a read-only row snapshot."""
import argparse
import hashlib
import json
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/tanwir-108-w07-encoding-2026-12-15.json"


def validate(cp, row=None):
    assert cp["claim_id"] == "108-W07"
    assert cp["status"] == dict(staged=True, independent_review=False, human_approval=False,
                                published=False, ui_validated=False)
    assert cp["actions"]["database_writes"] == cp["actions"]["holds_cleared"] == 0
    if row:
        assert row["id"] == cp["live"]["id"] and row["source_url"] == "68"
        text = row["content"]
        assert hashlib.sha256(text.encode()).hexdigest() == cp["live"]["sha256"]
        offsets = [i for i, c in enumerate(text) if c == "\ufffd"]
        assert offsets == cp["live"]["replacement_codepoint_offsets"] and len(offsets) == 2
        assert text[offsets[0]+1:offsets[1]].startswith("Muhammad")
        assert text[offsets[0]+1:offsets[1]].endswith("posterity")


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
        bad = copy.deepcopy(cp)
        bad["status"]["published"] = True
        try:
            validate(bad, row)
        except AssertionError:
            pass
        else:
            raise AssertionError("publication mutation accepted")
    print("PASS: W07 encoding boundary")
