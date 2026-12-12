#!/usr/bin/env python3
"""Validate the bounded Tabari T15c provider-catalog provenance checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t15c-mosshaf-provider-catalog-boundary-2026-11-30"
assert d["repository"] == "qurangeez114/Quran-scholar-platform"
assert d["pull_request"]["number"] == 489 and d["pull_request"]["draft"] is True
assert d["pull_request"]["merged"] is False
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
assert d["live_read_only"]["surah108_entries"] == 27
assert d["live_read_only"]["surah108_accuracy_rows"] == 0
assert any("KSU identifies mosshaf.com" in x["finding"] for x in d["source_anchors"])
assert any("does not identify a specific Tabari edition" in x["finding"] for x in d["source_anchors"])
assert "not the provenance" in " ".join(d["finding"]["supported"])
assert any("not a row-level chain of custody" in d["finding"]["search_limit"] for _ in [0])
assert d["reviewer"]["independent_reviewer"] == "pending"
assert d["reviewer"]["scholarly_approval"] == "pending"
print("PASS: T15c records only a platform-level KSU/Mosshaf provider link; Tabari edition and legacy source_id 310 remain unresolved, with all holds preserved.")
