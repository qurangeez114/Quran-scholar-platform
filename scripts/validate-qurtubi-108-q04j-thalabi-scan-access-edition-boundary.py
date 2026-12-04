#!/usr/bin/env python3
"""Validate the staged Qurtubi Q04J edition/scan locator boundary."""
import copy, json, sys
from pathlib import Path

def check(d):
    assert d["claim"]["claim_id"] == "108-Q04J"
    assert d["preflight"]["baseline"] == {
        "source_level_claims":74,"active_holds":48,"cleared_holds":0,
        "chapter_complete":False,"publication_ready":False
    }
    assert d["preflight"]["qurtubi"]["active_holds"] == 8
    assert d["preflight"]["qurtubi"]["resolved_holds"] == 0
    assert d["preflight"]["pr_470"]["submitted_independent_reviews"] == 0
    assert d["live_read_only"]["operation"] == "SELECT-only"
    assert d["live_read_only"]["writes"] == 0
    assert d["live_read_only"]["surah108_counts"]["tafsir_accuracy_analysis"] == 0
    rows={x["id"]:x for x in d["live_read_only"]["paired_rows"]}
    assert rows[13239]["content_md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
    assert rows[38030]["content_md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert all(x["source_url"]=="671" and x["source_url_semantics"]=="legacy_numeric_source_identifier_not_url" for x in rows.values())
    assert d["bounded_finding"]["scan_visual_collation"] == "not_verified"
    assert d["bounded_finding"]["printed_page_310_to_pdf_page_mapping"] == "not_verified"
    assert d["bounded_finding"]["qurtubi_english_q04j_span"] == "absent_by_search_terms_in_live_row_38030"
    assert d["bounded_finding"]["authenticity_or_transmission_route"] == "not assessed"
    assert d["bounded_finding"]["source_url_671_mapping"] is False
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
      lambda x:x["bounded_finding"].update(scan_visual_collation="verified"),
      lambda x:x["bounded_finding"].update(authenticity_or_transmission_route="authenticated"),
      lambda x:x["live_read_only"]["paired_rows"][0].update(source_url_semantics="url"),
    ]
    for mutate in mutations:
      bad=copy.deepcopy(d); mutate(bad)
      try: check(bad)
      except (AssertionError,KeyError): continue
      raise AssertionError("unsafe status or source mutation was accepted")
    print("PASS: Q04J edition metadata, digital wording variance, live row hashes, scan/page-map unresolved gates, and no-clearance controls")
if __name__=="__main__": main()
