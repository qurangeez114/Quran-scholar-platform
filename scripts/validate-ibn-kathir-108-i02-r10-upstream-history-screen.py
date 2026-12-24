#!/usr/bin/env python3
"""Guard the evidentiary limits of the Ibn Kathir 108:1 source-history checkpoint."""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/tafsir/staging/ibn-kathir-108-i02-r10-upstream-history-screen-2026-12-12.json")
d = json.loads(p.read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-ibn-kathir-source-history-screen-v1"
assert d["target"]["claim_id"] == "108-I02" and d["target"]["live_entry_id"] == 48457
assert d["baseline"]["source_claims"] == 74 and d["baseline"]["active_holds"] == 48
assert d["baseline"]["scholar_active_holds"] == 8 and d["baseline"]["scholar_resolved_holds"] == 0
assert d["live_readonly"]["source_url"] is None and d["live_readonly"]["writes"] == 0
assert d["live_readonly"]["accuracy_analysis_rows_for_sura_108"] == 0
history = {x["commit"]: x for x in d["upstream_history"]}
old = history["0e4c25934302295c74325dd1461d84680446b193"]
later = history["e19d218f70f2a8bb2c6999bd5e572041149f0290"]
assert old["date_utc"].startswith("2023-10-06") and old["text_chars"] == 7620
assert later["date_utc"].startswith("2026-09-25") and later["text_chars"] == 21015
assert d["comparisons"]["live_vs_2023_initial"]["exact"] is False
assert d["comparisons"]["live_vs_2026_snapshot"]["exact"] is False
assert d["comparisons"]["live_vs_2026_snapshot"]["common_prefix_chars"] == 569
assert "do not identify an importer" in d["comparisons"]["interpretation"]
assert d["seeder_context"]["relationship_to_live_row"].startswith("unresolved")
assert d["status"]["independent_review"] == "pending" and d["status"]["scholarly_approval"] == "pending"
assert d["status"]["published"] is False and d["status"]["live_change"] is False
print("PASS: immutable upstream-history screen; provenance unresolved; 8 Ibn Kathir holds preserved.")
