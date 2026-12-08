#!/usr/bin/env python3
"""Validate Qurtubi 108-Q04E shared attribution checkpoint (read-only)."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-Q04E" and d["scope"]["verse"]==1
assert d["closure_baseline"]["claims"]==74 and d["closure_baseline"]["active_holds"]==48
assert d["closure_baseline"]["qurtubi_publication_ready"]==0 and d["closure_baseline"]["holds_cleared"]==0
assert d["live_read_only"]["database_write_performed"] is False
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
rows={x["id"]:x for x in d["live_read_only"]["rows"]}
assert rows[13239]["sha256"]=="e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"]=="60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert rows[13239]["source_url"]==rows[38030]["source_url"]=="671"
assert d["source_witness"]["arabic_anchor"].endswith("قاله أبو بكر بن عياش ويمان بن رئاب")
assert rows[38030]["contains_authority_name"] is False and rows[38030]["contains_claim_meaning"] is False
assert "must not imply they spoke jointly" in d["finding"]["representation_boundary"]
assert "independence of Abu Bakr ibn Ayyash and Yaman ibn Ri'ab as external attestations is unknown" in d["finding"]["independence"]
assert "none is supplied or inferred" in d["finding"]["route_boundary"]
assert "explicit absence" in d["finding"]["english_boundary"]
assert d["review_state"]["claim_hold"]=="active"
assert d["review_state"]["independent_review"]=="pending" and d["review_state"]["scholarly_approval"]=="pending"
assert not d["review_state"]["published"] and not d["review_state"]["ui_validation"] and not d["review_state"]["live_write"] and not d["review_state"]["chapter_complete"]
print("PASS: Qurtubi 108-Q04E shared-claim/two-authority boundary; held/staged; no live writes.")
