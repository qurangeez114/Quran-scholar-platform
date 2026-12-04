#!/usr/bin/env python3
"""Validate the bounded Q04J al-Tha'labi OCR/page crosswalk checkpoint."""
import copy
import json
import sys
from pathlib import Path


def check(d):
    assert d["schema_version"] == "quranhikma-tafsir-source-fidelity-checkpoint-v1"
    assert d["checkpoint_id"] == "qurtubi-108-q04j-thalabi-turath-p310-ocr-crosswalk-2026-12-03"
    assert d["created_at_pt"].startswith("2026-12-03T")
    assert d["timezone"] == "America/Los_Angeles"
    assert d["project_scope"].startswith("QuranHikma Tafsir only")
    assert d["pull_request"]["number"] == 470
    assert d["pull_request"]["status_before_staging"] == "open_draft_unmerged"
    assert d["pull_request"]["head_sha_before_staging"] == "0bb068ba405ff9926bbdc8b557cf73ff9edcc432"
    assert d["pull_request"]["main_sha_preflight"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
    assert d["target"]["claim_id"] == "108-Q04J"
    assert d["baseline"] == {
        "source_level_claims": 74, "active_holds": 48, "cleared_holds": 0,
        "publication_ready_rows": 0, "chapter_complete": False,
        "qurtubi_claims": 23, "qurtubi_active_holds": 8,
        "qurtubi_holds_resolved": 0
    }
    anchors = {a["id"]: a for a in d["source_anchors"]}
    assert anchors["turath_edition_catalog"]["metadata"]["editor"] == "Abu Muhammad Ibn Ashur"
    assert anchors["turath_edition_catalog"]["metadata"]["edition"] == "First edition, 1422 AH / 2002 CE"
    assert anchors["turath_volume_10_scan"]["url"].endswith("10_56785.pdf")
    ocr = anchors["scribetools_volume_10_ocr"]
    assert ocr["asset_basename_concordance"]["scribetools_file_identifier"].startswith("10_56785-")
    assert ocr["asset_basename_concordance"]["byte_identity_verified"] is False
    assert ocr["ocr_quality_label"] == "medium"
    assert ocr["exact_text"] == "وقيل: معجزات أكثرت بها أهل الإجابة لدعوتك"
    assert "anonymous qīla" in ocr["speaker_boundary"]
    assert d["bounded_finding"]["page_locator_status"] == "visually_confirmed_archive_printed_p310; archive_to_turath_binary_identity_unverified"
    visual = d["visual_scan_confirmation"]
    assert visual["status"] == "visually_confirmed_archive_facsimile_page_locator_only"
    assert visual["archive_item_id"] == "FP56776"
    assert visual["selected_file"] == "10_56785.pdf"
    assert visual["viewer_sequence"] == 309
    assert visual["printed_pages_visible"] == {"right":310,"left":311}
    assert visual["target_printed_page_side"] == "right"
    assert visual["visible_text"] == "وقيل: معجزات أكثرت بها أهل الإجابة لدعوتك"
    assert visual["archive_to_turath_binary_identity_verified"] is False
    assert "does not prove byte identity" in visual["scope"]
    assert anchors["turath_volume_10_scan"]["locator"].endswith("binary identity remains unverified.")
    assert d["bounded_finding"]["source_url_671_mapping"] is False
    assert d["bounded_finding"]["ingestion_provenance"] == "not_established"
    assert d["live_read_only"]["project_id"] == "ylosytbxpzxzwfzjpaej"
    assert d["live_read_only"]["operation"] == "SELECT-only"
    assert d["live_read_only"]["writes"] == 0
    assert d["live_read_only"]["counts"] == {
        "tafsir_entries_total":54992, "tafsir_entries_sura108":27,
        "tafsir_accuracy_analysis_total":331, "tafsir_accuracy_analysis_sura108":0
    }
    rows = {r["id"]: r for r in d["live_read_only"]["rows"]}
    assert rows[13239]["md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
    assert rows[38030]["md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
    assert rows[13239]["source_url"] == rows[38030]["source_url"] == "671"
    assert d["status"] == {
        "staged":True, "independently_reviewed":False, "human_approved":False,
        "published":False, "ui_validated":False, "live_database_changed":False,
        "sql_executed":False, "holds_cleared":False, "deployed":False
    }
    assert len(d["unresolved_holds"]) == 6


def main():
    d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    check(d)
    mutations = [
        lambda x: x["baseline"].update(active_holds=47),
        lambda x: x["status"].update(published=True),
        lambda x: x["status"].update(holds_cleared=True),
        lambda x: x["bounded_finding"].update(page_locator_status="unverified"),
        lambda x: x["visual_scan_confirmation"].update(printed_pages_visible={"right":311,"left":312}),
        lambda x: x["visual_scan_confirmation"].update(archive_to_turath_binary_identity_verified=True),
        lambda x: x["bounded_finding"].update(ingestion_provenance="proved"),
        lambda x: x["source_anchors"][2]["asset_basename_concordance"].update(byte_identity_verified=True),
        lambda x: x["live_read_only"].update(writes=1),
        lambda x: x["live_read_only"]["rows"][0].update(md5="changed")
    ]
    for mutate in mutations:
        bad = copy.deepcopy(d)
        mutate(bad)
        try:
            check(bad)
        except (AssertionError, KeyError):
            continue
        raise AssertionError("unsafe status/evidence mutation was accepted")
    print("PASS: Turath catalog metadata, archive facsimile printed p.310 visual locator, archive/Turath identity limit, Q04J voice boundary, live fingerprints, and hold/publication controls")


if __name__ == "__main__":
    main()
