#!/usr/bin/env python3
"""Guard the staged Q06 scan-access and pagination boundary."""
from copy import deepcopy
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/"data/tafsir/staging/qurtubi-108-q06-alternate-scan-viewer-access-boundary-2026-12-04.json"
H={f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1,9)}
def validate(d):
    assert d["target"]["claim_id"]=="108-Q06"
    assert d["preflight"]["matrix"]["claims"]==74
    assert d["preflight"]["matrix"]["holds"]==48
    assert d["preflight"]["matrix"]["cleared"]==0
    assert d["baseline"]["active_holds"]==48
    assert d["finding"]["voice"].startswith("UNRESOLVED")
    assert d["finding"]["source_url"].startswith("671 remains")
    assert "not a printed-page crosswalk" in d["finding"]["pagination"]
    assert set(d["unresolved_holds"])==H
    a=d["action"]
    assert a["staged_only"] is True and a["live_rows_changed"] is False
    assert a["sql_executed"] is False and a["holds_cleared"]==0
    assert a["published"] is False and a["ui_validated"] is False and a["deployed"] is False
def main():
    d=json.loads(FILE.read_text(encoding="utf-8")); validate(d)
    mutations=(
      lambda x:x["finding"].update(voice="RESOLVED"),
      lambda x:x["preflight"]["matrix"].update(cleared=1),
      lambda x:x["unresolved_holds"].pop(),
      lambda x:x["action"].update(live_rows_changed=True),
      lambda x:x["action"].update(sql_executed=True),
      lambda x:x["action"].update(published=True))
    for mutate in mutations:
      v=deepcopy(d); mutate(v)
      try: validate(v)
      except (AssertionError,KeyError): continue
      raise AssertionError("unsafe state accepted")
    print(f"PASS: Q06 scan-access checkpoint valid; rejected {len(mutations)} unsafe mutations")
if __name__=="__main__": main()
