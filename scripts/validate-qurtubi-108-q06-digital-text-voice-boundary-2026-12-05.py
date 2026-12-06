#!/usr/bin/env python3
"""Validate Q06 digital-text voice boundary while retaining print-page hold."""
import copy, json, sys
from pathlib import Path
P = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-digital-text-voice-boundary-2026-12-05.json"
def check(x):
    assert x["target"]["claim_id"] == "108-Q06"
    assert x["preflight"]["matrix"]["claims"] == 74
    assert x["preflight"]["matrix"]["active_holds"] == 48
    assert x["preflight"]["matrix"]["cleared_holds"] == 0
    assert x["preflight"]["live"]["source_id"] == "671"
    assert x["preflight"]["live"]["qurtubi_verse2_ar"]["md5"] == "3d2217a0c2f75f6efc3f01b0b64c41cd"
    assert x["preflight"]["live"]["qurtubi_verse2_en"]["md5"] == "3ed8c6131721eb40bfd56416ad88be28"
    assert "inside Ibn al-Arabi's explicit report boundary" in x["finding"]["text_witness_confirms"]
    assert x["finding"]["source_id_mapped"] is False
    assert x["finding"]["physical_page_image_inspected"] is False
    assert "unresolved" in x["finding"]["q06_hold"]
    assert x["action"]["live_rows_changed"] is False
    assert x["action"]["holds_cleared"] == 0 and x["action"]["published"] is False
    assert x["action"]["ui_validated"] is False
    assert len(x["unresolved_holds"]) == 8
def main():
    x=json.loads(P.read_text(encoding="utf-8")); check(x)
    muts=[
      lambda y:y["finding"].update(source_id_mapped=True),
      lambda y:y["finding"].update(physical_page_image_inspected=True),
      lambda y:y["preflight"]["matrix"].update(cleared_holds=1),
      lambda y:y["action"].update(live_rows_changed=True),
      lambda y:y["action"].update(published=True),
    ]
    n=0
    for m in muts:
      y=copy.deepcopy(x);m(y)
      try:check(y)
      except AssertionError:n+=1
    assert n==5,f"rejected {n}/5"
    print("PASS: Q06 digital-text voice boundary validated; 5 unsafe mutations rejected")
if __name__=="__main__":main()
