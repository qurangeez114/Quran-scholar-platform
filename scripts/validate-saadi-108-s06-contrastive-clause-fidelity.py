import json, pathlib, sys

d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-saadi-108-s06-contrastive-clause-fidelity-v1"
assert d["claim"]["id"] == "108-S06" and d["claim"]["verse"] == "108:3"
assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["resolved_holds"] == d["preflight"]["waived_holds"] == 0
assert d["preflight"]["publication_ready_rows"] == 0 and not d["preflight"]["database_written"]
assert d["preflight"]["blocker_matrix_blob"] == "c867554bad096b2c3c66cd4d55266ef58929f42d"
assert d["preflight"]["closure_readiness_blob"] == "a11c785d921c8f34b96fc8d4403a05d316800165"
assert [p["number"] for p in d["preflight"]["related_pull_requests"]] == [470,489,492,493]
ar, en = d["live_read_only"]["rows"]
assert (ar["id"],ar["sura"],ar["aya"],ar["language"],ar["source_url"],ar["sha256"]) == (36288,108,3,"ar","1376","b351d82179de0e097132df2b07940bb2c2af77bace9836b449ce772b6b0794cc")
assert (en["id"],en["sura"],en["aya"],en["language"],en["source_url"],en["sha256"]) == (48105,108,3,"en","1376","dec0d77ea35a7debd407e43c7c7a97fdfffbc82f14c8365bddb8c4c6540951c7")
assert "في حق المخلوق" in d["sources"][0]["reading"]
assert "للمخلوق" in d["sources"][1]["reading"]
assert "no reporter" in d["claim"]["voice"] and "transmission route is stated" in d["claim"]["voice"]
assert "elevation of his remembrance" in en["anchor"] and "multitude of his helpers" in en["anchor"] and "his followers" in en["anchor"]
assert "do not attribute the live row to the al-Risala edition" in d["assessment"]["variant_boundary"]
assert d["live_read_only"]["live_counts"] == {"tafsir_entries":54992,"surah108_entries":27,"tafsir_accuracy_analysis":331,"surah108_accuracy_analysis":0}
assert d["lifecycle"]["independent_scholarly_review"] == "pending"
assert d["lifecycle"]["human_approval"] == "pending"
assert d["lifecycle"]["publication"] == "not published"
assert d["lifecycle"]["holds_cleared"] == 0
edition = d["sources"][2]
assert edition["edition"].startswith("Taysir al-Karim al-Rahman")
assert "Muʾassasat al-Risāla" in edition["edition"]
assert "1420 AH / 2000 CE" in edition["edition"]
assert "في حق المخلوق" in edition["reading"]
assert "not visually verified" in edition["locator"]
assert "physical-copy collation" in edition["finding"]
assert "للمخلوق" in d["sources"][1]["reading"]
assert "remains unmapped" in d["assessment"]["variant_boundary"]
assert d["next_bounded_step"].startswith("Independent bilingual review should compare")

followup = d["edition_locator_followup"]
assert followup["claim_id"] == "108-S06"
assert followup["checked_at"] == "2026-12-01T18:01:25-08:00"
assert "lines 41–50" in followup["verified_sources"][0]["locator"]
assert followup["verified_sources"][0]["reading"] == "الذي له الكمال الممكن في حق المخلوق"
assert "936 page marker" in followup["verified_sources"][0]["pagination_note"]
assert followup["verified_sources"][1]["reading"] == "not verified"
assert followup["verified_sources"][1]["status"].startswith("Catalog record confirms edition metadata only")
assert "12,873,509" in followup["retrieval_attempts"][0]["result"]
assert "not a textual witness" in followup["finding"]
assert followup["source_url_1376"] == "unmapped; no provider or edition crosswalk established"
assert d["lifecycle"]["holds_cleared"] == 0
assert d["lifecycle"]["publication"] == "not published"


