#!/usr/bin/env python3
"""Fail-closed checks for the staged, provisional Rafed pagination candidate."""
import copy, json
from pathlib import Path

FILE=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-2-rafed-page-crosswalk-candidate-2026-12-05.json"

def validate(d):
    assert d["target"]["claim_id"]=="108-Q06" and d["target"]["status"]=="staged_unreviewed"
    assert d["preflight"]["blocker_matrix"]["claims"]==74
    assert d["preflight"]["blocker_matrix"]["active_holds"]==48 and d["preflight"]["blocker_matrix"]["cleared_holds"]==0
    assert d["preflight"]["six_scholar_readiness"]["complete_scholars"]==0
    assert d["preflight"]["six_scholar_readiness"]["qurtubi_holds"]==8
    assert d["preflight"]["live_read_only"]["ar"]["source_url"]=="671"
    assert d["preflight"]["live_read_only"]["en"]["source_url"]=="671"
    assert d["finding"]["status"].startswith("CANDIDATE_ONLY")
    assert d["finding"]["source_url_671_mapped"] is False and d["finding"]["page_image_inspected"] is False
    assert d["action"]["live_rows_changed"] is False and d["action"]["sql_executed"] is False
    assert d["action"]["holds_cleared"]==0 and d["action"]["published"] is False and d["action"]["deployed"] is False
    assert len(d["unresolved_holds"])==8
    assert d["pull_request"]["state"]=="open" and d["pull_request"]["draft"] is True and d["pull_request"]["merged"] is False

def main():
    d=json.loads(FILE.read_text(encoding="utf-8")); validate(d)
    cases=[]
    for key,val in [("source_url_671_mapped",True),("page_image_inspected",True)]:
        x=copy.deepcopy(d); x["finding"][key]=val; cases.append(x)
    for key,val in [("live_rows_changed",True),("sql_executed",True),("published",True),("deployed",True),("holds_cleared",1)]:
        x=copy.deepcopy(d); x["action"][key]=val; cases.append(x)
    x=copy.deepcopy(d); x["preflight"]["blocker_matrix"]["cleared_holds"]=1; cases.append(x)
    x=copy.deepcopy(d); x["pull_request"]["merged"]=True; cases.append(x)
    rejected=0
    for x in cases:
        try: validate(x)
        except AssertionError: rejected+=1
    assert rejected==len(cases),f"rejected {rejected}/{len(cases)} unsafe mutations"
    print(f"PASS: page crosswalk remains provisional; {rejected} unsafe promotions/writes rejected")

if __name__=="__main__": main()
