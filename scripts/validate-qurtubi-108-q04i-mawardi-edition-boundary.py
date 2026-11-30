#!/usr/bin/env python3
"""Validate the Q04I al-Mawardi edition-boundary checkpoint; no live database access."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
d = json.loads((root / "data/tafsir/staging/qurtubi-108-q04i-mawardi-edition-boundary-check-2026-11-29.json").read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "qurtubi-108-q04i-mawardi-edition-boundary-check-2026-11-29"
assert d["target"]["claim_id"] == "108-Q04I"
assert d["preflight"]["closure_baseline"] == {"source_level_claims": 74, "active_holds": 48, "cleared_holds": 0}
assert d["preflight"]["six_scholar_readiness"]["publication_ready"] is False
assert d["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
assert d["status_ledger"]["active_holds"] == 48 and d["status_ledger"]["cleared_holds"] == 0
assert d["status_ledger"]["qurtubi_active_holds"] == 8
assert d["live_read_only"]["writes"] == 0
assert (d["live_read_only"]["tafsir_entries_sura_108"], d["live_read_only"]["tafsir_accuracy_analysis_sura_108"]) == (27, 0)
ar, en = d["live_read_only"]["rows"]
assert (ar["id"], ar["md5"], ar["source_url"]) == (13239, "d813e9174d86a6f60a76cb2d88d67a0c", "671")
assert (en["id"], en["md5"], en["source_url"]) == (38030, "a2ed72b9348cbf3c4fbcfff5e7567bb7", "671")
assert all(d["status_ledger"][k] is False for k in ("reviewed", "published", "live_changed", "ui_validated", "chapter_complete"))
assert len(d["source_anchors"]) == 4
q, m1, m2, loc = d["source_anchors"]
assert "lines 1017–1020" in q["locator"] and "وعنه" in q["source_text"]
assert "rendered lines 20–29" in m1["locator"] and "فيه تسعة تأويلات" in m1["source_text"]
assert "no claim is made that it is an independent textual witness" in m2["bounded_observation"]
assert loc["locator"] == "vol. 6, p. 354; page header identifies Surah al-Kawthar"
assert "not textual evidence" in loc["access_boundary"]
assert "not assumed independent" in d["assessment"]["limits"]
assert "referent of وعنه" in d["assessment"]["unresolved"]
print("PASS: Q04I edition boundary; digital nine-item scope; locator-only limit; live read-only baseline; all holds retained")
