#!/usr/bin/env python3
"""Validate Q06 PDF title-page probe and keep its edition status unresolved."""
from copy import deepcopy
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/"data/tafsir/staging/qurtubi-108-q06-pdf-titlepage-metadata-probe-2026-12-04.json"
H={f"108-QURTUBI-SCHOLAR-H{i:02d}" for i in range(1,9)}
def validate(d):
    assert d["target"]["claim_id"]=="108-Q06"
    assert d["preflight"]["matrix"]["claims"]==74
    assert d["preflight"]["matrix"]["holds"]==48
    assert d["preflight"]["matrix"]["cleared"]==0
    assert d["finding"]["edition_identity"].startswith("UNVERIFIED")
    assert d["finding"]["q06_voice"].startswith("UNRESOLVED")
    assert d["finding"]["source_url"].startswith("671 remains")
    assert set(d["unresolved_holds"])==H
    a=d["action"]
    assert a["live_rows_changed"] is False and a["sql_executed"] is False
    assert a["holds_cleared"]==0 and a["published"] is False
    assert a["ui_validated"] is False and a["deployed"] is False
def main():
    d=json.loads(FILE.read_text(encoding="utf-8")); validate(d)
    mutations=(lambda x:x["finding"].update(edition_identity="VERIFIED"),
      lambda x:x["finding"].update(q06_voice="RESOLVED"),
      lambda x:x["preflight"]["matrix"].update(cleared=1),
      lambda x:x["unresolved_holds"].pop(),
      lambda x:x["action"].update(live_rows_changed=True),
      lambda x:x["action"].update(published=True))
    for f in mutations:
      v=deepcopy(d);f(v)
      try:validate(v)
      except (AssertionError,KeyError):continue
      raise AssertionError("unsafe mutation accepted")
    print(f"PASS: Q06 metadata probe valid; rejected {len(mutations)} unsafe mutations")
if __name__=="__main__":main()
