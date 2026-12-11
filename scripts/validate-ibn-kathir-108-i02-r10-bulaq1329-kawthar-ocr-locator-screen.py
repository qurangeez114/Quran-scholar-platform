#!/usr/bin/env python3
"""Validate only the bounded OCR locator screen; it grants no publication or authenticity decision."""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "data/tafsir/staging/ibn-kathir-108-i02-r10-bulaq1329-kawthar-ocr-locator-screen-2026-12-10.json"
)
d = json.loads(p.read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-bulaq1329-kawthar-ocr-locator-screen-2026-12-10"
assert d["pull_request"]["number"] == 540 and d["pull_request"]["state"] == "open_draft"
assert d["preflight"]["claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved"] == 0
finding = d["finding"]
assert "folio marker (178)" in finding["confirmed"]
assert "candidate only" in finding["reconciliation"]
assert "R10 chain wording or typography" in finding["not_confirmed"][0]
assert d["live_readback"]["accuracy_analysis_rows_sura108"] == 0
assert d["live_readback"]["writes"] == 0
assert d["live_readback"]["entries"][0]["id"] == 48457
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["holds_cleared"] == 0
assert d["unresolved"]["route_authentication"] == "not assessed"
print("PASS: OCR folio locator remains a candidate; no scan text, authentication, hold clearance, or publication is asserted.")
