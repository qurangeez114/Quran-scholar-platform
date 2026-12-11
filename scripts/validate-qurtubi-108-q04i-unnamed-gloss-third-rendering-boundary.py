#!/usr/bin/env python3
"""Offline guard for T65 Q04I third-rendering attribution/provenance boundary."""
import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data/tafsir/staging/qurtubi-108-q04i-unnamed-gloss-third-rendering-boundary-2026-11-30.json"
d = json.loads(path.read_text(encoding="utf-8"))
assert d["target"]["claim_id"] == "108-Q04I"
assert d["preflight"]["closure_matrix"]["claims"] == 74
assert d["preflight"]["closure_matrix"]["active_holds"] == 48
assert d["preflight"]["closure_matrix"]["cleared_holds"] == 0
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["preflight"]["qurtubi"]["active_holds"] == 8
nyu = d["sources"]["nyu_first_edition_scan"]
assert "first edition" in nyu["edition"]
assert "printed p.217" in nyu["locator"]
shamela = d["sources"]["shamela_second_edition_transcription"]
assert "second edition" in shamela["edition"]
assert "printed p.217" in shamela["locator"]
extra = d["sources"]["additional_pdf_text"]
assert extra["locator"] == "PDF text labels this passage page 124"
assert "not identified" in extra["edition"]
assert "unknown" in extra["reading_note"]
lim = d["assessment"]["limitations"]
assert "not treated as a physical print scan" in lim
assert "independent textual witness" in lim
assert "does not print a named authority" in d["assessment"]["supported"]
assert "No searched witness newly names" in d["assessment"]["attribution"]
assert d["assessment"]["live_scope"].find("source_url=671") >= 0
live = d["live_read_only"]
assert (live["tafsir_entries_total"],live["surah108_entries"],live["tafsir_accuracy_analysis_total"],live["surah108_accuracy_rows"]) == (54992,27,331,0)
assert live["arabic_md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
assert live["english_md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
assert live["source_url"] == "671"
s = d["status"]
assert (s["active_holds"],s["cleared_holds"],s["qurtubi_active_holds"],s["q04i"]) == (48,0,8,"held")
assert all(s[k] is False for k in ("reviewed","published","live_changed","ui_validated","chapter_complete"))
print("PASS: T65 preserves the third-rendering limit and does not infer attribution, provenance, or hold clearance.")
