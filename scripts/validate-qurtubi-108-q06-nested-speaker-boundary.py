#!/usr/bin/env python3
"""Guard the source-level Qurtubi Q06 speaker-boundary checkpoint."""
import copy,json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-nested-speaker-boundary-2026-12-04.json"
def check(d):
 assert d["target"]["claim_id"]=="108-Q06"
 assert d["finding"]["voice_boundary_in_live_arabic"].startswith("SOURCE-TEXT CLEAR")
 assert d["finding"]["status"].startswith("staged_for_independent")
 assert d["finding"]["reporter_vs_originator"].startswith("Malik is the authority reported by Ibn al-Arabi")
 assert d["preflight"]["claims"]==74 and d["preflight"]["active_holds"]==48 and d["preflight"]["cleared_holds"]==0
 assert d["baseline"]["active_holds"]==48 and d["baseline"]["holds_cleared"]==0
 assert d["preflight"]["live"]["legacy_source_url"]=="671"
 assert d["action"]["live_rows_changed"] is False and d["action"]["sql_executed"] is False
 assert d["action"]["holds_cleared"]==0 and d["action"]["published"] is False and d["action"]["deployed"] is False
 assert len(d["unresolved_holds"])==8
def main():
 d=json.loads(P.read_text(encoding="utf-8"));check(d)
 cases=[]
 x=copy.deepcopy(d);x["finding"]["voice_boundary_in_live_arabic"]="UNRESOLVED";cases.append(x)
 x=copy.deepcopy(d);x["finding"]["reporter_vs_originator"]="Malik is the first-person speaker";cases.append(x)
 x=copy.deepcopy(d);x["baseline"]["holds_cleared"]=1;cases.append(x)
 x=copy.deepcopy(d);x["action"]["published"]=True;cases.append(x)
 x=copy.deepcopy(d);x["preflight"]["live"]["legacy_source_url"]="https://example.invalid";cases.append(x)
 rejected=0
 for x in cases:
  try:check(x)
  except AssertionError:rejected+=1
 assert rejected==len(cases),f"rejected {rejected}/{len(cases)} unsafe mutations"
 print(f"PASS: checkpoint validated; {rejected} unsafe mutations rejected")
if __name__=="__main__":main()
