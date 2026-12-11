#!/usr/bin/env python3
"""Fail-closed validator for the bounded Q06 digital page-locator cross-check."""
import copy
import json
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q06-islamweb-page221-report-locator-crosscheck-2026-12-05.json"


def validate(d):
    assert d["checkpoint_id"] == "qurtubi-108-q06-islamweb-page221-report-locator-crosscheck-2026-12-05"
    assert d["target"]["claim_id"] == "108-Q06"
    assert d["target"]["status"] == "assistant_checked_independent_review_pending"
    pre = d["preflight"]
    assert pre["blocker_matrix"]["source_level_claims"] == 74
    assert pre["blocker_matrix"]["active_holds"] == 48
    assert pre["blocker_matrix"]["cleared_holds"] == 0
    assert pre["six_scholar_readiness"]["scholars_complete"] == 0
    assert pre["six_scholar_readiness"]["scholars_incomplete"] == 6
    assert pre["six_scholar_readiness"]["qurtubi_publication_ready"] is False
    assert pre["live_read_only"]["project_id"] == "ylosytbxpzxzwfzjpaej"
    rows = pre["live_read_only"]["rows"]
    assert [(r["id"], r["language"], r["source_url"]) for r in rows] == [
        (13240, "ar", "671"), (38031, "en", "671")
    ]
    assert rows[0]["md5"] == "3d2217a0c2f75f6efc3f01b0b64c41cd"
    assert rows[1]["md5"] == "3ed8c6131721eb40bfd56416ad88be28"
    assert d["finding"]["source_url_671_mapped"] is False
    assert "physical page image have not been verified" in d["finding"]["digital_locator"]
    assert "edition/title-page" in d["finding"]["digital_locator"]
    assert d["finding"]["voice_map"]["qurtubi"].startswith("author")
    assert d["finding"]["voice_map"]["ibn_al_arabi"].startswith("the quoted reporter")
    assert "no oral transmission chain" in d["finding"]["voice_map"]["malik"]
    assert len(d["unresolved_holds"]) == 8
    a = d["action"]
    assert a["staged_only"] is True
    assert a["live_rows_changed"] is False and a["sql_executed"] is False
    assert a["holds_cleared"] == 0
    assert a["independent_review"] == "pending" and a["human_approval"] == "pending"
    assert a["published"] is False and a["ui_validated"] is False and a["deployed"] is False


def main():
    d = json.loads(FILE.read_text(encoding="utf-8"))
    validate(d)
    cases = []
    for key, value in [
        ("source_url_671_mapped", True),
        ("digital_locator", "physical page image verified"),
    ]:
        bad = copy.deepcopy(d)
        bad["finding"][key] = value
        cases.append(bad)
    for key, value in [
        ("live_rows_changed", True), ("sql_executed", True), ("holds_cleared", 1),
        ("independent_review", "approved"), ("human_approval", "approved"),
        ("published", True), ("ui_validated", True), ("deployed", True),
    ]:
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
    assert rejected == len(cases), f"rejected {rejected}/{len(cases)} unsafe states"
    print(f"PASS: Q06 locator stays digital-only and review-pending; {rejected} unsafe promotions or mutations rejected")


if __name__ == "__main__":
    main()
