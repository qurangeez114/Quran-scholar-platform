#!/usr/bin/env python3
"""Fail-closed checks for one bounded nested-attribution fidelity check."""
import copy,json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-malik-report-nesting-translation-check-2026-12-05.json"
def validate(d):
 assert d["target"]["claim_id"]=="108-Q06" and d["target"]["status"]=="assistant_checked_independent_review_pending"
 assert d["finding"]["independent_review"]=="pending" and d["finding"]["source_url_671_mapped"] is False
 assert d["finding"]["translation_alignment"].startswith("checked segment preserves nested attribution")
 assert d["preflight"]["blocker_matrix"]["claims"]==74 and d["preflight"]["blocker_matrix"]["active_holds"]==48 and d["preflight"]["blocker_matrix"]["cleared_holds"]==0
 assert d["preflight"]["six_scholar_readiness"]["complete_scholars"]==0 and d["preflight"]["six_scholar_readiness"]["qurtubi_holds"]==8
 assert all(x["source_url"]=="671" for x in d["preflight"]["live_read_only"]["rows"])
 assert d["action"]["live_rows_changed"] is False and d["action"]["sql_executed"] is False and d["action"]["holds_cleared"]==0
 assert d["action"]["published"] is False and d["action"]["ui_validated"] is False and d["action"]["deployed"] is False
 assert len(d["unresolved_holds"])==8
def main():
 d=json.loads(FILE.read_text(encoding="utf-8"));validate(d);cases=[]
 for k,v in [("source_url_671_mapped",True),("independent_review","approved")]:
  x=copy.deepcopy(d);x["finding"][k]=v;cases.append(x)
 for k,v in [("live_rows_changed",True),("sql_executed",True),("published",True),("ui_validated",True),("deployed",True),("holds_cleared",1)]:
  x=copy.deepcopy(d);x["action"][k]=v;cases.append(x)
 x=copy.deepcopy(d);x["preflight"]["blocker_matrix"]["cleared_holds"]=1;cases.append(x)
 n=0
 for x in cases:
  try:validate(x)
  except AssertionError:n+=1
 assert n==len(cases),f"rejected {n}/{len(cases)} unsafe states"
 print(f"PASS: nested attribution check remains review-pending; {n} unsafe promotions/writes rejected")
if __name__=="__main__":main()
