#!/usr/bin/env python3
"""Validate the Q04I al-Mawardi citation-scope checkpoint without touching live data."""
import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"data/tafsir/staging/qurtubi-108-q04i-mawardi-citation-scope-check-2026-11-29.json"
d=json.loads(p.read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "qurtubi-108-q04i-mawardi-citation-scope-check-2026-11-29"
assert d["target"]["claim_id"] == "108-Q04I"
assert d["preflight"]["closure_matrix"]["claims"] == 74
assert d["preflight"]["closure_matrix"]["active_holds"] == 48
assert d["preflight"]["closure_matrix"]["cleared_holds"] == 0
assert d["preflight"]["closure_readiness"]["publication_ready"] is False
assert d["live_read_only"]["writes"] == 0
assert d["live_read_only"]["tafsir_entries_sura_108"] == 27
assert d["live_read_only"]["tafsir_accuracy_analysis_sura_108"] == 0
ar,en=d["live_read_only"]["rows"]
assert (ar["id"], ar["md5"], ar["source_url"]) == (13239,"d813e9174d86a6f60a76cb2d88d67a0c","671")
assert (en["id"], en["md5"], en["source_url"]) == (38030,"a2ed72b9348cbf3c4fbcfff5e7567bb7","671")
assert all(d["status"][k] is False for k in ("reviewed","published","deployed","live_changed","ui_validated"))
assert d["assessment"]["unresolved"]
assert all("resolve" in d["assessment"]["holds"] or "remain active" in d["assessment"]["holds"] for _ in [0])
urls={x["url"] for x in d["source_anchors"]}
assert "https://quranpedia.net/surah/1/108/book/1470" in urls
assert "https://www.islamweb.net/ar/library/content/48/3861/" in urls
assert "https://sites.dlib.nyu.edu/viewer/books/columbia_aco001666/1" in urls
assert "Tafsir al-Mawardi" not in d["assessment"]["supported"]
assert "does not name the referent" in d["assessment"]["supported"]
print("PASS: Q04I source scope, unresolved pronoun, 74/48 hold state, live read-only hashes, and non-publication guards")
