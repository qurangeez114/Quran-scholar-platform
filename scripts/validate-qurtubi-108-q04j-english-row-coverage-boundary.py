#!/usr/bin/env python3
"""Validate the Qurtubi Q04J live bilingual coverage boundary."""
import copy, json, sys
from pathlib import Path

def check(d):
    assert d["target"]["claim_id"] == "108-Q04J"
    assert d["correction_note"]["created_at_pt"] if "created_at_pt" in d["correction_note"] else True
    assert d["preflight"]["baseline"] == {
        "source_level_claims":74,"active_holds":48,"cleared_holds":0,
        "publication_ready_rows":0,"chapter_complete":False
    }
    assert d["preflight"]["qurtubi"] == {
        "source_level_claims":23,"active_holds":8,"resolved_holds":0
    }
    assert d["preflight"]["submitted_independent_reviews"] == 0
    assert d["live_read_only"]["operation"] == "SELECT-only"
    assert d["live_read_only"]["writes"] == 0
    assert d["live_read_only"]["counts"] == {
        "tafsir_entries_total":54992,"tafsir_entries_sura108":27,
        "tafsir_accuracy_analysis_total":331,"tafsir_accuracy_analysis_sura108":0
    }
    rows={r["id"]:r for r in d["live_read_only"]["rows"]}
    assert rows[13239]["md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
    assert rows[38030]["md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert rows[13239]["source_url"] == rows[38030]["source_url"] == "671"
    assert d["bounded_finding"]["paired_translation_status"] == "partial_or_abridged_relative_to_live_arabic"
    assert d["bounded_finding"]["q04j_english_status"] == "absent_from_stored_english_row_by_coverage_endpoint"
    assert d["bounded_finding"]["arabic_q04j_status"] == "present_in_stored_arabic_row"
    assert d["bounded_finding"]["q04j_position_in_full_qurtubi_text"] == "12_of_16"
    assert d["bounded_finding"]["omission_cause"] == "unknown"
    assert d["status"] == {
        "staged":True,"independently_reviewed":False,"human_approved":False,
        "published":False,"ui_validated":False,"live_database_changed":False,
        "sql_executed":False,"holds_cleared":False,"deployed":False
    }
    assert len(d["unresolved_holds"]) == 8

def main():
    d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    check(d)
    mutations=[
        lambda x:x["preflight"]["baseline"].update(active_holds=47),
        lambda x:x["status"].update(published=True),
        lambda x:x["status"].update(holds_cleared=True),
        lambda x:x["bounded_finding"].update(omission_cause="intentional abridgment"),
        lambda x:x["live_read_only"]["rows"][0].update(md5="changed"),
        lambda x:x["bounded_finding"].update(q04j_english_status="translated"),
    ]
    for mutate in mutations:
        bad=copy.deepcopy(d); mutate(bad)
        try: check(bad)
        except (AssertionError,KeyError): continue
        raise AssertionError("unsafe status or evidence mutation was accepted")
    print("PASS: partial English coverage, Arabic Q04J presence, source-id boundary, live fingerprints, and no-clearance controls")
if __name__=="__main__": main()
