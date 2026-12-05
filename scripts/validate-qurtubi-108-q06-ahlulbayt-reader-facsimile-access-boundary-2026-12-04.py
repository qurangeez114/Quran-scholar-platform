#!/usr/bin/env python3
"""Validate Q06 facsimile access limits and preserve the unresolved page hold."""
import copy,json,sys
from pathlib import Path
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-ahlulbayt-reader-facsimile-access-boundary-2026-12-04.json"
def check(x):
 assert x["target"]["claim_id"]=="108-Q06"
 assert x["preflight"]["matrix"]["claims"]==74 and x["preflight"]["matrix"]["active_holds"]==48 and x["preflight"]["matrix"]["cleared_holds"]==0
 assert x["finding"]["text_witness_accessible"] is True
 assert x["finding"]["facsimile_image_inspected"] is False
 assert x["finding"]["print_edition_page_confirmed"] is False
 assert x["finding"]["source_id"]=="671" and x["finding"]["source_id_mapped"] is False
 assert "remains held" in x["finding"]["hold_state"]
 assert x["action"]["live_rows_changed"] is False and x["action"]["holds_cleared"]==0
 assert x["action"]["published"] is False and x["action"]["ui_validated"] is False
 assert len(x["unresolved_holds"])==8
def main():
 x=json.loads(P.read_text(encoding="utf-8"));check(x)
 mutations=[
  lambda y:y["finding"].update(facsimile_image_inspected=True),
  lambda y:y["finding"].update(print_edition_page_confirmed=True),
  lambda y:y["finding"].update(source_id_mapped=True),
  lambda y:y["preflight"]["matrix"].update(cleared_holds=1),
  lambda y:y["action"].update(published=True)
 ]
 n=0
 for m in mutations:
  y=copy.deepcopy(x);m(y)
  try:check(y)
  except AssertionError:n+=1
 assert n==5,f"rejected {n}/5"
 print("PASS: Q06 facsimile-access boundary validated; five unsafe mutations rejected")
if __name__=="__main__":main()
