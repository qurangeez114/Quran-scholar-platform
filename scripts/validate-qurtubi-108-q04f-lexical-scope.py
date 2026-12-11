#!/usr/bin/env python3
"""Read-only validator for the staged Qurtubi 108-Q04F lexical-scope checkpoint."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["scope"]["claim_id"]=="108-Q04F" and d["scope"]["verse"]==1
assert d["closure_baseline"]["claims"]==74 and d["closure_baseline"]["active_holds"]==48
assert d["closure_baseline"]["qurtubi_publication_ready"]==0 and d["closure_baseline"]["holds_cleared"]==0
assert d["live_read_only"]["write_performed"] is False
assert d["live_read_only"]["counts"]=={"tafsir_entries":{"total":54992,"surah_108":27},"tafsir_accuracy_analysis":{"total":331,"surah_108":0}}
rows={x["id"]:x for x in d["live_read_only"]["rows"]}
assert rows[13239]["sha256"]=="e1c72b12ee5bf92aae47d85847ccd2daaf144a215235afbdcf882a075955ecc9"
assert rows[38030]["sha256"]=="60fa566a5a6b2f311d99e467d6c8569b3ad2c4c398f8a792642d4e7822760520"
assert rows[13239]["source_url"]==rows[38030]["source_url"]=="671"
assert d["source_witness"]["tafsir_source"]["arabic_anchor"]=="الثامن : أنه الإيثار ; قاله ابن كيسان"
assert len(d["source_witness"]["lexicon_sources"])==2
assert "does not state that complement" in d["finding"]["lexical_scope"]
assert "does not prove an error" in d["finding"]["lexical_scope"]
assert "abridged-translation absence" in d["finding"]["english_boundary"]
assert "no oral isnad" in d["finding"]["attribution"]
assert d["review_status"]["claim_hold"]=="active"
assert d["review_status"]["independent_review"]=="pending" and d["review_status"]["scholarly_approval"]=="pending"
assert not d["review_status"]["published"] and not d["review_status"]["ui_validation"] and not d["review_status"]["live_write"] and not d["review_status"]["chapter_complete"]
print("PASS: Qurtubi 108-Q04F lexical scope and attribution boundary; staged/held; no live writes.")
