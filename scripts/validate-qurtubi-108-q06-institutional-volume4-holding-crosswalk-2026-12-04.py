#!/usr/bin/env python3
"""Validate Q06 catalog page-span compatibility without resolving provenance."""
import copy, json, sys
from pathlib import Path
P = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-institutional-volume4-holding-crosswalk-2026-12-04.json"
def check(x):
    assert x["target"]["claim_id"] == "108-Q06"
    assert x["preflight"]["blocker_matrix"]["claims"] == 74
    assert x["preflight"]["blocker_matrix"]["active_holds"] == 48
    assert x["preflight"]["blocker_matrix"]["holds_cleared"] == 0
    assert x["finding"]["locator_inside_cataloged_page_span"] is True
    span=x["finding"]["page_span"]; cite=x["finding"]["cited_locator"]
    assert span["volume"]==cite["volume"]==4
    assert span["first_print_page"] <= cite["first_page"] <= cite["last_page"] <= span["last_print_page"]
    assert x["finding"]["page_image_inspected"] is False
    assert x["finding"]["exact_edition_identified"] is False
    assert x["finding"]["source_id"]=="671" and x["finding"]["source_id_mapped"] is False
    assert x["action"]["live_rows_changed"] is False and x["action"]["published"] is False
    assert x["action"]["ui_validated"] is False and x["action"]["holds_cleared"]==0
    assert len(x["unresolved_holds"])==8
def main():
    x=json.loads(P.read_text(encoding="utf-8"));check(x)
    muts=[
      lambda y:y["finding"]["page_span"].update(last_print_page=1987),
      lambda y:y["finding"].update(page_image_inspected=True),
      lambda y:y["finding"].update(source_id_mapped=True),
      lambda y:y["action"].update(holds_cleared=1),
      lambda y:y["action"].update(published=True),
    ]
    n=0
    for m in muts:
      y=copy.deepcopy(x);m(y)
      try:check(y)
      except AssertionError:n+=1
    assert n==5,f"rejected {n}/5"
    print("PASS: Q06 catalog page-span boundary validated; five unsafe mutations rejected")
if __name__=="__main__":main()
