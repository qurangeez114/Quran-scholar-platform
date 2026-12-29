"""Offline guard for the secondary reference; optional introduction PDF argument."""
import hashlib
import json
import sys
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-r09-hamidiyya-catalog-2026-12-16.json"
d = json.loads(path.read_text())
prior = json.loads(path.with_name("ibn-kathir-108-i02-r09-hamidiyya-2026-12-16.json").read_text())
lead = d["lead"]
assert d["scan"] == prior["scans"][0] and d["scan"]["shelfmark"] is None
assert d["route"] == prior["route"] == "I02-R09"
assert lead["raw"] == "42 / 3" and lead["display"].endswith(lead["raw"])
assert lead["classification"] == "secondary_reference_only"
assert lead["confirmed_shelfmark"] is None and lead["folio"] is None
assert d["manuscript_leaf_verified"] is False
assert d["controls"] == prior["controls"] and d["controls"]["holds"] == 48
assert d["status"] == prior["status"] and not d["status"]["published"]
if len(sys.argv) == 2:
    assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == d["scan"]["sha256"]
print("PASS: raw reference preserved; shelfmark and folio unassigned")
