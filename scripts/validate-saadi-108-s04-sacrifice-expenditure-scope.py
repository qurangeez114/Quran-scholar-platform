"""Validate the staged S04 sacrifice/expenditure boundary; no network or writes."""
import argparse
import hashlib
import json
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/saadi-108-s04-sacrifice-expenditure-scope-2026-12-15.json"


def validate(cp, rows=None):
    assert cp["claim_id"] == "108-S04" and cp["verse"] == "108:2"
    assert cp["finding"]["voice"] == "saadi_own_explanation"
    assert cp["finding"]["translation_change_proposed"] is False
    assert cp["status"] == dict(staged=True, independent_review=False,
                                human_approval=False, published=False, ui_validated=False)
    assert cp["safeguards"]["database_writes"] == cp["safeguards"]["holds_cleared"] == 0
    assert cp["preflight"]["active_holds"] == 48
    assert cp["anchors"]["ar"] == ["بأفضل ما عند العبد من النحائر", "وإخراج للمال الذي جبلت النفوس على محبته والشح به"]
    assert cp["anchors"]["en"] == ["the finest of what the servant possesses of sacrificial animals", "an expending of wealth which souls are created to love and are stingy with"]
    assert [(w["id"], w["language"], w["source_url"]) for w in cp["witnesses"]] == [(36287, "ar", "1376"), (48104, "en", "1376")]
    if rows is not None:
        indexed = {r["id"]: r for r in rows}
        for w in cp["witnesses"]:
            row = indexed[w["id"]]
            assert row["language"] == w["language"] and row["source_url"] == w["source_url"]
            assert hashlib.sha256(row["content"].encode()).hexdigest() == w["sha256"]
            positions = [row["content"].index(a) for a in cp["anchors"][w["language"]]]
            assert positions == sorted(positions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", nargs="?", type=Path, default=DEFAULT)
    parser.add_argument("--rows", type=Path, help="optional local SELECT-only row snapshot")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    cp = json.loads(args.checkpoint.read_text())
    rows = json.loads(args.rows.read_text()) if args.rows else None
    validate(cp, rows)
    if args.self_test:
        import copy
        for group, key, value in [("status", "published", True),
                                  ("safeguards", "holds_cleared", 1),
                                  ("finding", "voice", "transmitted_report"),
                                  ("anchors", "ar", ["النحر"])]:
            bad = copy.deepcopy(cp)
            bad[group][key] = value
            try:
                validate(bad, rows)
            except (AssertionError, KeyError, ValueError):
                continue
            raise AssertionError(f"unsafe mutation accepted: {group}.{key}")
    print("PASS: S04 staged boundary" + (" and row snapshot" if rows else ""))
