#!/usr/bin/env python3
"""Validate Q06 volume-four facsimile access and pagination uncertainty."""
import copy,json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-volume4-facsimile-route-access-check-2026-12-04.json"
def check(d):
 assert d["target"]["claim_id"]=="108-Q06"
 assert d["finding"]["access_state"].startswith("Both")
 assert d["finding"]["edition_date_conflict"].startswith("Catalogs identify 2003/1424")
 assert d["finding"]["pagination"].startswith("The citation")
 assert d["finding"]["source_url_mapping"].startswith("671 remains")
 assert d["preflight"]["claims"]==74 and d["preflight"]["holds"]==48 and d["preflight"]["cleared"]==0
 assert d["baseline"]["holds_cleared"]==0 and len(d["unresolved_holds"])==8
 assert d["action"]["live_rows_changed"] is False and d["action"]["published"] is False
def main():
 d=json.loads(P.read_text(encoding="utf-8"));check(d)
 tests=[]
 for path,value in [
  (("finding","access_state"),"PAGE INSPECTED"),
  (("finding","edition_date_conflict"),"Date verified"),
  (("finding","pagination"),"Equivalent locator"),
  (("finding","source_url_mapping"),"671 mapped"),
  (("baseline","holds_cleared"),1)
 ]:
  x=copy.deepcopy(d);target=x
  for k in path[:-1]:target=target[k]
  target[path[-1]]=value;tests.append(x)
 rejected=0
 for x in tests:
  try:check(x)
  except AssertionError:rejected+=1
 assert rejected==len(tests),f"rejected {rejected}/{len(tests)} unsafe mutations"
 print(f"PASS: checkpoint validated; {rejected} unsafe mutations rejected")
if __name__=="__main__":main()
