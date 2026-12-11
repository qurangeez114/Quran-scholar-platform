#!/usr/bin/env python3
"""Validate bounded Q04M attribution, ordinal, translation, and protected status."""
import copy,json,sys
from pathlib import Path

def check(d):
    assert d["checkpoint_id"]=="qurtubi-108-q04m-anonymous-fifteenth-view-boundary-2026-12-03"
    assert d["target"]["claim_id"]=="108-Q04M"
    assert d["baseline"]["source_level_claims"]==74 and d["baseline"]["active_holds"]==48
    assert d["baseline"]["cleared_holds"]==0 and d["baseline"]["chapter_complete"] is False
    assert d["baseline"]["qurtubi_active_holds"]==8 and d["baseline"]["qurtubi_holds_resolved"]==0
    a={x["id"]:x for x in d["source_anchors"]}
    ar=a["live_qurtubi_ar_13239"]; en=a["live_qurtubi_en_38030"]
    assert ar["source_url"]==en["source_url"]=="671"
    assert ar["md5"]=="d813e9174d86a6f60a76cb2d88d67a0c"
    assert en["md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert "وقيل : الصلوات الخمس" in ar["exact_context"]
    assert "وهما الرابع عشر والخامس عشر" in ar["exact_context"]
    assert "وقال ابن إسحاق" in ar["exact_context"]
    assert "anonymous wa-qila" in d["bounded_finding"]["attribution"]
    assert "not the fifteenth" in d["bounded_finding"]["authorial_voice"]
    assert "no oral transmission chain" in d["bounded_finding"]["route_boundary"]
    assert "no mistranslation is established" in d["bounded_finding"]["english_fidelity"]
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
      lambda x:x["bounded_finding"].update(attribution="Ibn Ishaq"),
      lambda x:x["bounded_finding"].update(authorial_voice="Q04M is Qurtubi's preference"),
      lambda x:x["bounded_finding"].update(route_boundary="authenticated isnad"),
      lambda x:x["bounded_finding"].update(english_fidelity="mistranslation"),
      lambda x:x["live_read_only"].update(writes=1),
      lambda x:x["source_anchors"][0].update(md5="changed")]
    for m in mutations:
      bad=copy.deepcopy(d);m(bad)
      try:check(bad)
      except (AssertionError,KeyError):continue
      raise AssertionError("unsafe hold, voice, attribution, fidelity, or publication mutation accepted")
    print("PASS: Q04M anonymous attribution, fifteenth ordinal, separate Ibn Ishaq voice, no-chain and English-absence boundaries; all 48 holds preserved; 10 unsafe mutations rejected.")
if __name__=="__main__":main()
