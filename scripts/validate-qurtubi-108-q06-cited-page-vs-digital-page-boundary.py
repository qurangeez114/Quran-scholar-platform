#!/usr/bin/env python3
"""Guard edition-specific Qurtubi Q06 locators and unresolved status."""
from copy import deepcopy
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/tafsir/staging/qurtubi-108-q06-cited-page-vs-digital-page-boundary-2026-12-04.json"
H = {f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1, 9)}
def validate(d):
    assert d["target"]["claim_id"] == "108-Q06"
    assert d["preflight"]["blocker_matrix"]["claims"] == 74
    assert d["preflight"]["blocker_matrix"]["active_holds"] == 48
    assert d["preflight"]["blocker_matrix"]["cleared"] == 0
    assert d["baseline"]["qurtubi_active_holds"] == 8
    assert set(d["unresolved_holds"]) == H
    assert d["finding"]["voice_boundary"].startswith("UNRESOLVED")
    assert d["finding"]["source_url"].startswith("671 remains unmapped")
    assert "do not infer a conflict or equivalence" in d["finding"]["page_locator_boundary"]
    assert d["action"]["live_rows_changed"] is False
    assert d["action"]["sql_executed"] is False
    assert d["action"]["holds_cleared"] == 0
    assert d["action"]["published"] is False
    assert d["action"]["ui_validated"] is False
    assert d["action"]["deployed"] is False
def main():
    d=json.loads(FILE.read_text(encoding="utf-8")); validate(d)
    mutations=(
      lambda x:x["finding"].update(voice_boundary="RESOLVED"),
      lambda x:x["preflight"]["blocker_matrix"].update(cleared=1),
      lambda x:x["unresolved_holds"].pop(),
      lambda x:x["action"].update(live_rows_changed=True),
      lambda x:x["action"].update(sql_executed=True),
      lambda x:x["action"].update(published=True))
    for mutate in mutations:
      v=deepcopy(d); mutate(v)
      try: validate(v)
      except (AssertionError,KeyError): continue
      raise AssertionError("unsafe mutation accepted")
    print(f"PASS: locator checkpoint valid; rejected {len(mutations)} unsafe mutations")
if __name__=="__main__": main()
