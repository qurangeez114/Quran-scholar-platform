#!/usr/bin/env python3
"""Validate the Q06 1987 volume-four retrieval lead without promoting it to source proof."""
import copy
import json
from pathlib import Path

ARTIFACT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q06-nii-volume4-copy-identifier-2026-12-05.json"

def validate(d):
    assert d["target"]["claim_id"] == "108-Q06"
    assert d["preflight"]["chapter_blocker_matrix"]["claims"] == 74
    assert d["preflight"]["chapter_blocker_matrix"]["active_holds"] == 48
    assert d["preflight"]["chapter_blocker_matrix"]["cleared_holds"] == 0
    readiness = d["preflight"]["six_scholar_readiness"]
    assert readiness["publication_ready_rows"] == 0
    assert readiness["complete_scholars"] == 0
    assert readiness["qurtubi_active_holds"] == 8
    assert d["finding"]["1987_edition_catalog_identity"].startswith("IDENTIFIED at bibliographic level")
    assert d["finding"]["volume4_physical_retrieval_lead"].startswith("IDENTIFIED:")
    assert d["finding"]["title_page_inspected"] is False
    assert d["finding"]["printed_pages_1987_1988_inspected"] is False
    assert d["finding"]["quranpedia_citation_mapped_to_this_edition"] is False
    assert d["finding"]["live_source_url_671_mapped"] is False
    assert d["preflight"]["live_read_only"]["qurtubi_108_2_ar"]["source_url"] == "671"
    assert d["preflight"]["live_read_only"]["qurtubi_108_2_en"]["source_url"] == "671"
    assert d["action"]["live_rows_changed"] is False
    assert d["action"]["sql_executed"] is False
    assert d["action"]["holds_cleared"] == 0
    assert d["action"]["published"] is False
    assert d["action"]["ui_validated"] is False
    assert d["action"]["deployed"] is False
    assert d["pull_request"]["state"] == "open" and d["pull_request"]["draft"] is True and d["pull_request"]["merged"] is False

def main():
    d = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    validate(d)
    cases = []
    x = copy.deepcopy(d); x["finding"]["title_page_inspected"] = True; cases.append(x)
    x = copy.deepcopy(d); x["finding"]["printed_pages_1987_1988_inspected"] = True; cases.append(x)
    x = copy.deepcopy(d); x["finding"]["live_source_url_671_mapped"] = True; cases.append(x)
    x = copy.deepcopy(d); x["action"]["holds_cleared"] = 1; cases.append(x)
    x = copy.deepcopy(d); x["action"]["live_rows_changed"] = True; cases.append(x)
    x = copy.deepcopy(d); x["preflight"]["live_read_only"]["qurtubi_108_2_ar"]["source_url"] = "https://example.invalid"; cases.append(x)
    x = copy.deepcopy(d); x["pull_request"]["merged"] = True; cases.append(x)
    rejected = 0
    for x in cases:
        try:
            validate(x)
        except AssertionError:
            rejected += 1
    assert rejected == len(cases), f"rejected {rejected}/{len(cases)} unsafe mutations"
    print(f"PASS: Q06 catalog lead validated; {rejected} unsafe promotions/writes rejected")

if __name__ == "__main__":
    main()
