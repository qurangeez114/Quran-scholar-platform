#!/usr/bin/env python3
"""Validate bounded Q04N attribution, poem variant, translation absence, and protected status."""
import copy,json,sys
from pathlib import Path

def check(d):
    assert d["checkpoint_id"]=="qurtubi-108-q04n-ibn-ishaq-labid-attribution-variant-2026-12-04"
    assert d["target"]["claim_id"]=="108-Q04N"
    assert d["baseline"]["source_level_claims"]==74 and d["baseline"]["active_holds"]==48
    assert d["baseline"]["cleared_holds"]==0 and d["baseline"]["chapter_complete"] is False
    assert d["baseline"]["qurtubi_active_holds"]==8 and d["baseline"]["qurtubi_holds_resolved"]==0
    a={x["id"]:x for x in d["source_anchors"]}
    ar=a["live_qurtubi_ar_13239"];en=a["live_qurtubi_en_38030"]
    assert ar["source_url"]==en["source_url"]=="671"
    assert ar["md5"]=="d813e9174d86a6f60a76cb2d88d67a0c"
    assert en["md5"]=="a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert "وقال ابن إسحاق" in ar["exact_context"] and "وذكر بيت لبيد" in ar["exact_context"]
    assert "attributes the interpretation" in d["bounded_finding"]["interpretation"] and "Ibn Ishaq" in d["bounded_finding"]["interpretation"] and "Qurtubi" in d["bounded_finding"]["interpretation"]
    assert "فجعنا بفقده" in ar["exact_context"]
    assert "nested attribution" in d["bounded_finding"]["voice_boundary"] and "poet" in d["bounded_finding"]["voice_boundary"]
    assert "بيومه" in d["bounded_finding"]["variant_boundary"]
    assert "No isnad" in d["bounded_finding"]["route_boundary"]
    assert "first and second" in d["bounded_finding"]["preference_boundary"]
    assert "absent translation segment" in d["bounded_finding"]["english_fidelity"]
    assert d["live_read_only"]["writes"]==0
    assert d["status"]=={"staged":True,"independently_reviewed":False,"human_approved":False,"published":False,"ui_validated":False,"live_database_changed":False,"sql_executed":False,"holds_cleared":False,"deployed":False}
    assert len(d["unresolved_holds"])==6 and d["validation"]["unsafe_mutations_rejected"]==12
def main():
    d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"));check(d)
    mutations=[
      lambda x:x["baseline"].update(active_holds=47),
      lambda x:x["baseline"].update(cleared_holds=1),
      lambda x:x["status"].update(published=True),
      lambda x:x["status"].update(independently_reviewed=True),
      lambda x:x["bounded_finding"].update(interpretation="Qurtubi's own preference"),
      lambda x:x["bounded_finding"].update(voice_boundary="Labid is Ibn Ishaq"),
      lambda x:x["bounded_finding"].update(variant_boundary="normalize and replace"),
      lambda x:x["bounded_finding"].update(route_boundary="authenticated isnad"),
      lambda x:x["bounded_finding"].update(preference_boundary="Q04N formally refuted"),
      lambda x:x["bounded_finding"].update(english_fidelity="mistranslation"),
      lambda x:x["live_read_only"].update(writes=1),
      lambda x:x["source_anchors"][0].update(md5="changed")]
    for m in mutations:
      bad=copy.deepcopy(d);m(bad)
      try:check(bad)
      except (AssertionError,KeyError):continue
      raise AssertionError("unsafe scholarly/status mutation accepted")
    print("PASS: Q04N Ibn Ishaq/Labid voice layers, quoted-wording variant, no-isnad and absent-English boundaries; 48 holds preserved; 12 unsafe mutations rejected.")
if __name__=="__main__":main()
