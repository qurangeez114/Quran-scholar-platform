#!/usr/bin/env python3
"""Offline invariant checks for the staged J05 author/report checkpoint."""
import hashlib, json
from pathlib import Path

DATA = Path("data/tafsir/staging/jalalayn-108-j05-authorship-reported-voice-2026-12-02.json")
d = json.loads(DATA.read_text(encoding="utf-8"))
assert d["scope"]["claim_id"] == "108-J05" and d["scope"]["verse"] == 3
assert d["validation"]["status"] == "passed" and d["validation"]["exact_GitHub_readback_before_execution"] is True
assert d["scope"]["surah"] == 108 and d["scope"]["scholar_key"] == "jalalayn"
live = d["live_read_only_witness"]
assert (live["id"], live["sura"], live["aya"], live["scholar_key"]) == (23673,108,3,"jalalayn")
assert live["source_url_value"] == "864"
assert "legacy numeric source identifier" in live["source_url_interpretation"]
content = live["content"]
assert hashlib.md5(content.encode()).hexdigest() == live["md5"]
assert hashlib.sha256(content.encode()).hexdigest() == live["sha256"]
assert "this was revealed regarding al-‘Āsī b. Wā’il" in content
arabic = d["source_anchors"][0]["arabic_anchor"]
assert "نزلت في العاصي بن وائل" in arabic and "عند موت ابنه القاسم" in arabic
assert "قال" not in arabic and "عن فلان" not in arabic
assert d["source_finding"]["textual_authorship"].startswith("The Jalalayn passage")
assert "not a source narrator/originator" in d["source_finding"]["report_provenance"]
assert d["existing_staged_voice_fields"]["mufassir_own_position"] == "reported_only"
assert d["existing_staged_voice_fields"]["originating_voice_type"] == "exegete_own_view"
assert d["existing_staged_voice_fields"]["transmission_route_action"] == "none"
assert d["closure_baseline"]["claims"] == 74
assert d["closure_baseline"]["active_holds"] == 48
assert d["closure_baseline"]["resolved_holds"] == 0
assert d["closure_baseline"]["jalalayn"]["active_holds"] == 8
assert d["closure_baseline"]["jalalayn"]["resolved_holds"] == 0
ledger = d["status_ledger"]
assert ledger["staged"] is True
assert ledger["independent_review"] == "pending"
assert ledger["human_approval"] == "pending"
assert ledger["published"] is False
assert ledger["database_written"] is False
assert ledger["live_rows_modified"] is False
assert ledger["ui_validated"] is False
assert ledger["chapter_complete"] is False
assert all(s["url"].startswith("https://") for s in d["source_anchors"])
probe = d["read_only_crosswalk_probe"]
assert probe["status"] == "unmapped_within_checked_surfaces"
assert probe["source_url_value"] == "864" and probe["database_written"] is False
surfaces = {x["surface"]: x["result"] for x in probe["checked_surfaces"]}
assert "No row id=864" in surfaces["public.sources"]
assert "Row id=54" in surfaces["public.sources"]
assert "Row id=55" in surfaces["public.books"]
assert surfaces["public.research_sources"] == "0 rows"
assert surfaces["public.research_items"] == "0 rows"
assert surfaces["public.book_entries"] == "0 rows"
assert surfaces["public.external_link_map"] == "0 rows"
assert "does not prove" in probe["conclusion"]
assert len(probe["target_live_rows"]) == 3

