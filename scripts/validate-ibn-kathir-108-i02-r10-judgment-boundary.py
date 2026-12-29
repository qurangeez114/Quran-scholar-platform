"""Check the staged R10 report boundary against optional SELECT-only row snapshots."""
import argparse
import hashlib
import json
import re
import unicodedata
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-r10-judgment-boundary-2026-12-15.json"


def normalize(text):
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", text.replace("ـ", "")).strip()


def validate(cp, rows=None):
    assert cp["target"]["route_id"] == "108-I02-R10"
    assert cp["status"] == dict(staged=True, independent_review=False,
                                human_approval=False, published=False, ui_validated=False)
    assert cp["actions"]["database_writes"] == cp["actions"]["holds_cleared"] == 0
    assert cp["preflight"]["active_holds"] == 48
    assert cp["normalized_arabic_anchors"] == [
        "وقال ابن جرير", "عن سفيان، واسراييل", "وقال اسراييل",
        "وحدثنا ابن حميد", "منقطع بين ابن ابي نجيح وعايشة"]
    assert cp["judgment_applies_to"] == "later_ibn_abi_najih_aisha_report"
    if rows is not None:
        by_id = {row["id"]: row for row in rows}
        for w in cp["witnesses"]:
            row = by_id[w["id"]]
            assert row["source_url"] == w["source_url"]
            assert hashlib.sha256(row["content"].encode("utf-8")).hexdigest() == w["sha256"]
        ar = normalize(by_id[48457]["content"])
        positions = [ar.index(a) for a in cp["normalized_arabic_anchors"]]
        assert positions == sorted(positions)
        later = ar[positions[3]:positions[4]]
        assert "عن ابن ابي نجيح، عن عايشة" in later
        assert "منقطع" not in ar[positions[0]:positions[3]]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("checkpoint", nargs="?", type=Path, default=DEFAULT)
    parser.add_argument("--rows", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    cp = json.loads(args.checkpoint.read_text())
    rows = json.loads(args.rows.read_text()) if args.rows else None
    validate(cp, rows)
    if args.self_test:
        import copy
        for group, key, value in [
            ("status", "published", True),
            ("actions", "holds_cleared", 1),
        ]:
            bad = copy.deepcopy(cp)
            bad[group][key] = value
            try:
                validate(bad, rows)
            except AssertionError:
                continue
            raise AssertionError(f"unsafe change accepted: {group}.{key}")
        bad = copy.deepcopy(cp)
        bad["judgment_applies_to"] = "R10"
        try:
            validate(bad, rows)
        except AssertionError:
            pass
        else:
            raise AssertionError("misattributed judgment accepted")
    print("PASS: R10 judgment boundary" + (" and live snapshot" if rows else ""))
