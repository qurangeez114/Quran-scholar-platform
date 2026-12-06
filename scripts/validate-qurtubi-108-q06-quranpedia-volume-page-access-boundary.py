#!/usr/bin/env python3
"""Guard Q06 Quranpedia page-access and pagination boundary."""
import copy,json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-quranpedia-volume-page-access-boundary-2026-12-04.json"
def check(d):
 assert d["target"]["claim_id"]=="108-Q06"
 assert d["finding"]["pagination"].startswith("4/1987–1988")
 assert d["finding"]["hold_state"].startswith("Q06 remains held")
 assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48 and d["preflight"]["holds_cleared"]==0
 assert d["preflight"]["live"]["source_url"]=="671"
 assert len(d["unresolved_holds"])==8
 assert d["action"]["live_rows_changed"] is False and d["action"]["published"] is False
def main():
 d=json.loads(P.read_text(encoding="utf-8"));check(d)
 cases=[]
 for mutate in [
  lambda x:x["finding"].update(pagination="pages are equivalent"),
  lambda x:x["finding"].update(hold_state="Q06 cleared"),
  lambda x:x["preflight"].update(holds_cleared=1),
  lambda x:x["preflight"]["live"].update(source_url="https://example.invalid"),
  lambda x:x["action"].update(live_rows_changed=True)
 ]:
  x=copy.deepcopy(d);mutate(x);cases.append(x)
 rejected=0
 for x in cases:
  try:check(x)
  except AssertionError:rejected+=1
 assert rejected==5,f"rejected {rejected}/5"
 print("PASS: Q06 route boundary validated; 5 unsafe mutations rejected")
if __name__=="__main__":main()
