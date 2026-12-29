#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-authorial-note-editorial-locator-boundary-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("authorial-note-editorial-locator-boundary-v1")
    scope = data["scope"]
    assert scope["surah"] == 108
    assert scope["claim_id"] == "108-I02"
    assert scope["route_id"] == "I02-R09"
    assert scope["subclaim_id"] == "I02-R09-AUTHORIAL-WORDING-NOTE-VS-EDITORIAL-LOCATOR"
    preflight = data["preflight"]
    assert preflight["blocker_matrix"]["claims"] == 74
    assert preflight["blocker_matrix"]["active_holds"] == 48
    assert preflight["closure_readiness"]["active_holds"] == 48
    assert preflight["closure_readiness"]["advance_to_surah_107"] is False
    assert preflight["conflicting_r09_pr_found"] is False
    assert preflight["related_r10_scope_excluded"] is True
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["project_id"] == "ylosytbxpzxzwfzjpaej"
    assert len(live["english_rows"]) == 3
    assert all(row["source_url"] == "774" for row in live["english_rows"])
    assert all(row["content_length"] == 8683 for row in live["english_rows"])
    assert all(row["content_md5"] == "5593d647a3c023779db6fe6b778325e5" for row in live["english_rows"])
    assert live["locator_4946_position_each"] == 0
    assert live["locator_4964_position_each"] == 0
    assert live["database_writes"] == 0
    english = data["darussalam_english_witness"]
    assert english["printed_page"] == 608
    assert english["main_text_note"] == "This is the wording of Al-Bukhari."
    assert english["footnote"] == "Al-Bukhari no. 4946."
    arabic = data["arabic_critical_edition_witness"]
    assert arabic["publisher"] == "Muassasat Qurtuba"
    assert arabic["edition"] == "First edition, 1421 AH / 2000 CE"
    assert arabic["isbn"] == "977-5234-33-6"
    assert arabic["pdf_sha256"] == "c2255e03d73dc82ddac14559c26ae6d0a5731da7916194477648e3d9a5c9979a"
    assert arabic["pdf_page"] == 476
    assert arabic["printed_page"] == 476
    assert arabic["main_text_arabic"] == "وهذا لفظ البخاري رحمه الله"
    assert arabic["editorial_footnote_number"] == 4
    assert "4964" in arabic["editorial_footnote_locator"]
    analysis = data["attribution_analysis"]
    assert analysis["collector"] == "al-Bukhari"
    assert analysis["reporter"] == "Anas ibn Malik"
    assert analysis["quoted_speaker"] == "the Prophet"
    assert analysis["route"] == ["Adam", "Shayban", "Qatada", "Anas ibn Malik"]
    assert "edition-specific scholarly apparatus" in analysis["locator_voice"]
    assert analysis["certainty_limit"].endswith("not an autograph-level authorship determination.")
    finding = data["finding"]
    assert finding["classification"] == "authorial_note_editorial_locator_boundary_source_confirmed"
    assert "does not constitute a Darussalam erratum" in finding["effect_on_previous_conflict"]
    assert finding["live_fidelity_effect"].endswith("no numeric locator to correct.")
    assert finding["hold_effect"].endswith("clear no chapter hold.")
    status = data["status"]
    assert status["stage"] == "staged"
    assert status["reviewed"] is False
    assert status["independent_scholarly_review"] == "pending"
    assert status["human_approval"] == "pending"
    assert status["published"] is False
    assert status["deployed"] is False
    assert status["ui_validated"] is False
    assert status["holds_cleared"] == 0
    assert status["source_lineage_hold"] == "active"
    assert status["r09_omission_policy_hold"] == "active"
    assert status["printed_locator_conflict"] == "active"


def assert_unsafe_mutations_fail(data):
    mutations = [
        (("preflight", "blocker_matrix", "active_holds"), 47),
        (("finding", "effect_on_previous_conflict"), "Darussalam erratum confirmed"),
        (("status", "reviewed"), True),
        (("status", "holds_cleared"), 1),
        (("status", "published"), True),
    ]
    for path, value in mutations:
        changed = copy.deepcopy(data)
        target = changed
        for key in path[:-1]:
            target = target[key]
        target[path[-1]] = value
        try:
            validate(changed)
        except AssertionError:
            continue
        raise AssertionError(f"unsafe mutation unexpectedly passed: {path}={value!r}")


def main():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    validate(data)
    assert_unsafe_mutations_fail(data)
    print(f"PASS {PATH}")


if __name__ == "__main__":
    main()
