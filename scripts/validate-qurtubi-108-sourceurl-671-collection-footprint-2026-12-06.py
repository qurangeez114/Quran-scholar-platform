#!/usr/bin/env python3
import json
from pathlib import Path
p=Path(__file__).parent.parent/"data/tafsir/staging/qurtubi-108-sourceurl-671-collection-footprint-2026-12-06.json"
d=json.loads(p.read_text(encoding="utf-8"))
assert d["target"]["claim_id"]=="108-Q01"
assert d["preflight"]["closure_baseline"]["claims"]==74
assert d["preflight"]["closure_baseline"]["active_holds"]==48
assert d["preflight"]["live_read_only"]["source_url_671"]["qurtubi_arabic_rows"]==6236
assert d["preflight"]["live_read_only"]["source_url_671"]["qurtubi_english_rows"]==6236
assert d["finding"]["source_url_671_is_navigable_url"] is False
assert d["finding"]["maps_to_quranpedia_print_edition"] is False
assert d["finding"]["direct_mapping_found_in_ancient_sources"] is False
assert d["action"]["live_rows_changed"] is False
assert d["action"]["sql_executed"] is False
assert d["action"]["holds_cleared"]==0
assert d["action"]["published"] is False and d["action"]["ui_validated"] is False
assert d["action"]["deployed"] is False
print("PASS: collection-wide source_url 671 is not promoted to a source/edition identity; holds and live rows preserved")
