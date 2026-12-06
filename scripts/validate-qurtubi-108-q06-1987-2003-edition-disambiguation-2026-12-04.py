#!/usr/bin/env python3
"""Keep the Q06 print-edition crosswalk conservative and explicitly held."""
import copy, json, sys
from pathlib import Path

PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q06-1987-2003-edition-disambiguation-2026-12-04.json"

def check(d):
    assert d["target"]["claim_id"] == "108-Q06"
    assert d["preflight"]["blocker_matrix"]["claims"] == 74
    assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
    assert d["preflight"]["blocker_matrix"]["cleared_holds"] == 0
    assert d["baseline"]["active_holds"] == 48 and d["baseline"]["holds_cleared"] == 0
    assert d["finding"]["direct_page_image_inspected"] is False
    assert d["finding"]["source_id_mapped_to_specific_edition"] is False
    assert d["finding"]["page_locator_verified_against_print"] is False
    assert "do not equate" in d["finding"]["bibliographic_crosswalk"].lower()
    assert d["finding"]["legacy_source_id"] == "671"
    assert d["action"]["live_rows_changed"] is False
    assert d["action"]["sql_executed"] is False
    assert d["action"]["published"] is False and d["action"]["ui_validated"] is False
    assert len(d["unresolved_holds"]) == 8

def main():
    d = json.loads(PATH.read_text(encoding="utf-8"))
    check(d)
    mutations = [
      lambda x: x["preflight"]["blocker_matrix"].update(cleared_holds=1),
      lambda x: x["finding"].update(source_id_mapped_to_specific_edition=True),
      lambda x: x["finding"].update(page_locator_verified_against_print=True),
      lambda x: x["action"].update(live_rows_changed=True),
      lambda x: x["action"].update(published=True),
    ]
    rejected = 0
    for mutate in mutations:
        x = copy.deepcopy(d); mutate(x)
        try: check(x)
        except AssertionError: rejected += 1
    assert rejected == len(mutations), f"rejected {rejected}/{len(mutations)}"
    print("PASS: Q06 edition disambiguation checkpoint validated; 5 unsafe mutations rejected")

if __name__ == "__main__":
    main()
