#!/usr/bin/env python3
"""Validate T62 catalog/access limits; no network or database access."""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q04i-edition-record-access-boundary-2026-11-30.json"
d = json.loads(p.read_text(encoding="utf-8"))
assert d["target"]["claim_id"] == "108-Q04I"
assert (d["preflight"]["closure_matrix"]["claims"], d["preflight"]["closure_matrix"]["active_holds"], d["preflight"]["closure_matrix"]["cleared_holds"]) == (74, 48, 0)
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["preflight"]["qurtubi"]["active_holds"] == 8
q = d["source_records"]["quranpedia_14565"]
assert "number of parts 1" in q["metadata"]
assert "volumes 1 through 28" in q["linked_files"]
assert "unsupported application/msword" in q["access_attempt"]
k = d["source_records"]["ketabonline"]
assert "20 parts" in k["metadata"] and "1384/1964" in k["metadata"]
assert "inaccessible" in k["access_attempt"]
assert "not sufficiently uniform" in d["assessment"]["supported"]
assert "not a finding" in d["assessment"]["caution"]
assert "remains unnamed" in d["assessment"]["q04i_boundary"]
assert d["assessment"]["legacy_source_id"].endswith("not mapped to any catalog or edition.")
assert d["live_read_only"]["writes"] == 0
assert (d["live_read_only"]["tafsir_entries_sura_108"], d["live_read_only"]["tafsir_accuracy_analysis_sura_108"]) == (27,0)
assert [(x["id"], x["md5"], x["source_url"]) for x in d["live_read_only"]["qurtubi_rows"]] == [
 (13239,"d813e9174d86a6f60a76cb2d88d67a0c","671"),
 (38030,"a2ed72b9348cbf3c4fbcfff5e7567bb7","671")]
s=d["status"]
assert (s["active_holds"],s["cleared_holds"],s["qurtubi_active_holds"],s["q04i"]) == (48,0,8,"held")
assert all(s[k] is False for k in ("reviewed","published","live_changed","ui_validated","chapter_complete"))
print("PASS: T62 preserves catalog/access limits and Q04I hold; no edition mapping or live change inferred.")
