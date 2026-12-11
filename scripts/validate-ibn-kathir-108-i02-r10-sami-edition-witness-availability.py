#!/usr/bin/env python3
"""Validate the bounded source-availability checkpoint for Ibn Kathir 108-I02-R10."""
import json
from pathlib import Path

path = Path("data/tafsir/staging/ibn-kathir-108-i02-r10-sami-edition-witness-availability-2026-12-11.json")
data = json.loads(path.read_text(encoding="utf-8"))

assert data["checkpoint_id"] == "ibn-kathir-108-i02-r10-sami-edition-witness-availability-2026-12-11"
assert data["target"]["row_id"] == 48457
assert data["preflight"]["baseline"] == {
    "source_claims": 74,
    "active_holds": 48,
    "ibn_kathir_claims": 15,
    "ibn_kathir_active_holds": 8,
    "ibn_kathir_resolved": 0,
}
bib = data["source_anchors"]["bibliographic_witness"]["catalog_observed"]
assert bib["editor"] == "Sami ibn Muhammad al-Salama"
assert bib["publisher"] == "Dar Taybah"
assert bib["publication"] == "1420/1999"
assert bib["volume_count"] == 8
assert "57" in bib["volume_8_scope"] and "114" in bib["volume_8_scope"]
assert data["source_anchors"]["bibliographic_witness"]["scan_link_from_catalog"].endswith("/tqa8.pdf")
assert data["source_anchors"]["bibliographic_witness"]["access_result"].startswith("Web reader could not open")
assert data["source_anchors"]["digital_edition_witness"]["access_result"].startswith("Catalog confirms")
assert "not verified against the physical scan" in data["source_anchors"]["candidate_locator_from_existing_readiness"]
assert data["source_anchors"]["live_row"]["source_url"] is None
assert data["source_anchors"]["live_row"]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert data["finding"]["classification"] == "edition witness identified; page-level comparison blocked by inaccessible scan/DOC"
assert data["status"] == {
    "staged": True,
    "independent_reviewed": False,
    "human_approved": False,
    "published": False,
    "ui_validated": False,
    "live_write_performed": False,
    "holds_cleared": 0,
    "deployed": False,
}
assert len(data["unresolved_holds"]) == 4
assert "SELECT only" in " ".join(data["actions"])
print("PASS: edition metadata recorded; no page-level match or provenance is claimed; all holds remain.")
