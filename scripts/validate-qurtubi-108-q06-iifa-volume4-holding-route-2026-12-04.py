#!/usr/bin/env python3
"""Guard Q06 library holding metadata from being misreported as page evidence."""
import copy,json,sys
from pathlib import Path
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-iifa-volume4-holding-route-2026-12-04.json"
def check(x):
 assert x["target"]["claim_id"]=="108-Q06"
 assert x["preflight"]["matrix"]["claims"]==74 and x["preflight"]["matrix"]["active_holds"]==48
 assert x["preflight"]["matrix"]["cleared_holds"]==0
 assert x["finding"]["retrieval_lead_found"] is True
 assert x["finding"]["physical_copy_inspected"] is False and x["finding"]["facsimile_inspected"] is False
 assert x["finding"]["exact_cited_edition_verified"] is False
 assert x["finding"]["source_id"]=="671" and x["finding"]["source_id_mapped"] is False
 assert "remains held" in x["finding"]["hold_state"]
 assert x["action"]["live_rows_changed"] is False and x["action"]["holds_cleared"]==0
 assert x["action"]["published"] is False and x["action"]["ui_validated"] is False
 assert len(x["unresolved_holds"])==8
def main():
 x=json.loads(P.read_text(encoding="utf-8"));check(x)
 mutations=[
  lambda y:y["finding"].update(physical_copy_inspected=True),
  lambda y:y["finding"].update(facsimile_inspected=True),
  lambda y:y["finding"].update(exact_cited_edition_verified=True),
  lambda y:y["finding"].update(source_id_mapped=True),
  lambda y:y["preflight"]["matrix"].update(cleared_holds=1),
 ]
 n=0
 for m in mutations:
  y=copy.deepcopy(x);m(y)
  try:check(y)
  except AssertionError:n+=1
 assert n==5,f"rejected {n}/5"
 print("PASS: Q06 catalog retrieval lead validated; five unsafe evidence/clearance mutations rejected")
if __name__=="__main__":main()
