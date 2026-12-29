#!/usr/bin/env python3
"""Validate that the Bulaq page-image access checkpoint preserves the OCR/image boundary."""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "data/tafsir/staging/ibn-kathir-108-i02-r10-bulaq1329-page178-image-access-check-2026-12-10.json"
)
d = json.loads(p.read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-bulaq1329-page178-image-access-check-2026-12-10"
assert d["pull_request"]["number"] == 540 and d["pull_request"]["state"] == "open_draft"
assert d["preflight"]["claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["ibn_kathir_active_holds"] == 8 and d["preflight"]["ibn_kathir_resolved_holds"] == 0
assert "text-layer only" in d["finding"]["confirmed"]
assert "Visible route text" in d["finding"]["not_established"][0]
assert d["live_readback"]["accuracy_analysis_rows_sura108"] == 0 and d["live_readback"]["writes"] == 0
assert d["status"]["staged"] is True and d["status"]["reviewed"] is False
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["status"]["holds_cleared"] == 0
assert d["unresolved"]["authentication"] == "not assessed"
print("PASS: OCR-only page candidate is not promoted to verified scan evidence; production and hold counts stay unchanged.")
