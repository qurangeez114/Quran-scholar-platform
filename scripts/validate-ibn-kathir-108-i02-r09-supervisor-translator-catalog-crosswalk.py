#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-supervisor-translator-catalog-crosswalk-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("supervisor-translator-catalog-crosswalk-v1")
    scope = data["scope"]
    assert scope["surah"] == 108
    assert scope["claim_id"] == "108-I02"
    assert scope["route_id"] == "I02-R09"
    assert scope["subclaim_id"] == "I02-R09-SUPERVISOR-TRANSLATOR-CATALOG-CROSSWALK"
    preflight = data["preflight"]
    assert preflight["claims_total"] == 74
    assert preflight["active_holds"] == 48
    assert preflight["advance_to_surah_107"] is False
    assert preflight["conflicting_r09_pr_found"] is False
    assert preflight["pr_541_reviews"] == 0
    assert preflight["blocker_matrix_blob"] == "c867554bad096b2c3c66cd4d55266ef58929f42d"
    assert preflight["closure_readiness_blob"] == "a11c785d921c8f34b96fc8d4403a05d316800165"
    live = data["live_readback"]
    assert live["mode"] == "SELECT-only"
    assert live["project_id"] == "ylosytbxpzxzwfzjpaej"
    assert live["english_ids"] == [11079, 11080, 11081]
    assert live["legacy_source_key"] == "774"
    assert live["content_length_each"] == 8683
    assert live["content_md5_each"] == "5593d647a3c023779db6fe6b778325e5"
    assert live["locator_4946_position_each"] == 0
    assert live["locator_4964_position_each"] == 0
    assert live["database_writes"] == 0
    google = data["google_books_catalog"]
    assert google["volume_id"] == "JfDXAAAAMAAJ"
    assert google["year"] == 2000
    assert google["cataloged_pages"] == 696
    assert google["find_in_library_oclc_link"] == "46570044"
    assert google["displayed_isbn_10"] == "1591440211"
    assert google["catalog_boundary"].endswith("its footnote.")
    worldcat = data["worldcat_catalog"]
    assert worldcat["oclc_number"] == "46570044"
    assert worldcat["edition"] == "1st ed"
    assert worldcat["publisher"] == "Darussalam"
    assert worldcat["year"] == 2000
    peer = data["peer_reviewed_role_witness"]
    assert peer["doi"] == "10.1080/09596410.2019.1603414"
    assert peer["year"] == 2019
    assert len(peer["source_observations"]) == 3
    assert "tentative" in peer["method_limit_from_article"]
    roles = data["role_model"]
    assert roles["author_of_tafsir"] == "Ibn Kathir"
    assert roles["supervisory_role"] == "Safi al-Rahman Mubarakpuri"
    assert roles["live_digital_resource_role"].startswith("unresolved")
    assert roles["forbidden_assimilation"].startswith("Do not label Mubarakpuri as sole translator")
    finding = data["finding"]
    assert finding["classification"] == "supervisor_translator_and_embedded_translation_layers_separated"
    assert "supervised by Mubarakpuri" in finding["source_confirmed_observation"]
    assert finding["live_fidelity_effect"].startswith("No live author")
    assert finding["hold_effect"].endswith("clear no hold.")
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
        (("preflight", "active_holds"), 47),
        (("role_model", "supervisory_role"), "sole translator"),
        (("role_model", "live_digital_resource_role"), "verified first edition"),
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
