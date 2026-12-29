#!/usr/bin/env python3
"""Validate the staged Ibn Kathir 108 whole-surah segmentation checkpoint."""
import json
from pathlib import Path

CHECKPOINT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-dartayyiba-qul-whole-surah-segmentation-boundary-2026-12-13.json"

data = json.loads(CHECKPOINT.read_text(encoding="utf-8"))
assert data["checkpoint_id"] == "ibn-kathir-108-i02-dartayyiba-qul-whole-surah-segmentation-boundary-2026-12-13"
assert data["baseline"]["source_level_claims"] == 74
assert data["baseline"]["active_holds"] == 48
assert data["baseline"]["resolved_holds"] == 0
assert data["baseline"]["ibn_kathir_active_holds"] == 8
assert data["baseline"]["ibn_kathir_resolved_holds"] == 0
arabic = data["live_readback"]["ibn_kathir_arabic"]
english = data["live_readback"]["ibn_kathir_english_abridged"]
assert [row["aya"] for row in arabic] == [1, 2, 3]
assert len({row["content_md5"] for row in arabic}) == 1
assert len({row["chars"] for row in arabic}) == 1
assert all(row["source_url"] is None for row in arabic)
assert [row["aya"] for row in english] == [1, 2, 3]
assert len({row["content_md5"] for row in english}) == 1
assert len({row["chars"] for row in english}) == 1
assert all(row["source_url"] == "774" for row in english)
assert data["live_readback"]["accuracy_analysis_rows_for_sura_108"] == 0
assert data["status"]["staged"] is True
assert data["status"]["independently_reviewed"] is False
assert data["status"]["human_approval"] == "pending"
assert data["status"]["published"] is False
assert data["status"]["ui_validated"] is False
assert data["status"]["live_changed"] is False
assert data["status"]["holds_cleared"] == 0
assert data["global_equb_related"] is False
print("PASS: whole-surah segmentation checkpoint preserves read-only evidence and unresolved review status.")
