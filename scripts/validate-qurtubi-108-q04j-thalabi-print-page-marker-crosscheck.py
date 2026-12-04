#!/usr/bin/env python3
"""Validate the staged Qurtubi Q04J print-page-marker boundary."""
import copy, json, sys
from pathlib import Path

def check(d):
    assert d["target"]["claim_id"] == "108-Q04J"
    assert d["preflight"]["baseline"] == {
        "source_level_claims":74,"active_holds":48,"cleared_holds":0,
        "publication_ready_rows":0,"chapter_complete":False
    }
    assert d["preflight"]["qurtubi"] == {
        "source_level_claims":23,"active_holds":8,"resolved_holds":0
    }
    assert d["preflight"]["independent_reviews_submitted"] == 0
    assert d["live_read_only"]["operation"] == "SELECT-only"
    assert d["live_read_only"]["writes"] == 0
    assert d["live_read_only"]["surah108_counts"] == {
        "tafsir_entries":27,"tafsir_accuracy_analysis":0
    }
    rows={r["id"]:r for r in d["live_read_only"]["paired_rows"]}
    assert rows[13239]["content_md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
    assert rows[38030]["content_md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert all(r["source_url"]=="671" for r in rows.values())
    assert d["bounded_finding"]["pagination_status"].startswith("Printed p.309 is supported")
    assert "visual confirmation" in d["bounded_finding"]["pagination_status"]
    assert d["status"] == {
        "staged":True,"independently_reviewed":False,"human_approved":False,
        "published":False,"ui_validated":False,"live_database_changed":False,
        "sql_executed":False,"holds_cleared":False,"deployed":False
    }
    assert len(d["unresolved_holds"]) == 8
    assert "unnamed" in d["bounded_finding"]["voice_boundary"]
    assert "No originator" in d["bounded_finding"]["voice_boundary"]

def main():
    d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    check(d)
    mutations=[
        lambda x:x["preflight"]["baseline"].update(active_holds=47),
        lambda x:x["status"].update(published=True),
        lambda x:x["status"].update(holds_cleared=True),
        lambda x:x["bounded_finding"].update(pagination_status="visual verification complete"),
        lambda x:x["bounded_finding"].update(voice_boundary="originator established"),
        lambda x:x["live_read_only"]["paired_rows"][0].update(source_url="https://example.org"),
    ]
    for mutate in mutations:
        bad=copy.deepcopy(d); mutate(bad)
        try: check(bad)
        except (AssertionError,KeyError): continue
        raise AssertionError("unsafe mutation was accepted")
    print("PASS: edition pagination boundary, scan visual gate, live row identity, voice boundary, and no-clearance controls")
if __name__=="__main__": main()
