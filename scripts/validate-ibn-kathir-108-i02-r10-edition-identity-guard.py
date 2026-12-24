#!/usr/bin/env python3
"""Validate edition identity and no-substitution boundaries for Ibn Kathir R10."""
import json
from pathlib import Path

data = json.loads(Path("data/tafsir/staging/ibn-kathir-108-i02-r10-edition-identity-guard-2026-12-11.json").read_text(encoding="utf-8"))
assert data["checkpoint_id"] == "ibn-kathir-108-i02-r10-edition-identity-guard-2026-12-11"
assert data["preflight"]["baseline"] == {
    "source_claims": 74, "active_holds": 48, "ibn_kathir_claims": 15,
    "ibn_kathir_active_holds": 8, "ibn_kathir_resolved": 0
}
target = data["source_anchors"]["target_edition"]
alternate = data["source_anchors"]["alternate_digital_edition"]
assert target["editor"] == "Sami ibn Muhammad al-Salama"
assert target["publisher"] == "Dar Taybah"
assert target["edition"] == 2 and target["publication"] == "1420/1999"
assert alternate["title"] == "Tafsir Ibn Kathir — edition of Awlad al-Sheikh"
assert alternate["publisher"] == "Mu'assasat Qurtuba / Maktabat Awlad al-Sheikh"
assert alternate["edition"] == "1st, 1421/2000"
assert "Not the Dar Taybah" in alternate["bibliographic_difference"]
assert "not a substitute witness" in alternate["use"]
assert any("No text from the alternate edition is imported" in item for item in data["finding"]["supported"])
assert data["source_anchors"]["live_row"]["id"] == 48457
assert data["source_anchors"]["live_row"]["source_url"] is None
assert data["source_anchors"]["live_row"]["md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert data["source_anchors"]["accuracy_analysis"]["row_count"] == 0
assert data["status"] == {
    "staged": True, "independent_reviewed": False, "human_approved": False,
    "published": False, "ui_validated": False, "live_write_performed": False,
    "holds_cleared": 0, "deployed": False
}
assert len(data["unresolved_holds"]) == 4
print("PASS: alternate edition remains separate; target edition and live-row provenance stay held.")
