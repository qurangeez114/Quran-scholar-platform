#!/usr/bin/env python3
"""Validate T61 edition-boundary evidence; no network or database access."""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q04i-quranpedia-edition-labeled-variant-2026-11-30.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["target"]["claim_id"] == "108-Q04I"
assert d["preflight"]["latest_observed_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert (d["preflight"]["closure_matrix"]["claims"], d["preflight"]["closure_matrix"]["active_holds"], d["preflight"]["closure_matrix"]["cleared_holds"]) == (74,48,0)
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["preflight"]["qurtubi"]["active_holds"] == 8
q = d["source_access"]["edition_labeled_digital_witness"]
assert "second edition" in q["metadata_anchor"]
assert "Ahmad al-Barduni" in q["metadata_anchor"] and "Ibrahim Atfish" in q["metadata_anchor"]
assert "216-217" in q["text_anchors"]
assert "دلك علي" in q["tenth_view"] and "قطعك عما سواي" in q["tenth_view"]
assert "وعنه" in q["eleventh_view"]
assert "not an inspected facsimile" in q["scope"]
cat = d["source_access"]["catalog_record"]
assert "1384/1964" in cat["metadata_anchor"] and "no second-edition scan page was retrieved" in cat["limit"]
assert "Metadata only" in d["source_access"]["catalog_crosscheck"]["limit"]
nyu = d["source_access"]["comparison_witnesses"][1]
assert "دال على قطعك عما سواه" in nyu["tenth_view"]
assert "why the wording differs" in d["assessment"]["interpretation"]
assert "Do not infer a tenth-view originator" in d["assessment"]["attribution_boundary"]
assert d["assessment"]["unresolved"].startswith("Q04I stays held")
assert d["live_read_only"]["writes"] == 0
assert (d["live_read_only"]["tafsir_entries_sura_108"], d["live_read_only"]["tafsir_accuracy_analysis_sura_108"]) == (27, 0)
rows = d["live_read_only"]["rows"]
assert [(r["id"], r["md5"], r["source_url"]) for r in rows] == [
    (13239, "d813e9174d86a6f60a76cb2d88d67a0c", "671"),
    (38030, "a2ed72b9348cbf3c4fbcfff5e7567bb7", "671"),
]
s = d["status"]
assert (s["active_holds"], s["cleared_holds"], s["qurtubi_active_holds"], s["q04i"]) == (48, 0, 8, "held")
assert all(s[k] is False for k in ("reviewed", "published", "live_changed", "ui_validated", "chapter_complete"))
print("PASS: T61 records the edition-labeled digital variant with physical-edition and attribution limits; all 48 holds remain active.")
