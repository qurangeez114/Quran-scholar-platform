#!/usr/bin/env python3
"""Validate the bounded Saʿdi S04 printed-scan reading checkpoint."""
import copy, json, sys
from pathlib import Path

def validate(d):
    assert d["schema_version"] == "quranhikma-source-fidelity-checkpoint-v1"
    assert d["claim"]["claim_id"] == "108-S04"
    assert d["claim"]["surah"] == 108 and d["claim"]["ayah"] == 2
    p=d["preflight"]
    assert p["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
    assert p["chapter_claims"] == 74 and p["active_holds"] == 48 and p["holds_cleared"] == 0
    assert p["publication_ready_rows"] == 0 and p["target_pr_status"] == "open_draft_unmerged"
    assert p["closure_readiness"]["path"] == "data/tafsir/staging/surah-108-six-scholar-closure-readiness-final-2026-11-11.json"
    assert p["closure_readiness"]["blob"] == "a11c785d921c8f34b96fc8d4403a05d316800165"
    assert p["qurtubi_pr_470"]["state"] == "open" and p["qurtubi_pr_470"]["draft"] is True
    assert p["qurtubi_pr_470"]["status"] == "proposed_correction_not_applied"
    assert p["qurtubi_pr_470"]["source_url_671"] == "legacy_numeric_source_identifier_not_url"
    scan=next(s for s in d["source_anchors"] if "scanned copy" in s.get("source",""))
    assert "Book_3_1.pdf" in scan["url"] and "page=936" in scan["url"]
    assert "٩٣٦" in scan["locator"] and "وتنقلها" in scan["observed_arabic"]
    assert "Visual inspection" in scan["finding"] and "not OCR" in scan["finding"]
    enc=next(s for s in d["source_anchors"] if s.get("source","").startswith("QuranEnc v1.0.0"))
    assert "وتنقله" in enc["reading"] and "unknown" in enc["finding"]
    live=d["live_read_only"]
    assert live["read_only"] is True and live["writes"] == 0
    assert live["tafsir_entries_total"] == 54992 and live["tafsir_entries_surah108"] == 27
    assert live["accuracy_analysis_total"] == 331 and live["accuracy_analysis_surah108"] == 0
    ar,en=live["rows"]
    assert (ar["id"],en["id"]) == (36287,48104)
    assert ar["source_url"] == en["source_url"] == "1376"
    assert ar["sha256"] == "94b52b9fc5d2c9345998c69b4eeb7e3a9c98fe308440c91e162a7f48a691a368"
    assert en["sha256"] == "b592916ce3c51178cc313e96a714c70b23f8a136917c7620f2e5bd279e333696"
    assert "moves them" in en["anchor"]
    a=d["assessment"]
    assert "Unresolved" in a["english_antecedent"]
    assert "Unresolved" in a["digital_variant"] and "provenance" in a["digital_variant"]
    assert "1376 remains an unmapped" in a["source_id"]
    agreement=d["follow_up_addenda"][-1]
    assert agreement["checkpoint_id"] == "saadi-108-s04-feminine-singular-agreement-antecedent-boundary-2026-12-05"
    assert "printed p.125 / PDF p.153" in agreement["source_anchors"][0]["locator"]
    assert "pronouns" in agreement["source_anchors"][0]["finding"]
    assert "does not choose" in agreement["assessment"]["force"]
    assert agreement["assessment"]["english_antecedent"] == "Unresolved pending independent bilingual review."
    assert agreement["status"]["hold_cleared"] is False and agreement["status"]["published"] is False
    assert agreement["reviewer_approval"]["independent_scholarly_review"] == "pending"
    follow=d["follow_up_addenda"][-7]
    assert follow["checkpoint_id"] == "saadi-108-s04-english-witness-antecedent-2026-12-05"
    witness=follow["source_anchor"]
    assert "madeenah.com/wp-content/uploads" in witness["url"]
    assert "printed p. 238" in witness["edition_locator"]
    assert "body’s moving from one posture of servitude to another" in witness["observed_english"]
    assert "does not identify the translator" in witness["bibliographic_anchor"]
    assert follow["assessment"]["live_english_decision"] == "unresolved"
    assert follow["comparison"]["live_english_row_id"] == 48104
    assert follow["comparison"]["live_english_sha256"] == "b592916ce3c51178cc313e96a714c70b23f8a136917c7620f2e5bd279e333696"
    assert follow["status"]["hold_cleared"] is False and follow["status"]["published"] is False
    provenance=d["follow_up_addenda"][-6]
    assert provenance["checkpoint_id"] == "saadi-108-s04-legacy-source-english-provenance-probe-2026-12-05"
    assert provenance["assessment"]["source_id"] == "1376 remains unresolved; neither QuranEnc's general English translation catalogue nor the Shafee3 page is linked to live row 48104 as its source."
    assert provenance["assessment"]["live_english_decision"] == "unresolved"
    assert provenance["status"]["published"] is False and provenance["status"]["hold_cleared"] is False
    iiph=d["follow_up_addenda"][-5]
    assert iiph["checkpoint_id"] == "saadi-108-s04-iiph-english-witness-2026-12-05"
    assert "Nasiruddin al-Khattab" in iiph["source_anchor"]["source"]
    assert "printed p. 458" in iiph["source_anchor"]["text_locator"]
    assert "shows it physically" in iiph["source_anchor"]["observed_english"]
    assert iiph["assessment"]["live_english_decision"] == "unresolved"
    assert "not attributed to IIPH" in iiph["assessment"]["source_id"]
    assert iiph["status"]["published"] is False and iiph["status"]["hold_cleared"] is False
    storage=d["follow_up_addenda"][-4]
    assert storage["checkpoint_id"] == "saadi-108-s04-stored-source-metadata-crosswalk-probe-2026-12-05"
    assert len(storage["checks"]) == 5
    assert "No matching source record" in storage["checks"][0]["result"]
    assert "No matching object rows" in storage["checks"][1]["result"]
    assert "No matching rows" in storage["checks"][2]["result"]
    assert "bounded" in storage["checks"][3]["result"] and "chapter_complete=false" in storage["checks"][3]["result"]
    assert "not a retained source-specific import manifest" in storage["checks"][4]["result"]
    assert storage["assessment"]["source_id"] == "The live source_url='1376' remains an unmapped legacy identifier in the inspected records."
    assert storage["status"]["live_changed"] is False and storage["status"]["hold_cleared"] is False
    assert storage["status"]["published"] is False and storage["status"]["ui_validated"] is False
    assert storage["reviewer_approval"]["independent_scholarly_review"] == "pending"
    assert len(storage["unresolved_holds"]) >= 3
    assert "does not rule out an ETL manifest" in storage["assessment"]["limitation"]
    footprint=d["follow_up_addenda"][-3]
    assert footprint["checkpoint_id"] == "saadi-108-s04-source-id-collection-footprint-2026-12-05"
    agg=footprint["live_aggregate"]
    assert agg["read_only"] is True and agg["writes"] == 0
    assert agg["source_url"] == "1376" and agg["source_name"] == "Tafsir al-Sa'di"
    assert agg["languages"]["ar"] == {"row_count":6236,"s108_rows":3}
    assert agg["languages"]["en"] == {"row_count":6236,"s108_rows":3}
    assert "not an external edition URL" in footprint["source_anchors"][0]["finding"]
    assert "does not reveal" in footprint["assessment"]["source_id"]
    assert footprint["status"]["hold_cleared"] is False and footprint["status"]["published"] is False
    assert footprint["reviewer_approval"]["independent_scholarly_review"] == "pending"
    ingest=d["follow_up_addenda"][-2]
    assert ingest["checkpoint_id"] == "saadi-108-s04-fetched-at-import-pattern-probe-2026-12-05"
    assert "one distinct timestamp" in ingest["source_anchors"][0]["finding"]
    assert "6,236 distinct timestamps" in ingest["source_anchors"][0]["finding"]
    assert "No matching lines" in ingest["source_anchors"][1]["finding"]
    assert "do not map" in ingest["assessment"]["source_id"]
    assert ingest["status"]["live_changed"] is False and ingest["status"]["hold_cleared"] is False
    assert ingest["reviewer_approval"]["independent_scholarly_review"] == "pending"
    quranenc=next(x for x in provenance["source_anchors"] if x["source"] == "QuranEnc English catalogue")
    assert quranenc["url"] == "https://quranenc.com/en/"
    shafee3=next(x for x in provenance["source_anchors"] if x["source"] == "Shafee3 digital Sūrah 108:2 page")
    assert "lines 39-41" in shafee3["locator"] and "lines 56-58" in shafee3["locator"]
    assert "does not identify" in quranenc["finding"] and "map live source_url=1376" in quranenc["finding"]
    status=d["status"]
    assert status["staged"] is True and status["reviewed"] is False
    assert status["published"] is False and status["ui_validated"] is False
    assert status["deployed"] is False and status["live_changed"] is False
    assert status["hold_cleared"] is False
    assert d["reviewer_approval"]["independent_scholarly_review"] == "pending"
    assert d["reviewer_approval"]["human_approval"] == "pending"
    assert len(d["unresolved_holds"]) >= 3

def main():
    d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    validate(d)
    rejected=0
    for mutate in (
        lambda x: x["preflight"].update(active_holds=47),
        lambda x: x["status"].update(live_changed=True),
        lambda x: x["status"].update(published=True),
        lambda x: x["assessment"].update(english_antecedent="resolved"),
        lambda x: x["source_anchors"][1].update(observed_arabic="وتنقله"),
        lambda x: x["follow_up_addenda"][-5]["assessment"].update(live_english_decision="resolved"),
        lambda x: x["follow_up_addenda"][-5]["status"].update(hold_cleared=True),
        lambda x: x["follow_up_addenda"][-5]["assessment"].update(source_id="mapped_to_quranenc"),
        lambda x: x["follow_up_addenda"][-5]["status"].update(published=True),
        lambda x: x["follow_up_addenda"][-5]["assessment"].update(source_id="mapped_to_iiph"),
        lambda x: x["follow_up_addenda"][-5]["assessment"].update(live_english_decision="resolved"),
        lambda x: x["preflight"]["qurtubi_pr_470"].update(source_url_671="url"),
        lambda x: x["follow_up_addenda"][-4]["checks"][0].update(result="mapping found"),
        lambda x: x["follow_up_addenda"][-5]["assessment"].update(source_id="mapped_to_iiph"),
        lambda x: x["follow_up_addenda"][-5]["status"].update(hold_cleared=True),
        lambda x: x["follow_up_addenda"][-4]["reviewer_approval"].update(independent_scholarly_review="approved"),
        lambda x: x["follow_up_addenda"][-3]["live_aggregate"]["languages"]["ar"].update(row_count=0),
        lambda x: x["follow_up_addenda"][-3]["live_aggregate"]["languages"]["en"].update(s108_rows=4),
        lambda x: x["follow_up_addenda"][-3]["live_aggregate"].update(source_url="https://source"),
        lambda x: x["follow_up_addenda"][-1]["status"].update(hold_cleared=True),
        lambda x: x["follow_up_addenda"][-3]["source_anchors"][0].update(finding="mapped to edition"),
        lambda x: x["follow_up_addenda"][-3]["assessment"].update(source_id="mapped"),
        lambda x: x["follow_up_addenda"][-3]["status"].update(hold_cleared=True),
        lambda x: x["follow_up_addenda"][-3]["status"].update(published=True),
        lambda x: x["follow_up_addenda"][-1]["assessment"].update(english_antecedent="resolved"),
        lambda x: x["follow_up_addenda"][-1]["assessment"].update(force="proven"),
        lambda x: x["follow_up_addenda"][-1]["status"].update(hold_cleared=True),
        lambda x: x["follow_up_addenda"][-1]["reviewer_approval"].update(independent_scholarly_review="approved"),
    ):
        bad=copy.deepcopy(d); mutate(bad)
        try: validate(bad)
        except (AssertionError, KeyError): rejected += 1
    assert rejected == 28
    print("PASS: S04 printed form is source-anchored; English antecedent and variant remain held; 28 unsafe mutations rejected.")
if __name__ == "__main__":
    main()
