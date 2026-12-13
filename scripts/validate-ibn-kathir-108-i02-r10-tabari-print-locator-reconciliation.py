#!/usr/bin/env python3
"""Validate the R10 Bulaq scan correction and new bounded checkpoint."""
import json, sys
from pathlib import Path

def common(d):
    assert (d["surah"], d["verse"], d["claim_id"], d["route_id"]) == (108, 1, "108-I02", "108-I02-R10")
    assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
    assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
    p470=d["preflight"]["pr470"]
    assert p470["state"] == "closed" and p470["draft"] is False and p470["merged"] is True
    assert p470["correction_applied"] is False
    assert (p470["live_row_id"],p470["live_source_url"],p470["live_md5"],p470["mujahid_position"]) == (38030,"671","a2ed72b9348cbf3c4fbcfff5e7567bb7",82)
    assert d["published"] is False and d["ui_validated"] is False and d["database_written"] is False
    assert d["bounded_action"]["holds_cleared"] == 0 and d["bounded_action"]["proposition_count_effect"] == 0
    assert d["live_read_only"]["surah108_accuracy_analysis_rows"] == 0
    assert d["live_read_only"]["arabic_entry"]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
    assert d["live_read_only"]["english_entry"]["content_md5"] == "5593d647a3c023779db6fe6b778325e5"

def validate_amended(d):
    common(d)
    loc=d["source_locator_reconciliation"]
    assert len(loc["witnesses"]) == 5 and loc["witnesses"][1]["locator"] == "vol. 30, p. 207"
    assert "lines 61-64" in loc["witnesses"][4]["locator"]
    assert loc["witnesses"][4]["observed_branch_count"] == 2
    assert "separate Waki branches" in loc["witnesses"][4]["observation"]
    assert "30/361" in loc["witnesses"][3]["locator"]
    assert loc["witnesses"][2]["scan_inspected"] is True
    assert loc["witnesses"][2]["route_text_verified_from_scan"] is False
    assert "printed p. 181" in loc["witnesses"][2]["locator"] and "al-Qāriʿah" in loc["witnesses"][2]["locator"]
    assert loc["locator_discrepancy"]["state"] == "unresolved_edition_or_pagination_difference"
    assert any("Do not cite Bulaq PDF" in x for x in loc["locator_discrepancy"]["do_not_conclude"])
    assert d["amendments"][-2]["superseded_claim"] and "not the Kawthar route" in d["amendments"][-2]["correction"]
    assert d["amendments"][-1]["superseded_claim"] is None
    assert "branch structure" in d["amendments"][-1]["correction"]
    assert d["next_bounded_step"].startswith("Continue locating the al-Kawthar passage")

def validate_new(d):
    common(d)
    assert d["status"] == "staged_scan_visual_check_disconfirms_candidate_locator"
    assert d["preflight"]["matrix_blob"] == "c867554bad096b2c3c66cd4d55266ef58929f42d"
    assert d["preflight"]["closure_readiness_blob"] == "cbc3e6bd60c552de630fc872e94c02bb84d42373"
    scan=d["scan_visual_check"]
    assert [(x["pdf_page"],x["printed_page"]) for x in scan["observations"]] == [(184,181),(185,182)]
    assert all("al-Qāriʿah" in x["visible_text"] for x in scan["observations"])
    assert scan["surah108_passage_located"] is False and scan["r10_route_text_verified_from_scan"] is False
    assert d["correction"]["prior_inference_superseded"] is True and "Do not use this scan range" in d["correction"]["correction"]
    assert "30/361" in d["correction"]["locator_impact"]
    assert d["preflight"]["pr470"]["correction_applied"] is False
    assert d["next_bounded_step"].startswith("Locate the al-Kawthar passage")

if __name__ == "__main__":
    validate_amended(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    validate_new(json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")))
    print("PASS: Bulaq scan correction explicit; Kawthar page remains unlocated; all 74/48 holds preserved; staged only.")
