#!/usr/bin/env python3
"""Validate the bounded R10 Tabari locator/branch-scope checkpoint."""
import json, sys
from pathlib import Path

def validate(d):
    assert (d["surah"], d["verse"], d["claim_id"], d["route_id"]) == (108, 1, "108-I02", "108-I02-R10")
    assert d["status"] == "staged_tabari_edition_locator_and_branch_scope_recheck_not_complete"
    assert d["database_written"] is False and d["published"] is False and d["ui_validated"] is False
    assert d["independent_scholarly_review"] == "pending" and d["human_approval"] == "pending"
    assert d["comparison"]["proposition_count_effect"] == 0
    assert d["comparison"]["authentication"] == "not_assessed"
    assert "separates a Sufyan branch" in d["comparison"]["material_scope_difference"]
    tabari = d["tabari_digital_witnesses"][1]
    assert "first edition 1323 AH, vol. 30, p. 207" in tabari["locator"]
    assert "no physical scan inspected" in tabari["locator"]
    assert len(tabari["observed_branches"]) == 2
    assert "حدثنا أبو كريب" in tabari["observed_branches"][0]
    assert "حدثنا وكيع عن إسرائيل" in tabari["observed_branches"][1]
    assert d["ibn_kathir_live_witness"]["entry_id"] == 48457
    assert d["ibn_kathir_live_witness"]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
    assert d["live_readback"]["access"] == "read_only"
    assert d["preflight"]["claims"] == 74 and d["preflight"]["active_holds"] == 48
    assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
    assert d["preflight"]["pr470"]["draft"] is True and d["preflight"]["pr470"]["merged"] is False
    assert d["preflight"]["matching_open_r10_prs"] == 0

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path("data/tafsir/staging/ibn-kathir-108-i02-r10-tabari-edition-scope-2026-12-09.json")
    validate(json.loads(path.read_text(encoding="utf-8")))
    print("PASS: R10 branch/locator scope preserved; staging only; no hold cleared or live write.")
