#!/usr/bin/env python3
"""Validate bounded Q04K attribution and stored-English coverage status."""
import copy, json, sys
from pathlib import Path

def check(d):
    assert d["checkpoint_id"] == "qurtubi-108-q04k-hilal-attribution-and-english-absence-2026-12-03"
    assert d["target"]["claim_id"] == "108-Q04K"
    assert d["baseline"]["source_level_claims"] == 74
    assert d["baseline"]["active_holds"] == 48
    assert d["baseline"]["cleared_holds"] == 0
    assert d["baseline"]["chapter_complete"] is False
    a={x["id"]:x for x in d["source_anchors"]}
    ar=a["live_qurtubi_ar_13239"]
    en=a["live_qurtubi_en_38030"]
    assert ar["source_url"] == en["source_url"] == "671"
    assert ar["md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
    assert en["md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert "قال هلال بن يساف" in ar["exact_context"]
    assert "الثالث عشر" in ar["exact_context"]
    assert "no transmission chain" in ar["voice_boundary"]
    assert "vol.20" in a["islamweb_qurtubi_volume20"]["locator"]
    assert "authenticate a transmission chain" in d["bounded_finding"]["voice_limit"]
    assert "not a demonstrated mistranslation" in d["bounded_finding"]["english_fidelity"]
    assert "omission cause remains unknown" in d["bounded_finding"]["english_fidelity"]
    assert d["live_read_only"]["writes"] == 0
    assert d["status"] == {"staged":True,"independently_reviewed":False,"human_approved":False,"published":False,"ui_validated":False,"live_database_changed":False,"sql_executed":False,"holds_cleared":False,"deployed":False}
    assert len(d["unresolved_holds"]) == 6

def main():
    d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    check(d)
    mutations=[
       lambda x:x["baseline"].update(active_holds=47),
       lambda x:x["status"].update(published=True),
       lambda x:x["status"].update(independently_reviewed=True),
       lambda x:x["bounded_finding"].update(voice_limit="authenticated route"),
       lambda x:x["bounded_finding"].update(english_fidelity="mistranslated"),
       lambda x:x["live_read_only"].update(writes=1),
       lambda x:x["source_anchors"][0].update(md5="changed"),
    ]
    for m in mutations:
        bad=copy.deepcopy(d);m(bad)
        try: check(bad)
        except (AssertionError,KeyError): continue
        raise AssertionError("unsafe hold, attribution, or status mutation accepted")
    print("PASS: Q04K named attribution, no-chain boundary, absent English segment, live fingerprints, and 48-hold/nonpublication controls")

if __name__=="__main__": main()
