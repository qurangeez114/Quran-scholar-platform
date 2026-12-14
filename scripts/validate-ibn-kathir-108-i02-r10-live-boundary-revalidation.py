#!/usr/bin/env python3
"""Validate the R10 scan/live boundary checkpoint after Columbia ACO inspection."""
import json, sys
from pathlib import Path

d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert (d["surah"],d["verse"],d["claim_id"],d["route_id"]) == (108,1,"108-I02","108-I02-R10")
p=d["preflight"]
assert p["latest_main"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
assert (p["total_source_claims"],p["chapter_active_holds"],p["chapter_resolved_holds"]) == (74,48,0)
assert (p["ibn_kathir_active_holds"],p["ibn_kathir_resolved_holds"]) == (8,0)
assert p["pr540_state"] == "open" and p["pr540_draft"] is True and p["pr540_merged"] is False
assert p["pr540_head_sha"] and p["pr540_base_sha"]
assert p["pr470"]["state"] == "closed" and p["pr470"]["merged"] is True and p["pr470"]["correction_applied"] is False
assert p["blocker_matrix_sha"] == "c867554bad096b2c3c66cd4d55266ef58929f42d"
assert p["closure_readiness_final_sha"] == "a11c785d921c8f34b96fc8d4403a05d316800165"
rows={r["id"]:r for r in d["live_read_only"]["rows"]}
assert rows[48457]["source_url"] is None and rows[48457]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert rows[11079]["source_url"] == "774" and rows[11079]["content_md5"] == "5593d647a3c023779db6fe6b778325e5"
assert rows[38030]["source_url"] == "671" and rows[38030]["content_md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
assert d["live_read_only"]["tafsir_accuracy_analysis_sura108_rows"] == 0
a=d["source_review"]["columbia_aco_scan"]
assert a["catalog_item_id"] == "columbia_aco003629"
assert (a["scan_image_sequence"],a["printed_page"]) == (855,207)
assert a["visual_page_heading"] == "تفسير سورة الكوثر"
assert "1323-1329" in a["cataloged_publication_range"]
assert "specific printing year" in a["edition_boundary"]
assert "no hadith authentication" in a["authentication_boundary"]
live_check=d["source_review"]["live_row_route_presence_check"]
assert live_check["row_id"] == 48457
assert live_check["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert live_check["diacritic_normalized_positions"]["ibn_jarir"] > 0
assert live_check["diacritic_normalized_positions"]["waqia"] > 0
assert live_check["diacritic_normalized_positions"]["sufyan"] > 0
assert live_check["diacritic_normalized_positions"]["israel"] > 0
assert live_check["diacritic_normalized_positions"]["abu_ubayda"] > 0
assert "false negative" in live_check["correction"]
assert "false negative" in live_check["correction"]
assert d["bounded_action"]["holds_cleared"] == 0
assert d["bounded_action"]["read_only_select_queries_executed"] is True
assert d["bounded_action"]["production_mutations_executed"] is False
assert d["bounded_action"]["production_rows_changed"] is False
assert d["approval_and_publication"]["independent_reviewer"] == "pending"
assert d["approval_and_publication"]["human_approval"] == "pending"
assert d["approval_and_publication"]["published"] is False
assert d["approval_and_publication"]["ui_validation"] == "not performed"
assert any("Bulaq 1329 scan" in x for x in d["unresolved"])
print("PASS: Columbia ACO p.207 scan locator recorded; live lineage unresolved; 74 claims/48 holds retained; no live writes.")


# Cross-witness boundary and provenance remain separate assertions.
d2=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
cmp=d2["source_review"]["comparison_result"]
assert cmp["live_row_id"] == 48457
assert cmp["live_row_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert "After diacritic removal" in cmp["result"]
assert "source_url NULL" in " ".join(cmp["not_established"])


d3=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
fn=d3["source_review"]["footnote_bibliography_check"]
assert fn["locator"].startswith("displayed lines 4 and 8")
assert "does not identify the referenced Tabari edition" in fn["boundary"]
assert "12/717" in fn["observation"]

d4=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
ed=d4["source_review"]["tabari_edition_candidate_check"]
assert "cannot support" in ed["finding"]
assert "al-Tawbah 9:111" in ed["finding"]
assert "underlying Tabari edition remains unidentified" in ed["boundary"]
# 24-volume concordance exclusion
d5=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
other=d5["source_review"]["tabari_edition_candidate_check"]["other_cataloged_sequence"]
assert other["locator"].endswith("24 p.546.")
assert "not 12/717" in other["finding"]
assert "does not identify which edition" in other["boundary"]
