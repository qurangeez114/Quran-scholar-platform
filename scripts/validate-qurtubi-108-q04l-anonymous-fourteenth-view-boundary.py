#!/usr/bin/env python3
"""Validate the bounded Q04L source/voice/absence checkpoint and protected status."""
import copy, json, sys
from pathlib import Path

def check(d):
    assert d["checkpoint_id"] == "qurtubi-108-q04l-anonymous-fourteenth-view-boundary-2026-12-03"
    assert d["target"]["claim_id"] == "108-Q04L"
    assert d["baseline"]["source_level_claims"] == 74
    assert d["baseline"]["active_holds"] == 48
    assert d["baseline"]["cleared_holds"] == 0
    assert d["baseline"]["chapter_complete"] is False
    assert d["baseline"]["qurtubi_active_holds"] == 8
    anchors={x["id"]:x for x in d["source_anchors"]}
    ar=anchors["live_qurtubi_ar_13239"]
    en=anchors["live_qurtubi_en_38030"]
    assert ar["source_url"] == en["source_url"] == "671"
    assert ar["md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
    assert en["md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert "وقيل : الفقه في الدين" in ar["exact_context"]
    assert "وهما الرابع عشر والخامس عشر" in ar["exact_context"]
    assert "وقال ابن إسحاق" in ar["exact_context"]
    assert "anonymous wa-qila" in d["bounded_finding"]["attribution"]
    assert "not Q04L" in d["bounded_finding"]["authorial_voice"]
    assert "No oral transmission chain" in d["bounded_finding"]["route_boundary"]
    assert "absent source segment" in d["bounded_finding"]["english_fidelity"]
    assert "omission cause remains unknown" in d["bounded_finding"]["english_fidelity"]
    assert d["live_read_only"]["writes"] == 0
    assert d["status"] == {"staged":True,"independently_reviewed":False,"human_approved":False,"published":False,"ui_validated":False,"live_database_changed":False,"sql_executed":False,"holds_cleared":False,"deployed":False}
    assert len(d["unresolved_holds"]) == 6
    assert d["validation"]["unsafe_mutations_rejected"] == 10

def main():
    original=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    check(original)
    mutations=[
        lambda x:x["baseline"].update(active_holds=47),
        lambda x:x["baseline"].update(cleared_holds=1),
        lambda x:x["status"].update(published=True),
        lambda x:x["status"].update(independently_reviewed=True),
        lambda x:x["bounded_finding"].update(attribution="Ibn Ishaq"),
        lambda x:x["bounded_finding"].update(authorial_voice="Q04L is Qurtubi's preference"),
        lambda x:x["bounded_finding"].update(route_boundary="authenticated isnad"),
        lambda x:x["bounded_finding"].update(english_fidelity="mistranslation"),
        lambda x:x["live_read_only"].update(writes=1),
        lambda x:x["source_anchors"][0].update(md5="altered")
    ]
    for mutate in mutations:
        bad=copy.deepcopy(original); mutate(bad)
        try: check(bad)
        except (AssertionError,KeyError): continue
        raise AssertionError("unsafe scholarly/status mutation accepted")
    print("PASS: Q04L anonymous attribution, 14/15 pairing, separate Ibn Ishaq voice, no-route and English-absence boundaries; all 48 holds preserved; 10 unsafe mutations rejected.")

if __name__=="__main__": main()