probe = d["source_crosswalk_probe"]
assert probe["claim_id"] == "108-S06"
assert probe["checked_at"] == "2026-12-01T19:05:01-08:00"
assert probe["database_read_only_checks"]["tafsir_entry_source_url"] == "1376"
assert probe["database_read_only_checks"]["sources_registry"]["row_id"] == 55
assert probe["database_read_only_checks"]["sources_registry"]["matching_id_1376"] == 0
assert probe["database_read_only_checks"]["sources_registry"]["url"] is None
assert probe["database_read_only_checks"]["books_registry"]["row_id"] == 53
assert probe["database_read_only_checks"]["books_registry"]["edition_crosswalk"] == "not present in this record"
assert probe["database_read_only_checks"]["book_entries_rows_with_source_url_1376"] == 0
assert probe["database_read_only_checks"]["research_sources_rows_for_source_ids_55_or_1376"] == 0
assert probe["database_read_only_checks"]["external_link_map_matches_for_1376"] == 0
assert probe["database_read_only_checks"]["external_reference_map_matches_for_1376"] == 0
assert "current main code/tree search" in d["unresolved_holds"][-1] and "external artifact stores" in d["unresolved_holds"][-1]
assert "No database writes" in probe["action"]
assert d["lifecycle"]["holds_cleared"] == 0

text_witness = d["turath_first_edition_text_followup"]
assert text_witness["claim_id"] == "108-S06"
assert text_witness["checked_at"] == "2026-12-01T20:05:23-08:00"
assert "first edition 1420 AH / 2000 CE" in text_witness["edition"]
assert text_witness["text_page_url"] == "https://turath.io/book/42?page=2132"
assert "printed page footer 935" in text_witness["locator"]
assert "في حق المخلوق" in text_witness["reading"]
assert "matching the stored Arabic row and KSU" in text_witness["comparison"]
assert "uneditioned digital form reads للمخلوق" in text_witness["comparison"]
assert any("facsimile PDF remains uninspected" in x for x in text_witness["limits"])
assert any("source_url=1376" in x and "provenance remains unmapped" in x for x in text_witness["limits"])
assert any("facsimile scan has not been visually inspected" in x and "printed p. 935" in x for x in d["unresolved_holds"])
assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["resolved_holds"] == d["preflight"]["waived_holds"] == 0
assert d["preflight"]["database_written"] is False
assert d["lifecycle"]["publication"] == "not published" and d["lifecycle"]["holds_cleared"] == 0

