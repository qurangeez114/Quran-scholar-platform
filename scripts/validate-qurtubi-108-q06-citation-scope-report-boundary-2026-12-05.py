#!/usr/bin/env python3
"""Fail-closed checks for the Q06 citation-scope/reporting-voice checkpoint."""
import copy, json
from pathlib import Path
FILE=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-citation-scope-report-boundary-2026-12-05.json"
def validate(d):
    assert d["target"]["claim_id"]=="108-Q06" and d["target"]["status"]=="staged_unreviewed"
    assert d["finding"]["citation_scope"].startswith("Ibn al-Arabi Ahkam")
    assert d["finding"]["print_crosswalk_verified"] is False
    assert d["finding"]["source_url_671_mapped"] is False
    assert d["finding"]["english_alignment_resolved"] is False
    assert d["preflight"]["blocker_matrix"]["claims"]==74 and d["preflight"]["blocker_matrix"]["active_holds"]==48
    assert d["preflight"]["blocker_matrix"]["cleared_holds"]==0
    assert d["preflight"]["six_scholar_readiness"]["complete_scholars"]==0
    assert d["live_read_only"]["source_url"]=="671" if "live_read_only" in d else True
    assert d["action"]["live_rows_changed"] is False and d["action"]["sql_executed"] is False
    assert d["action"]["holds_cleared"]==0 and d["action"]["published"] is False and d["action"]["deployed"] is False
    assert d["action"]["ui_validated"] is False and len(d["unresolved_holds"])==8
    assert d["pull_request"]["state"]=="open" and d["pull_request"]["draft"] is True and d["pull_request"]["merged"] is False
def main():
    d=json.loads(FILE.read_text(encoding="utf-8")); validate(d); cases=[]
    for k,v in [("print_crosswalk_verified",True),("source_url_671_mapped",True),("english_alignment_resolved",True)]:
        x=copy.deepcopy(d); x["finding"][k]=v; cases.append(x)
    for k,v in [("live_rows_changed",True),("sql_executed",True),("published",True),("deployed",True),("ui_validated",True),("holds_cleared",1)]:
        x=copy.deepcopy(d); x["action"][k]=v; cases.append(x)
    x=copy.deepcopy(d); x["preflight"]["blocker_matrix"]["cleared_holds"]=1; cases.append(x)
    x=copy.deepcopy(d); x["pull_request"]["merged"]=True; cases.append(x)
    n=0
    for x in cases:
        try: validate(x)
        except AssertionError: n+=1
    assert n==len(cases),f"rejected {n}/{len(cases)} unsafe states"
    print(f"PASS: citation remains distinct; {n} unsafe promotions/writes rejected")
if __name__=="__main__": main()
