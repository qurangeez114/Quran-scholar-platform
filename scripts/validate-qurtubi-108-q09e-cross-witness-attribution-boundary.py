#!/usr/bin/env python3
"""Validate the staged Qurtubi 108 Q09E cross-witness boundary checkpoint."""
import copy
import json
import sys
from pathlib import Path

def check(d):
    assert d["claim"]["claim_id"] == "108-Q09E-R01"
    assert d["preflight"]["baseline"] == {
        "source_level_claims": 74, "active_holds": 48, "cleared_holds": 0,
        "chapter_complete": False, "publication_ready": False
    }
    assert d["preflight"]["qurtubi"]["active_holds"] == 8
    assert d["preflight"]["qurtubi"]["resolved_holds"] == 0
    assert d["live_read_only"]["operation"] == "SELECT-only"
    assert d["live_read_only"]["writes"] == 0
    assert d["live_read_only"]["tables"]["tafsir_accuracy_analysis"]["surah108"] == 0
    rows = {r["id"]: r for r in d["live_read_only"]["rows"]}
    assert rows[13241]["md5"] == "4963824f42a040edcaa995b7afbf8678"
    assert rows[38032]["md5"] == "a9d8970d560e8683641ee47e22a38a24"
    assert rows[13241]["source_url"] == rows[38032]["source_url"] == "671"
    assert all(r["source_url_semantics"] == "legacy_numeric_identifier_not_url" for r in rows.values())
    assert len(d["source_anchors"]) == 2
    expected = ["قاله ابن عباس أيضا وعكرمة", "وقيل", "قاله أيضا عكرمة وشهر بن حوشب"]
    assert all(s["exact_fragments"] == expected for s in d["source_anchors"])
    assert d["bounded_finding"]["oral_transmission_route_attested_in_target_clause"] is False
    assert d["bounded_finding"]["source_url_671_resolved"] is False
    assert d["status"] == {
        "staged": True, "independently_reviewed": False, "human_approved": False,
        "published": False, "ui_validated": False, "live_database_changed": False,
        "sql_executed": False, "hold_cleared": False, "deployed": False
    }
    assert len(d["unresolved_holds"]) == 8

def main():
    d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    check(d)
    unsafe = [
        lambda x: x["preflight"]["baseline"].update(active_holds=47),
        lambda x: x["status"].update(published=True),
        lambda x: x["status"].update(hold_cleared=True),
        lambda x: x["bounded_finding"].update(oral_transmission_route_attested_in_target_clause=True),
        lambda x: x["live_read_only"]["rows"][0].update(source_url_semantics="url"),
    ]
    for mutate in unsafe:
        bad = copy.deepcopy(d)
        mutate(bad)
        try:
            check(bad)
        except (AssertionError, KeyError):
            continue
        raise AssertionError("unsafe mutation was accepted")
    print("PASS: paired Q09E boundary witnesses, live hashes, legacy source ID, unresolved route, eight Qurtubi holds, and publication/live-write gates")

if __name__ == "__main__":
    main()
