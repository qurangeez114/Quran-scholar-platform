#!/usr/bin/env python3
"""Validate the staged Q06 Rafed witness without promoting it to edition proof."""
import copy
import json
from pathlib import Path

ARTIFACT = Path(__file__).resolve().parents[1] / (
    "data/tafsir/staging/"
    "qurtubi-108-2-rafed-volume4-report-quote-edition-boundary-2026-12-05.json"
)


def validate(d):
    assert d["target"]["claim_id"] == "108-Q06"
    assert d["target"]["surah"] == 108 and d["target"]["aya"] == 2
    assert d["target"]["status"] == "staged_unreviewed"
    matrix = d["preflight"]["chapter_blocker_matrix"]
    assert (matrix["claims"], matrix["active_holds"], matrix["cleared_holds"]) == (74, 48, 0)
    ready = d["preflight"]["six_scholar_readiness"]
    assert ready["publication_ready_rows"] == 0 and ready["complete_scholars"] == 0
    assert ready["incomplete_scholars"] == 6 and ready["qurtubi_active_holds"] == 8
    assert ready["publication_ready"] is False and ready["chapter_complete"] is False
    assert ready["advance_to_surah_107"] is False
    live = d["preflight"]["live_read_only"]
    assert live["project_id"] == "ylosytbxpzxzwfzjpaej"
    assert live["qurtubi_108_2_ar"]["source_url"] == "671"
    assert live["qurtubi_108_2_en"]["source_url"] == "671"
    assert live["qurtubi_108_2_ar"]["content_md5"] == "3d2217a0c2f75f6efc3f01b0b64c41cd"
    assert live["qurtubi_108_2_en"]["content_md5"] == "3ed8c6131721eb40bfd56416ad88be28"
    rafed = next(x for x in d["source_anchors"] if x["id"] == "rafed_al_bajawi_volume4_text_witness")
    assert rafed["image_inspected"] is False
    assert "edition_identity" in rafed
    assert d["finding"]["source_url_671_mapped"] is False
    assert "UNRESOLVED" in d["finding"]["edition_relationship"]
    assert "UNRESOLVED" in d["finding"]["printed_page_crosswalk"]
    action = d["action"]
    assert action["staged_only"] is True
    assert action["live_rows_changed"] is False and action["sql_executed"] is False
    assert action["holds_cleared"] == 0
    assert action["independent_review"] == "pending" and action["human_approval"] == "pending"
    assert action["published"] is False and action["ui_validated"] is False and action["deployed"] is False
    assert len(d["unresolved_holds"]) == 8
    pr = d["pull_request"]
    assert pr["number"] == 470 and pr["state"] == "open" and pr["draft"] is True and pr["merged"] is False


def main():
    d = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    validate(d)
    mutations = []
    for path, value in [
        (("preflight", "chapter_blocker_matrix", "cleared_holds"), 1),
        (("action", "holds_cleared"), 1),
        (("action", "live_rows_changed"), True),
        (("action", "sql_executed"), True),
        (("action", "published"), True),
        (("action", "deployed"), True),
        (("finding", "source_url_671_mapped"), True),
        (("pull_request", "merged"), True),
        (("source_anchors", 0, "image_inspected"), True),
    ]:
        x = copy.deepcopy(d)
        target = x
        for key in path[:-1]:
            target = target[key]
        target[path[-1]] = value
        mutations.append(x)
    rejected = 0
    for x in mutations:
        try:
            validate(x)
        except AssertionError:
            rejected += 1
    assert rejected == len(mutations), f"rejected {rejected}/{len(mutations)} unsafe mutations"
    print(f"PASS: Q06 Rafed text witness staged; {rejected} unsafe promotion/write mutations rejected")


if __name__ == "__main__":
    main()
