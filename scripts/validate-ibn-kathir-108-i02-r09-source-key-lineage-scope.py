#!/usr/bin/env python3
"""Guard the bounded Ibn Kathir R09 source-key provenance checkpoint."""
import json
from pathlib import Path
import sys

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "data/tafsir/staging/ibn-kathir-108-i02-r09-source-key-lineage-scope-2026-12-13.json"
)
d = json.loads(path.read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1"
assert d["target"]["claim_id"] == "108-I02"
assert d["target"]["route_id"] == "I02-R09"
assert d["target"]["subclaim_id"] == "english-source-key-774-edition-lineage"
assert d["preflight"]["latest_main_sha"] == "09fe27a535fa38fa407bfaf46a72fdaaa9ade39e"
baseline = d["preflight"]["closure_baseline"]
assert (baseline["source_level_claims"], baseline["active_holds"], baseline["resolved_holds"]) == (74, 48, 0)
assert baseline["ibn_kathir_active_holds"] == 8
assert baseline["ibn_kathir_resolved_holds"] == 0
rows = {tuple(x["entry_ids"]): x for x in d["source_anchors"] if x["source"].startswith("Supabase tafsir_entries")}
en = rows[(11079, 11080, 11081)]
ar = rows[(48457, 48458, 48459)]
assert en["source_url"] == "774" and en["content_md5"] == "5593d647a3c023779db6fe6b778325e5"
assert ar["source_url"] is None and ar["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert d["research_questions"]["answer"] == "unresolved"
darussalam = d["research_questions"]["darussalam_volume10_candidate"]
assert darussalam["mapping_to_774"] == "unresolved"
assert "p. 606" in darussalam["toc_locator"]
assert "any mapping to source key 774 remain unverified" in darussalam["inspection_limit"]
public = d["research_questions"]["public_witness_comparison"]
assert public["source_key_mapping"] == "unresolved"
assert public["independence"].startswith("Quran.com and IslamBasics may share")
assert len([x for x in d["source_anchors"] if x["source"].startswith("Quran.com") or x["source"].startswith("IslamBasics")]) == 2
catalog = d["research_questions"]["supabase_catalog_recheck"]
assert catalog["select_only"] is True
assert catalog["tables_examined"] == ["public.sources", "public.source_references", "public.research_sources"]
assert "generic Ibn Kathir work record" in catalog["result"]
assert "does not identify" in catalog["conclusion"]
archive_check = d["research_questions"]["additional_archive_route_check"]
assert "zero artifacts" in archive_check["finding"]
workflow_anchor = next(x for x in d["source_anchors"] if x["source"].startswith("GitHub Actions audit"))
assert len(workflow_anchor["observations"]) == 2
assert all(x["artifact_count"] == 0 for x in workflow_anchor["observations"])
assert d["action"]["production_sql_executed"] is False
assert d["action"]["production_rows_changed"] is False
assert d["action"]["hold_cleared"] is False
assert d["status"]["staged"] is True
assert d["status"]["independently_reviewed"] is False
assert d["status"]["human_approved"] is False
assert d["status"]["published"] is False
assert d["status"]["ui_validated"] is False
assert d["interpretation"]["authentication"] == "not assessed"
assert "external or archived ingestion log" in d["research_questions"]["bounded_negative_result"]
passage = d["research_questions"]["darussalam_volume10_passage_check"]
assert passage["checked_at_pt"] == "2026-12-13"
assert passage["relation_to_live_key_774"].startswith("A closer textual/page-locator candidate only")
assert "maps numeric key 774" in passage["relation_to_live_key_774"]
assert "p. 606" in passage["candidate_volume10_print_locator"]
assert "identity is not established" in passage["passage_witness"]["observations"][2]
assert any(x["source"].startswith("Digital Ibn Kathir Surah-108 chapter extract") for x in d["source_anchors"])
assert d["last_action"]["production_sql_executed"] is False
assert d["last_action"]["production_rows_changed"] is False
assert d["last_action"]["hold_cleared"] is False
history = d["research_questions"]["git_history_extension"]
assert history["result"].startswith("No inspected indexed commit")
assert len(history["inspected_commits"]) == 4
assert history["decision"].startswith("Keep the live English edition/key lineage")
assert history["limits"].startswith("Commit-search indexing")
assert d["last_action"]["kind"] == "external_arabic_digital_witness_recheck"
assert d["last_action"]["production_rows_changed"] is False
assert d["last_action"]["hold_cleared"] is False
history_anchor = next(x for x in d["source_anchors"] if x["source"] == "GitHub commit-history search and inspected diffs")
assert "not an exhaustive history" in history_anchor["scope_limit"]
assert "hadith_corpus" in history_anchor["finding"]
tracked = d["research_questions"]["tracked_seed_and_label_search"]
assert tracked["current_main"] == d["preflight"]["latest_main_sha"]
assert tracked["finding"].startswith("A current-tree code search")
assert "bounded" in tracked["limitation"]
live = d["research_questions"]["live_readback_2026_12_13"]
assert len(live["english_rows"]) == 3
assert all(row["source_url"] == "774" and row["content_length"] == 8683 for row in live["english_rows"])
assert live["surah108_accuracy_rows"] == 0
assert d["last_action"]["kind"] == "external_arabic_digital_witness_recheck"
assert d["last_action"]["production_rows_changed"] is False
external = d["research_questions"]["external_arabic_digital_witness"]
assert external["url"] == "https://quranpedia.net/tafsir/al-kawthar/1/ibn-kathir"
assert external["locator"] == "page lines 26-32"
assert external["relation_to_live_arabic"].startswith("Confirms that the route")
assert external["relation_to_english"].startswith("Does not map")
assert external["effect"].startswith("Source-location corroboration only")
external_anchor = next(x for x in d["source_anchors"] if x["source"] == "Quranpedia Ibn Kathir al-Kawthar Arabic digital witness")
assert "does not identify English source key 774" in external_anchor["limit"]
assert d["last_action"]["production_sql_executed"] is False
assert d["last_action"]["production_rows_changed"] is False
assert d["last_action"]["hold_cleared"] is False
print("PASS: R09 source-key lineage unresolved; p606 passage omission bounded; baseline holds/no-live-write gates intact.")