history = d["historical_import_probe"]
assert history["status"] == "historical_writer_unidentified_in_checked_repo_and_migration_surfaces"
assert history["main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert history["source_url_value"] == "864"
assert history["database_written"] is False and history["source_url_remapped"] is False
assert history["holds_cleared"] == 0
surfaces_history = {x["surface"]: x["result"] for x in history["checked_surfaces"]}
assert "110–114" in surfaces_history["tracked_repository_tree"]
assert "range(110,115)" in surfaces_history["import_last5_jalalayn_ar.py"]
assert "read-only GETs" in surfaces_history["Sūrah 108 Jalalayn workflow files"]
assert "design_only_database_write_disabled" in surfaces_history["surah-108-import-readiness-2026-10-12.json"]
assert "No row id=864" in surfaces_history["public.source_references"]
assert "id=54" in surfaces_history["public.sources"]
assert "id=55" in surfaces_history["public.books"]
target_rows = history["target_live_rows"]
assert [x["id"] for x in target_rows] == [23671,23672,23673]
assert [x["md5"] for x in target_rows] == [
    "9e979577977673cbd978c01aeacc83ef",
    "7ea70f59952b881022f47c78cc6ed96a",
    "bfc428d0a843cf72c672275e26f1d49f",
]
assert d["closure_baseline"]["claims"] == 74
assert d["closure_baseline"]["active_holds"] == 48
assert d["closure_baseline"]["resolved_holds"] == 0
assert d["closure_baseline"]["publication_ready_rows"] == 0
assert d["closure_baseline"]["jalalayn"]["active_holds"] == 8
assert d["closure_baseline"]["jalalayn"]["resolved_holds"] == 0
assert d["status_ledger"]["published"] is False
assert d["status_ledger"]["database_written"] is False
assert d["status_ledger"]["live_rows_modified"] is False


archive = d["workflow_archive_probe"]
assert archive["status"] == "no_artifacts_in_four_accessible_branch_preview_runs_historical_import_runs_not_enumerable"
assert len(archive["checked_runs"]) == 4
assert all(x["conclusion"] == "success" and x["artifact_count"] == 0 for x in archive["checked_runs"])
assert archive["latest_run_review"]["id"] == 46932299677
assert archive["latest_run_review"]["trigger"] == "push (automatic; no manual dispatch)"
assert archive["latest_run_review"]["production_write_step_found"] is False
assert archive["latest_run_review"]["publish_or_deploy_step_found"] is False
assert "rejected by connector" in archive["archive_listing_limit"]
assert archive["conclusion"].startswith("No import/source mapping artifact was present")

print("PASS J05: reported-voice boundary, live hashes, bounded 864 import/archive probe, and all 48/8 holds preserved")


recheck = d["run_recheck"]
assert recheck["at"] == "2026-12-02T10:05:14-08:00"
assert recheck["git"]["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert recheck["git"]["branch_head_before_this_checkpoint"] == "f9cfd8646a0dc4129e3986d55f6506593662d888"
assert recheck["git"]["other_open_108_drafts"] == [470,489,492,493]
assert recheck["git"]["pr470"]["state"] == "open" and recheck["git"]["pr470"]["draft"] is True
assert recheck["closure_baseline"]["claims"] == 74 and recheck["closure_baseline"]["active_holds"] == 48
assert recheck["closure_baseline"]["resolved_holds"] == 0 and recheck["closure_baseline"]["publication_ready_rows"] == 0
assert recheck["closure_baseline"]["jalalayn_active_holds"] == 8 and recheck["closure_baseline"]["jalalayn_resolved_holds"] == 0
live_now = recheck["live_read_only"]
assert live_now["counts"] == {"tafsir_entries_total":54992,"tafsir_entries_s108":27,"tafsir_accuracy_analysis_total":331,"tafsir_accuracy_analysis_s108":0}
assert live_now["jalalayn_s108_ids"] == [23671,23672,23673] and live_now["source_url"] == "864"
assert live_now["md5"] == ["9e979577977673cbd978c01aeacc83ef","7ea70f59952b881022f47c78cc6ed96a","bfc428d0a843cf72c672275e26f1d49f"]
assert live_now["row23673_sha256"] == "c87e16c462a22f83487462994014cd5c4628e5e427ad8474883f32ca63a9e8b8"
assert recheck["preview_workflow"]["id"] == 46935324738 and recheck["preview_workflow"]["conclusion"] == "success"
assert recheck["preview_workflow"]["event"] == "push" and recheck["preview_workflow"]["deployment_or_publish_step_found"] is False
assert recheck["machine_checkpoint_validation"]["status"] == "passed"
assert recheck["holds_cleared"] == 0 and recheck["source_864_remapped"] is False and recheck["database_written"] is False
assert recheck["independent_review"] == "pending" and recheck["human_approval"] == "pending"

run11 = d["run_20261202_1106"]
assert run11["at"] == "2026-12-02T11:06:58-08:00"
assert run11["scope"].startswith("bounded continuation of claim 108-J05")
assert run11["source_check"]["url"] == "https://turath.io/book/37041?page=25"
assert "وتتميم ما فاته" in run11["source_check"]["quoted_arabic"]
assert "Baqara through al-Isra" in run11["source_check"]["observation"]
assert "not an independent medieval witness" in run11["source_check"]["source_role"]
assert run11["preflight"]["matrix_claims"] == 74 and run11["preflight"]["matrix_active_holds"] == 48
assert run11["preflight"]["matrix_resolved_holds"] == 0 and run11["preflight"]["jalalayn_active_holds"] == 8
assert run11["live_read_only_after_prior_stage_update"]["source_url"] == "864"
assert run11["live_read_only_after_prior_stage_update"]["write_performed"] is False
assert run11["prior_automatic_preview"]["id"] == 46935635813
assert run11["prior_automatic_preview"]["conclusion"] == "success"
assert run11["holds_cleared"] == 0 and run11["source_864_remapped"] is False
assert run11["independent_review"] == "pending" and run11["human_approval"] == "pending"
assert run11["published"] is False and run11["ui_validated"] is False

run1204 = d["run_20261202_1204"]
assert run1204["at"] == "2026-12-02T12:04:55-08:00"
assert run1204["scope"].startswith("same held J05 claim")
assert "نزلت في العاصي بن وائل" in run1204["source_anchors"][0]["arabic"]
assert "when his son al-Qāsim died" in run1204["source_anchors"][1]["english"]
assert "[acts of]" in run1204["source_anchors"][1]["english"]
assert "formatting/markup loss" in run1204["comparison"]["specific_storage_fidelity_issue"]
assert "No reporter or transmission route is named" in run1204["comparison"]["observation"]
assert "not a source_url crosswalk" in run1204["comparison"]["source_id_boundary"]
assert run1204["live_snapshot"]["id"] == 23673 and run1204["live_snapshot"]["source_url"] == "864"
assert run1204["state"]["holds_cleared"] == 0 and run1204["state"]["database_written"] is False
assert run1204["state"]["review_status"].startswith("staged; independent review pending")
assert run1204["state"]["published"] is False and run1204["state"]["ui_validated"] is False


# Pinned upstream English text-form comparison added 2026-12-02.
run1305 = d["run_20261202_1305"]
assert run1305["preflight"]["closure_artifacts"]["claims"] == 74
assert run1305["preflight"]["closure_artifacts"]["active_holds"] == 48
assert run1305["preflight"]["closure_artifacts"]["resolved_holds"] == 0
assert run1305["preflight"]["closure_artifacts"]["jalalayn_active_holds"] == 8
assert run1305["preflight"]["pr470"]["state"] == "open" and run1305["preflight"]["pr470"]["draft"] is True
assert run1305["live_read_only"]["source_url"] == "864"
assert run1305["live_read_only"]["row_id"] == 23673
assert run1305["live_read_only"]["md5"] == "bfc428d0a843cf72c672275e26f1d49f"
assert run1305["live_read_only"]["sha256"] == "c87e16c462a22f83487462994014cd5c4628e5e427ad8474883f32ca63a9e8b8"
assert run1305["live_read_only"]["content_matches_pinned_api_snapshot"] is True
assert "already present upstream" in run1305["comparison"]["correction_to_2026_12_02_1204"]
assert "not evidence that QuranHikma removed those marks" in run1305["source_anchors"][2]["observation"]
assert run1305["comparison"]["unresolved_source_identity"].find("remains an unmapped legacy value") >= 0
assert run1305["status"]["holds_cleared"] == 0 and run1305["status"]["source_864_remapped"] is False
assert run1305["status"]["database_written"] is False and run1305["status"]["live_rows_modified"] is False
assert run1305["status"]["published"] is False and run1305["status"]["ui_validated"] is False
assert run1305["source_anchors"][0]["sha256"] == run1305["live_read_only"]["sha256"]


# Record and assert the completed exact-readback validation for this run.
validation1305 = d["run_20261202_1305"]["validation"]
assert validation1305["exact_branch_readback_before_execution"] is True
assert validation1305["offline_validator_result"].startswith("PASS J05:")
assert validation1305["live_read_only_rechecked_after_stage_write"] is True
assert validation1305["automatic_preview_workflow"]["id"] == 46970890639
assert validation1305["automatic_preview_workflow"]["conclusion"] == "success"
assert "not a scholarly review" in validation1305["automatic_preview_workflow"]["scope_note"]
