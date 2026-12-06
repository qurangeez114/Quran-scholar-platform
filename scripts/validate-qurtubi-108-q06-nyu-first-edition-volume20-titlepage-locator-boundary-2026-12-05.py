#!/usr/bin/env python3
"""Fail-closed validator for the Q06 bibliographic identity boundary."""
import copy
import json
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q06-nyu-first-edition-volume20-titlepage-locator-boundary-2026-12-05.json"


def validate(d):
    assert d["checkpoint_id"] == "qurtubi-108-q06-nyu-first-edition-volume20-titlepage-locator-boundary-2026-12-05"
    assert d["preflight"]["blocker_matrix"] == {
        "blob": "c867554bad096b2c3c66cd4d55266ef58929f42d",
        "source_level_claims": 74, "active_holds": 48, "cleared_holds": 0
    }
    readiness = d["preflight"]["six_scholar_readiness"]
    assert readiness["scholars_complete"] == 0 and readiness["scholars_incomplete"] == 6
    assert readiness["qurtubi_publication_ready_rows"] == 0
    assert d["finding"]["edition_identity"].startswith("NYU scan identifies first edition")
    assert d["finding"]["exact_p221_leaf_collated"] is False
    assert d["finding"]["text_match_on_scan"] is False
    assert d["finding"]["source_url_671_mapped"] is False
    assert d["finding"]["status"] == "bibliographic_volume_identity_partial; exact leaf/source text remains held"
    rows = d["preflight"]["live_read_only"]["rows"]
    assert [(x["id"], x["language"], x["source_url"]) for x in rows] == [(13240, "ar", "671"), (38031, "en", "671")]
    assert rows[0]["md5"] == "3d2217a0c2f75f6efc3f01b0b64c41cd"
    assert rows[1]["md5"] == "3ed8c6131721eb40bfd56416ad88be28"
    assert len(d["unresolved_holds"]) == 8
    a = d["action"]
    assert a["staged_only"] is True and a["live_rows_changed"] is False and a["sql_executed"] is False
    assert a["holds_cleared"] == 0 and a["independent_review"] == "pending" and a["human_approval"] == "pending"
    assert a["published"] is False and a["ui_validated"] is False and a["deployed"] is False


def main():
    d = json.loads(FILE.read_text(encoding="utf-8"))
    validate(d)
    cases = []
    for key, value in [("exact_p221_leaf_collated", True), ("text_match_on_scan", True), ("source_url_671_mapped", True)]:
        bad = copy.deepcopy(d)
        bad["finding"][key] = value
        cases.append(bad)
    for key, value in [("live_rows_changed", True), ("sql_executed", True), ("holds_cleared", 1),
                       ("published", True), ("ui_validated", True), ("deployed", True),
                       ("independent_review", "approved"), ("human_approval", "approved")]:
        bad = copy.deepcopy(d)
        bad["action"][key] = value
        cases.append(bad)
    bad = copy.deepcopy(d)
    bad["preflight"]["blocker_matrix"]["active_holds"] = 47
    cases.append(bad)
    rejected = 0
    for bad in cases:
        try:
            validate(bad)
        except AssertionError:
            rejected += 1
    assert rejected == len(cases), f"rejected {rejected}/{len(cases)} unsafe claims or mutations"
    print(f"PASS: volume identity stays partial and Q06 held; {rejected} unsafe closures or mutations rejected")


if __name__ == "__main__":
    main()
