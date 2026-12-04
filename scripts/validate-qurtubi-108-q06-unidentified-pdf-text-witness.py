#!/usr/bin/env python3
"""Guard the unidentified Q06 PDF witness against false edition resolution."""
from copy import deepcopy
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/"data/tafsir/staging/qurtubi-108-q06-unidentified-pdf-text-witness-2026-12-04.json"
HOLDS={f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1,9)}
def validate(d):
    assert d["target"]["claim_id"]=="108-Q06"
    assert d["preflight"]["matrix"]["claims"]==74
    assert d["preflight"]["matrix"]["active_holds"]==48
    assert d["preflight"]["matrix"]["holds_cleared"]==0
    assert d["baseline"]["qurtubi_active_holds"]==8
    assert set(d["unresolved_holds"])==HOLDS
    assert d["finding"]["voice"].startswith("UNRESOLVED")
    assert "not a printed-page locator" in d["finding"]["locator"]
    assert d["finding"]["source_url"].startswith("671 remains")
    assert d["preflight"]["live_read_only"]["qurtubi108_2_ar_md5"]=="3d2217a0c2f75f6efc3f01b0b64c41cd"
    assert d["preflight"]["live_read_only"]["qurtubi108_2_en_md5"]=="3ed8c6131721eb40bfd56416ad88be28"
    a=d["action"]
    assert a["live_rows_changed"] is False and a["sql_executed"] is False
    assert a["holds_cleared"]==0 and a["published"] is False
    assert a["ui_validated"] is False and a["deployed"] is False
def main():
    d=json.loads(FILE.read_text(encoding="utf-8")); validate(d)
    mutations=(
      lambda x:x["finding"].update(voice="RESOLVED"),
      lambda x:x["preflight"]["matrix"].update(holds_cleared=1),
      lambda x:x["unresolved_holds"].pop(),
      lambda x:x["finding"].update(locator="verified printed page"),
      lambda x:x["action"].update(live_rows_changed=True),
      lambda x:x["action"].update(published=True))
    for mutate in mutations:
      v=deepcopy(d); mutate(v)
      try: validate(v)
      except (AssertionError,KeyError): continue
      raise AssertionError("unsafe mutation accepted")
    print(f"PASS: unidentified witness checkpoint valid; rejected {len(mutations)} unsafe mutations")
if __name__=="__main__": main()
