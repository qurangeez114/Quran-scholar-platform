#!/usr/bin/env python3
"""Validate the bounded Tabari T15e facsimile-access checkpoint."""
import json
import re
import sys
import unicodedata
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "tabari-108-t15e-facsimile-retrieval-boundary-2026-11-30"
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
assert d["live_read_only"]["row_5261_sha256"] == "2eae44dd583cc8562eeda7d40aafeeecddd22b3b73055dcfec1363b6c27c87f4"
assert d["live_read_only"]["row_5261_heading_position"] == 0
assert d["live_read_only"]["strict_unvocalized_exact_search"] is False
anchors = d["source_anchors"]
abl = next(x for x in anchors if "Ahlulbayt" in x["source"])
live = next(x for x in anchors if x["source"].startswith("Live Supabase"))
assert "displayed p. 208" in abl["locator"] and "1323 AH" in abl["locator"]
assert "not a page image" in abl["finding"]
assert abl["observed_heading"] != live["observed_heading"]
def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return "".join(ch for ch in s if not ch.isspace() and unicodedata.category(ch)[0] not in "PS")
assert norm(abl["observed_heading"]) == norm(live["observed_heading"])
scan = next(x for x in anchors if "Wikisource scan metadata" in x["source"])
assert "1329" in scan["locator"] and "no page-208 image was inspected" in scan["finding"]
assert "exceeded the search tool's size limit" in d["finding"]["retrieval_limit"]
assert "Page-level visual confirmation from a facsimile." in d["finding"]["not_established"]
assert d["status"]["independent_scholarly_review"] == "pending"
assert d["status"]["published"] is False and d["status"]["ui_validated"] is False
assert d["reviewer"]["independent_reviewer"] == "pending"
assert d["reviewer"]["scholarly_approval"] == "pending"
print("PASS: T15e validates normalized heading correspondence while preserving scan-access, provenance, review, publication, and all-hold limits.")
