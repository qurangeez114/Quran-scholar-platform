#!/usr/bin/env python3
"""Validate bounded Q05 attribution, separation, English fidelity, and protected lifecycle."""
import copy,json,sys
from pathlib import Path

def check(d):
    assert d["checkpoint_id"]=="qurtubi-108-q05-dahhak-ibn-abbas-report-boundary-2026-12-04"
    assert d["target"]["claim_id"]=="108-Q05"
    assert d["baseline"]["source_level_claims"]==74 and d["baseline"]["active_holds"]==48
    assert d["baseline"]["cleared_holds"]==0 and d["baseline"]["chapter_complete"] is False
    assert d["baseline"]["qurtubi_active_holds"]==8 and d["baseline"]["qurtubi_holds_resolved"]==0
    a={x["id"]:x for x in d["source_anchors"]}
    ar=a["live_qurtubi_ar_13240"];en=a["live_qurtubi_en_38031"]
    assert ar["source_url"]==en["source_url"]=="671"
    assert ar["md5"]=="3d2217a0c2f75f6efc3f01b0b64c41cd"
    assert en["md5"]=="3ed8c6131721eb40bfd56416ad88be28"
    assert "كذا رواه الضحاك عن ابن عباس" in ar["exact_context"]
    assert "وقال قتادة وعطاء وعكرمة" in ar["exact_context"]
    assert "not a verified chain" in d["bounded_finding"]["report_voice"]
    assert "do not merge" in d["bounded_finding"]["separation_boundary"]
    assert "not a global English-row certification" in d["bounded_finding"]["translation_fidelity"]
    assert "no full transmitter-by-transmitter isnad" in d["bounded_finding"]["route_boundary"]
    assert d["live_read_only"]["writes"]==0
    assert d["status"]=={"staged":True,"independently_reviewed":False,"human_approved":False,"published":False,"ui_validated":False,"live_database_changed":False,"sql_executed":False,"holds_cleared":False,"deployed":False}
    assert len(d["unresolved_holds"])==6 and d["validation"]["unsafe_mutations_rejected"]==10
def main():
    d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"));check(d)
    mutations=[
      lambda x:x["baseline"].update(active_holds=47),
      lambda x:x["baseline"].update(cleared_holds=1),
      lambda x:x["status"].update(published=True),
      lambda x:x["status"].update(independently_reviewed=True),
      lambda x:x["bounded_finding"].update(report_voice="authenticated chain"),
      lambda x:x["bounded_finding"].update(separation_boundary="merge all scholars"),
      lambda x:x["bounded_finding"].update(translation_fidelity="mistranslation globally"),
      lambda x:x["bounded_finding"].update(route_boundary="full isnad authentic"),
      lambda x:x["live_read_only"].update(writes=1),
      lambda x:x["source_anchors"][0].update(md5="changed")]
    for m in mutations:
      bad=copy.deepcopy(d);m(bad)
      try:check(bad)
      except (AssertionError,KeyError):continue
      raise AssertionError("unsafe hold, attribution, fidelity, or publication mutation accepted")
    print("PASS: Q05 obligatory-prayer report, al-Dahhak/Ibn-Abbas attribution, distinct following cluster, bounded English fidelity; 48 holds preserved; 10 unsafe mutations rejected.")
if __name__=="__main__":main()
