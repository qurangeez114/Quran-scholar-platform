#!/usr/bin/env python3
"""Validate the bounded Arabic/English route-coverage observation for Ibn Kathir 108:1."""
import json
from pathlib import Path

data = json.loads(Path("data/tafsir/staging/ibn-kathir-108-i02-r10-english-route-coverage-boundary-2026-12-11.json").read_text(encoding="utf-8"))
assert data["checkpoint_id"] == "ibn-kathir-108-i02-r10-english-route-coverage-boundary-2026-12-11"
assert data["preflight"]["baseline"] == {
    "claims": 74, "active_holds": 48, "ibn_kathir_claims": 15,
    "ibn_kathir_active_holds": 8, "ibn_kathir_resolved": 0
}
rows = data["source_anchors"]["live_rows"]
assert rows["arabic"]["id"] == 48457 and rows["english"]["id"] == 11079
assert rows["arabic"]["source_url"] is None and rows["english"]["source_url"] == "774"
assert rows["arabic"]["md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert rows["english"]["md5"] == "5593d647a3c023779db6fe6b778325e5"
assert rows["english"]["source_name"] == "Tafsir Ibn Kathir (abridged)"
lookup = data["source_anchors"]["legacy_source_id_lookup"]
assert lookup["access"] == "SELECT only"
assert "No matching rows" in lookup["result"]
assert "does not resolve numeric source_url 774" in lookup["interpretation"]
assert any("did not map legacy ID 774" in h for h in data["unresolved_holds"])
public = data["source_anchors"]["public_english_witness_comparison"]
assert public["locator"] == "Quran.com display, Ibn Kathir (Abridged), group 108:1–108:3"
assert "does not resolve legacy ID 774" in public["limitation"]
sequence = public["sequence_boundary"]
assert "Then Allah says" in sequence["live_row_11079"]
assert "lines 82–83" in sequence["public_witness"]
assert "does not prove" in sequence["inference_limit"]
assert "does not resolve legacy ID 774" in public["limitation"]
assert "explicitly labelled abridged" in data["finding"]["classification"]
assert "not a translation error verdict" in data["finding"]["limit"]
route = data["source_anchors"]["arabic_route"]
for name in ("أبو كريب", "وكيع", "سفيان", "إسرائيل", "أبي إسحاق", "أبي عبيدة", "عائشة"):
    assert name in route["wording_anchor"]
eng = data["source_anchors"]["english_search"]
assert eng["found_in_row"] is False
assert eng["ibn_jarir_occurrences"] == 1
assert "preceding hadith" in eng["occurrence_context"]
assert data["finding"]["classification"].endswith("not adjudicated as mistranslation")
assert "not a translation error verdict" in data["finding"]["limit"]
assert data["statuses"] == {
    "staged": True, "independent_reviewed": False, "human_approved": False,
    "published": False, "ui_validated": False, "live_write_performed": False,
    "holds_cleared": 0, "deployed": False
}
qul = data["source_anchors"]["qul_resource_access"]
assert qul["arabic_resource"]["version"] == "1742144730"
assert qul["english_resource"]["version"] == "1763643754"
assert "does not name edition" in qul["arabic_resource"]["access"]
assert "redirected to QUL sign-in" in qul["download_attempt"]["result"]
assert "no row-to-resource identity comparison was made" in qul["implication"]
live_route = data["source_anchors"]["normalization_aware_live_route_recheck"]
assert live_route["row_id"] == 48457
assert "translate Arabic vowel marks" in live_route["normalization"]
assert "وقال ابن جرير: حدثنا أبو كريب" in live_route["observed_span"]
assert "إسرائيل" in live_route["observed_span"] and "أبي عبيدة" in live_route["observed_span"]
assert "distinct Ibn Humayd/Yaqub al-Qummi report" in live_route["following_boundary"]
assert "No variant or authenticity judgment" in live_route["significance"]
assert "no print scan inspected" in live_route["limit"]
api = data["source_anchors"]["qul_api_status"]
assert api["url"] == "https://qul.tarteel.ai/docs/api"
assert "coming soon/not available" in api["observed"]
assert "No public API route can be used" in api["implication"]
assert len(data["unresolved_holds"]) == 9
edition = data["source_anchors"]["edition_scan_candidate"]
assert edition["catalog_witness"]["status"].startswith("edition candidate cataloged")
assert "1420/1999" in edition["catalog_witness"]["displayed_metadata"]
assert "volume 8" in edition["catalog_witness"]["displayed_metadata"]
scan = edition["volume_8_scan"]
assert scan["url"] == "https://archive.org/download/FP43005/tqa8.pdf"
assert "not accessible/internal error" in scan["attempted"]
assert "no page-level" in scan["result"]
item_page = scan["item_page_attempt"]
assert item_page["url"] == "https://archive.org/details/FP43005"
assert "not accessible/internal error" in item_page["result"]
assert "no scan contents inspected" in item_page["interpretation"]
assert any("could not be inspected" in h for h in data["unresolved_holds"])
assert len(data["unresolved_holds"]) == 9
print("PASS: abridged-witness route coverage boundary is explicit; no translation verdict, edition identification, or hold clearance is asserted.")
