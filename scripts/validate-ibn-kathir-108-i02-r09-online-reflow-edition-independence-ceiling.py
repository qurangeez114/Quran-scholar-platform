#!/usr/bin/env python3
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "data/tafsir/staging/ibn-kathir-108-i02-r09-online-reflow-edition-independence-ceiling-2026-12-16.json"


def validate(data):
    assert data["schema_version"].endswith("online-reflow-edition-independence-ceiling-v1")
    scope = data["scope"]
    assert scope["surah"] == 108
    assert scope["claim_id"] == "108-I02"
    assert scope["route_id"] == "I02-R09"
    assert scope["subclaim_id"] == "I02-R09-ONLINE-REFLOW-EDITION-INDEPENDENCE"
    preflight = data["preflight"]
    assert preflight["claims_total"] == 74
    assert preflight["active_holds"] == 48
    assert preflight["advance_to_surah_107"] is False
    assert preflight["conflicting_r09_pr_found"] is False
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
    second = data["identified_second_edition"]
    assert second["edition"] == "Second Edition, July 2003"
    assert second["isbn"] == "9960-892-92-1"
    assert second["cataloged_pages"] == 664
    assert second["printed_page"] == 608
    assert second["footnote"] == "Al-Bukhari no. 4946."
    reflow = data["online_reflow_witness"]
    assert reflow["pdf_sha256"] == "65ecc2fc6898ae8db4f93078d7ee897b8a752239178e56571a739821c4d12d84"
    assert reflow["pdf_pages"] == 479
    assert reflow["pdf_page"] == 448
    assert reflow["visible_footer"] == "www.islambasics.com"
    assert reflow["visible_footnote"] == "Al-Bukhari no. 4946."
    assert reflow["provenance_result"].endswith("not an independent publisher edition witness.")
    web = data["islambasics_web_witness"]
    assert web["normalized_page_text_length"] == 32156
    assert web["matching_locator"] == "Al-Bukhari no. 4946."
    assert "must not be counted as two independent" in web["relationship"]
    first = data["first_edition_catalog_lead"]
    assert first["year"] == 2000
    assert first["edition"] == "First edition, September 2000"
    assert first["isbn"] == "9960892921"
    assert first["cataloged_pages"] == 696
    assert first["inspection_result"].startswith("No accessible page image")
    assert first["effect"].startswith("Do not assign")
    finding = data["finding"]
    assert finding["classification"] == "online_reflow_not_independent_print_edition_witness"
    assert "not a second independent print witness" in finding["source_confirmed_observation"]
    assert finding["live_fidelity_effect"].startswith("No production correction is proposed")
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
        (("finding", "classification"), "independent_first_edition_witness"),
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
