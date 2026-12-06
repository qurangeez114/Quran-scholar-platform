#!/usr/bin/env python3
"""Validate the bounded Tabari T15d edition-page crosswalk."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t15d-edition-page208-heading-crosswalk-2026-11-30"
assert d["pull_request"]["number"] == 489
assert d["pull_request"]["draft"] is True and d["pull_request"]["merged"] is False
m = d["preflight"]["blocker_matrix"]
assert (m["source_level_claims"], m["active_holds"], m["cleared_holds"]) == (74, 48, 0)
assert m["publication_ready"] is False and m["advance_to_surah_107"] is False
r = d["preflight"]["six_scholar_readiness"]
assert r["complete_scholars"] == 0 and r["publication_ready"] is False
assert d["status"]["tabari_active_holds"] == 8
assert d["status"]["chapter_active_holds"] == 48 and d["status"]["holds_cleared"] == 0
assert d["status"]["live_changed"] is False and d["live_read_only"]["writes"] == 0
assert d["live_read_only"]["tabari_entry_ids"] == [5261, 5262, 5263]
assert d["live_read_only"]["tabari_source_url"] == "310"
assert d["live_read_only"]["raw_text_reselected_this_run"] is False
assert d["preflight"]["prior_stage_read"]["row_id"] == 5261
assert d["preflight"]["prior_stage_read"]["codepoint_span"] == {"start": 2925, "end": 2965}
assert d["preflight"]["prior_stage_read"]["span_text"] == "وقال آخرون: عني بالكوثر: الخير الكثير"
a = d["source_anchors"]
assert any("displayed p. 208" in x["locator"] and "1323 AH" in x["locator"] for x in a)
assert any("internal Quran page 602" in x["locator"] for x in a)
assert any("authenticity is not assessed" in x["finding"] for x in a)
assert "Complete textual equivalence" in " ".join(d["finding"]["not_established"])
assert "No page image was inspected" in d["finding"]["search_limit"]
assert d["reviewer"]["independent_reviewer"] == "pending"
assert d["reviewer"]["scholarly_approval"] == "pending"
print("PASS: T15d records a limited p. 208 heading crosswalk; source_url 310, full-row provenance, authenticity, and all holds remain unresolved.")
