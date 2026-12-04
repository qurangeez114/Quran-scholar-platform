#!/usr/bin/env python3
"""Validate the bounded Q04J wording and attribution checkpoint."""
import copy, json, sys
from pathlib import Path

def check(d):
    assert d["checkpoint_id"] == "qurtubi-108-q04j-thalabi-wording-attribution-boundary-2026-12-03"
    assert d["target"]["claim_id"] == "108-Q04J"
    assert d["baseline"]["source_level_claims"] == 74
    assert d["baseline"]["active_holds"] == 48
    assert d["baseline"]["cleared_holds"] == 0
    assert d["baseline"]["publication_ready_rows"] == 0
    assert d["baseline"]["chapter_complete"] is False
    anchors = {a["id"]: a for a in d["source_anchors"]}
    assert "printed p.310" in anchors["archive_visual_facsimile"]["locator"]
    assert "binary identity" in anchors["archive_visual_facsimile"]["source_type"]
    assert "lines 291-305" in anchors["scribetools_thalabi_ocr"]["locator"]
    assert "anonymous وقيل" in anchors["scribetools_thalabi_ocr"]["locator"]
    assert "حكاه الثعلبي" in anchors["islamweb_qurtubi"]["locator"]
    assert anchors["live_qurtubi_ar_13239"]["md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
    assert anchors["live_qurtubi_en_38030"]["md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert anchors["live_qurtubi_ar_13239"]["source_url"] == "671"
    finding = d["bounded_finding"]
    assert "not a verbatim quotation" in finding["qurtubi_to_thalabi"]
    assert "does not name the originator" in finding["thalabi_voice"]
    assert "transmission chain" in finding["thalabi_voice"]
    assert finding["english_coverage"].endswith("cause of omission remains unknown.")
    assert "No evidence maps numeric source_url='671'" in finding["edition_and_provenance"]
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
        lambda x:x["bounded_finding"].update(thalabi_voice="direct chain established"),
        lambda x:x["bounded_finding"].update(edition_and_provenance="No evidence"),
        lambda x:x["live_read_only"].update(writes=1),
        lambda x:x["source_anchors"][3].update(md5="changed"),
    ]
    for mutate in mutations:
        bad=copy.deepcopy(d); mutate(bad)
        try: check(bad)
        except (AssertionError,KeyError): continue
        raise AssertionError("unsafe attribution/status mutation accepted")
    print("PASS: Q04J wording variant, reporter boundary, anonymous qīla, English omission, live fingerprints, and 48-hold/publication controls")

if __name__=="__main__": main()
