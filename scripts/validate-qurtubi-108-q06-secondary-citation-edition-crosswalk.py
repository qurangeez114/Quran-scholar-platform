#!/usr/bin/env python3
"""Guard Q06 catalog/citation crosswalk against unsafe edition or hold promotion."""
import copy,json
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q06-secondary-citation-edition-crosswalk-2026-12-04.json"
def check(d):
 assert d["target"]["claim_id"]=="108-Q06"
 assert d["finding"]["secondary_footnote_edition"].startswith("IDENTIFIED at bibliographic level")
 assert d["finding"]["page_crosswalk"].startswith("UNRESOLVED")
 assert d["finding"]["live_source_mapping"].startswith("UNRESOLVED")
 assert d["preflight"]["claims"]==74 and d["preflight"]["holds"]==48 and d["preflight"]["cleared"]==0
 assert d["baseline"]["holds_cleared"]==0 and len(d["unresolved_holds"])==8
 assert d["preflight"]["live"]["source_url"]=="671"
 assert d["action"]["live_rows_changed"] is False and d["action"]["sql_executed"] is False
 assert d["action"]["published"] is False and d["action"]["deployed"] is False
def main():
 d=json.loads(P.read_text(encoding="utf-8"));check(d)
 cases=[]
 x=copy.deepcopy(d);x["finding"]["live_source_mapping"]="IDENTIFIED"
 cases.append(x)
 x=copy.deepcopy(d);x["finding"]["page_crosswalk"]="EQUIVALENT pagination"
 cases.append(x)
 x=copy.deepcopy(d);x["baseline"]["holds_cleared"]=1
 cases.append(x)
 x=copy.deepcopy(d);x["action"]["live_rows_changed"]=True
 cases.append(x)
 x=copy.deepcopy(d);x["preflight"]["live"]["source_url"]="https://example.invalid"
 cases.append(x)
 rejected=0
 for x in cases:
  try:check(x)
  except AssertionError:rejected+=1
 assert rejected==len(cases),f"rejected {rejected}/{len(cases)} unsafe mutations"
 print(f"PASS: crosswalk validated; {rejected} unsafe mutations rejected")
if __name__=="__main__":main()