history = d["source_crosswalk_history_followup"]
assert history["claim_id"] == "108-S06"
assert history["checked_at"] == "2026-12-01T21:06:41-08:00"
assert history["repository_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert "no S108 Saʿdī ETL/import file" in history["repository_probes"]["main_tree"]
assert history["repository_probes"]["importer_review"].startswith("The S109 importer")
assert history["repository_probes"]["source_audit_history"]["run_id"] == 38292202096
assert history["repository_probes"]["source_audit_history"]["job_id"] == 114954707627
assert history["repository_probes"]["source_audit_history"]["artifacts"] == 0
assert "source_url as 1376" in history["repository_probes"]["source_audit_history"]["log_finding"]
assert history["live_database_probe"]["source_registry"]["id_1376"] is None
assert history["live_database_probe"]["source_registry"]["id_55"]["url"] is None
assert history["live_database_probe"]["books_registry"]["id_53"]["editor"] is None
assert history["live_database_probe"]["table_match_counts"] == {"book_entries_source_url_1376":0,"research_sources_source_ids_55_or_1376":0,"external_link_map_1376":0,"external_reference_map_1376":0}
assert history["live_database_probe"]["live_counts"] == {"tafsir_entries":54992,"surah108_entries":27,"tafsir_accuracy_analysis":331,"surah108_accuracy_analysis":0}
assert history["live_database_probe"]["database_written"] is False
assert "Inconclusive" in history["external_search"]["result"]
assert "source_url=1376" in history["next_bounded_step"]
assert history["action"].startswith("No database writes")
assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["resolved_holds"] == d["preflight"]["waived_holds"] == 0

archive = d["archive_import_history_followup"]
assert archive["claim_id"] == "108-S06"
assert archive["checked_at"] == "2026-12-01T22:02:46-08:00"
assert archive["probes"]["repository_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert archive["probes"]["recursive_tree_entries"] == 9242
assert len(archive["probes"]["paths_matching_tafsir_archive_import_backup_etl_artifact_manifest_snapshot"]) == 8
assert archive["probes"]["source_audit_run"]["artifacts"] == 0
assert archive["probes"]["source_audit_run"]["job_conclusion"] == "success"
assert archive["probes"]["supabase_catalog"]["matching_storage_buckets"] is None
assert archive["probes"]["supabase_catalog"]["matching_storage_objects"] is None
assert "does not map the ID" in archive["finding"]
assert "No database writes" in archive["action"]
assert d["preflight"]["active_holds"] == 48 and d["lifecycle"]["holds_cleared"] == 0

corpus_scope = d["live_source_id_scope_followup"]
assert corpus_scope["claim_id"] == "108-S06"
assert corpus_scope["checked_at"] == "2026-12-01T22:55:08-08:00"
assert corpus_scope["read_only_live_query"]["results"][0]["row_count"] == 6236
assert corpus_scope["read_only_live_query"]["results"][0]["distinct_suras"] == 114
assert corpus_scope["read_only_live_query"]["results"][1]["row_count"] == 6236
assert corpus_scope["read_only_live_query"]["write_performed"] is False
assert "Death Year (AH)" in corpus_scope["external_identifier_comparison"]["observed"]
assert "does not establish" in corpus_scope["external_identifier_comparison"]["interpretation_boundary"]
assert corpus_scope["repository_history_probe"]["commit_search_for_1376"] == 0
assert corpus_scope["repository_history_probe"]["s108_import_readiness"]["database_written"] is False
assert "corpus-level legacy source identifier" in corpus_scope["finding"]
assert "provider/edition unresolved" in corpus_scope["finding"]

may_history = d["may_ingestion_history_followup"]
assert may_history["claim_id"] == "108-S06"
assert may_history["checked_at"] == "2026-12-02T00:05:40-08:00"
assert may_history["commit_window"]["commits_reviewed"] == 68
assert may_history["commit_window"]["unique_changed_paths"] == ["index.html","research.html","index-1.html"]
assert may_history["commit_window"]["tafsir_or_source_related_paths"] == 0
assert "110-114" in may_history["source_fetch_code_review"]["script_scope"]
assert may_history["import_readiness_recheck"]["database_written"] is False
assert may_history["live_readback"]["all_source_url_1376_rows"]["arabic"] == 6236
assert may_history["live_readback"]["all_source_url_1376_rows"]["english"] == 6236
assert may_history["live_readback"]["source_registry_1376"] is None
assert "unmapped corpus-level legacy ID" in may_history["finding"]
assert d["preflight"]["active_holds"] == 48 and d["lifecycle"]["holds_cleared"] == 0

post_readback = d["post_stage_readback"]
assert post_readback["checked_at"] == "2026-12-02T04:04:00-08:00"
assert post_readback["live_select_only"]["database_written"] is False
assert post_readback["live_select_only"]["counts"]["surah108_entries"] == 27
assert post_readback["publication"] == "not published" and post_readback["holds_cleared"] == 0

s06_alignment = d["english_arabic_s06_alignment_followup"]
assert s06_alignment["claim_id"] == "108-S06"
assert s06_alignment["checked_at"] == "2026-12-02T01:00:34-08:00"
assert s06_alignment["live_source_url"] == "1376"
assert s06_alignment["source_witnesses"][0]["url"].endswith("sura108-aya3.html")
assert "not proof that live source_url=1376 maps to KSU" in s06_alignment["source_witnesses"][0]["boundary"]
assert len(s06_alignment["alignment"]) == 5
assert s06_alignment["voice_boundary"].startswith("Saʿdī")
assert s06_alignment["lifecycle"]["independent_review"] == "pending"
assert s06_alignment["lifecycle"]["holds_cleared"] == 0
assert d["preflight"]["active_holds"] == 48

print("PASS: S06 edition page witness, bounded historical source-ID audit, live readback, and held lifecycle")



english_print = d["english_print_edition_followup"]
assert english_print["claim_id"] == "108-S06"
assert english_print["edition"]["translator"] == "Nasiruddin al-Khattab"
assert english_print["edition"]["editor"] == "Huda Khattab"
assert english_print["edition"]["publisher"] == "International Islamic Publishing House (IIPH), Riyadh"
assert english_print["edition"]["isbn_volume_10"] == "978-603-501-369-7"
assert english_print["locator"]["printed_page"] == 458
assert "P:461" in english_print["locator"]["digital_folio"]
assert "whole contrastive passage" in english_print["locator"]["observed_extent"]
assert english_print["comparison"]["live_row_id"] == 48105
assert english_print["comparison"]["live_source_url"] == "1376"
assert english_print["comparison"]["live_content_md5"] == "962c0371e79da2e38b0014b5fa8da6a7"
assert english_print["comparison"]["translation_change_proposed"] is False
assert "does not map source_url=1376" in english_print["source_boundary"]["live_mapping"]
assert "publisher-hosted full-volume text page" in english_print["source_boundary"]["text_witness_limit"]
assert len(english_print["anchors"]) == 5
assert d["preflight"]["active_holds"] == 48 and d["preflight"]["resolved_holds"] == 0
assert d["lifecycle"]["holds_cleared"] == 0 and d["lifecycle"]["publication"] == "not published"
print("PASS: S06 IIPH English witness, printed p. 458 locator, source boundary, and held lifecycle")


lexical = english_print["ansar_lexical_followup"]
assert lexical["claim_id"] == "108-S06"
assert lexical["exact_arabic_anchor"] == "وكثرة الأنصار"
assert lexical["lexical_witness"]["author"] == "Edward William Lane"
assert lexical["lexical_witness"]["locator"] == "ناصر entry, lines 10–11; root نصر"
assert "aider/assister" in lexical["lexical_witness"]["relevant_result"]
assert "plural form" in lexical["lexical_witness"]["relevant_result"]
assert "both lexically defensible" in lexical["finding"]
assert "not a tafsir witness" in lexical["source_boundary"]
assert lexical["action"].startswith("Record the lexical support")
assert len(english_print["anchors"]) == 5
assert d["preflight"]["active_holds"] == 48 and d["lifecycle"]["holds_cleared"] == 0
assert d["lifecycle"]["publication"] == "not published"
print("PASS: S06 lexical helper/supporter check; no correction, mapping, or hold clearance")


renown = english_print["raising_remembrance_followup"]
assert renown["claim_id"] == "108-S06"
assert renown["scope"] == "Translation nuance only for رفع الذكر in S06; no new tafsir attribution is inferred."
assert renown["same_translation_edition"]["volume"] == "Tafseer as-Saʿdi Vol. 10 (Juz’ 28–30)"
assert renown["same_translation_edition"]["printed_locator"] == "Sūrah al-Inshirah 94:4 commentary, printed p. 415 (digital folio P:418)"
assert "exalted for you your renown" in renown["english_verse_rendering"]
assert "raised you in status" in renown["commentary_rendering"]
assert renown["arabic_parallel"]["page_label"] == 597
assert "الثناء الحسن العالي" in renown["arabic_parallel"]["reading"]
assert "semantic analogue" in renown["finding"]
assert renown["result"]["no_translation_change_proposed"] is True
assert "source_url=1376 remains unmapped" in renown["result"]["boundary"]
assert d["preflight"]["active_holds"] == 48 and d["lifecycle"]["holds_cleared"] == 0
print("PASS: S06 high-renown cross-verse translation analogue; no correction or source remapping")
