#!/usr/bin/env python3
"""Validate R10 edition-locator reconciliation without treating locators as interchangeable."""
import json, sys
from pathlib import Path

def validate(d):
    assert (d["surah"], d["verse"], d["claim_id"], d["route_id"]) == (108, 1, "108-I02", "108-I02-R10")
    assert d["status"] == "staged_tabari_print_locator_reconciliation_unresolved"
    assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
    assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
    assert d["preflight"]["pr470"] == {"state":"open","draft":True,"merged":False,"correction_applied":False}
    assert d["published"] is False and d["ui_validated"] is False and d["database_written"] is False
    assert d["bounded_action"]["holds_cleared"] == 0 and d["bounded_action"]["proposition_count_effect"] == 0
    assert d["live_read_only"]["surah108_accuracy_analysis_rows"] == 0
    assert d["live_read_only"]["arabic_entry"]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
    assert d["live_read_only"]["english_entry"]["content_md5"] == "5593d647a3c023779db6fe6b778325e5"
    loc = d["source_locator_reconciliation"]
    assert len(loc["witnesses"]) == 4
    assert loc["witnesses"][1]["locator"] == "vol. 30, p. 207"
    assert "30/361" in loc["witnesses"][3]["locator"]
    assert loc["witnesses"][2]["route_text_verified_from_scan"] is False
    assert loc["locator_discrepancy"]["state"] == "unresolved_edition_or_pagination_difference"
    assert len(loc["locator_discrepancy"]["locators"]) == 3
    assert d["approval_and_publication"]["reviewer"].endswith("pending")
    assert any("Visually inspect" in item for item in d["unresolved"])
    assert d["next_bounded_step"].startswith("Independent scholar compares")
    
if __name__ == "__main__":
    p = Path(sys.argv[1]) if len(sys.argv)>1 else Path("checkpoint.json")
    validate(json.loads(p.read_text(encoding="utf-8")))
    print("PASS: R10 locator discrepancy preserved; all 74/48 and scholar holds remain; staged only.")
