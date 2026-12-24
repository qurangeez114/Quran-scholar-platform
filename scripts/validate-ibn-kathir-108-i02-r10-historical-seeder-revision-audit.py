#!/usr/bin/env python3
"""Validate the 2026-12-11 Ibn Kathir historical seeder-lineage checkpoint."""
import json
from pathlib import Path

PATH = Path("data/tafsir/staging/ibn-kathir-108-i02-r10-historical-seeder-revision-audit-2026-12-11.json")
data = json.loads(PATH.read_text(encoding="utf-8"))

assert data["schema_version"] == "quranhikma-ibn-kathir-108-i02-r10-seeder-lineage-audit-v1"
assert data["checkpoint_id"] == "ibn-kathir-108-i02-r10-historical-seeder-revision-audit-2026-12-11"
assert data["target"]["live_row_id"] == 48457
assert data["baseline"]["source_claims"] == 74
assert data["baseline"]["active_holds"] == 48
assert data["baseline"]["ibn_kathir_claims"] == 15
assert data["baseline"]["ibn_kathir_active_scholar_holds"] == 8
assert data["baseline"]["ibn_kathir_resolved_holds"] == 0
assert data["source_anchors"]["live_row_readback"]["source_url"] is None
assert data["source_anchors"]["live_row_readback"]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert data["source_anchors"]["historical_comparison"]["exact_content_match"] is False
assert data["source_anchors"]["historical_comparison"]["first_difference_utf16_index"] == 928
assert data["source_anchors"]["historical_comparison"]["upstream_only_marker_at_difference"] == "[[المسند (٣/١٠٢)]]"
assert data["source_anchors"]["historical_comparison"]["live_has_that_marker_at_difference"] is False
assert data["source_anchors"]["historical_comparison"]["upstream_revision_content_length_after_outer_trim"] > data["source_anchors"]["live_row_readback"]["content_length"]
assert ".strip()" in data["source_anchors"]["tracked_seeder"]["fetch_transform"]
assert "without internal normalization" in data["source_anchors"]["tracked_seeder"]["fetch_transform"]
assert "assigns content=text" in data["source_anchors"]["tracked_seeder"]["fetch_transform"]
assert data["finding"]["classification"] == "historical direct-source candidate disconfirmed; actual ingestion lineage unresolved"
assert data["statuses"] == {
    "staged": True,
    "independently_reviewed": False,
    "human_approved": False,
    "published": False,
    "ui_validated": False,
    "live_write_performed": False,
    "deployment_claimed": False,
}
assert data["approval"]["review_status"] == "pending"
assert len(data["unresolved_holds"]) == 4
assert any("48 Chapter 108 active holds remain" in x for x in data["unresolved_holds"])
assert any("8 active / 0 resolved" in x for x in data["unresolved_holds"])
assert "SELECT-only" in " ".join(data["actions"])
assert data["repository_path_screen"]["main_sha"] == data["preflight"]["main_sha"]
assert "No second tracked repository file" in data["repository_path_screen"]["finding"]
assert "manual, external, untracked, or deleted" in data["repository_path_screen"]["limit"]
assert not any("import path" in item.get("role", "") and item["path"] != "seed_ibn_kathir_arabic.py" for item in data["repository_path_screen"]["candidate_paths"])
print("PASS: historical seeder mismatch is evidenced; provenance remains unresolved and all review/publication holds are preserved.")
