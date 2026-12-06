#!/usr/bin/env python3
"""Validate Qurtubi S108:2 Q07C source/voice/gloss boundary checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "qurtubi-108-q07c-parenthetical-gloss-voice-boundary-2026-11-30"
assert d["pull_request"]["number"] == 470
assert d["preflight"]["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
m = d["preflight"]["blocker_matrix"]
assert (m["source_level_claims"], m["active_holds"], m["cleared_holds"]) == (74, 48, 0)
assert m["publication_ready"] is False and m["advance_to_surah_107"] is False
r = d["preflight"]["six_scholar_readiness"]
assert r["complete_scholars"] == 0 and r["publication_ready"] is False
assert d["target"]["claim_id"] == "108-Q07C"
assert d["live_read_only"]["writes"] == 0
assert d["live_read_only"]["entry_ids"] == [13240, 38031]
assert d["live_read_only"]["surah108_entries"] == 27
assert d["live_read_only"]["surah108_accuracy_rows"] == 0
arabic = next(x for x in d["source_anchors"] if x["source"] == "Live Supabase public.tafsir_entries, read-only Arabic")
english = next(x for x in d["source_anchors"] if x["source"] == "Live Supabase public.tafsir_entries, read-only English")
assert "source_url='671'" in arabic["finding"] and "3d2217a0c2f75f6efc3f01b0b64c41cd" in arabic["finding"]
assert "source_url='671'" in english["finding"] and "3ed8c6131721eb40bfd56416ad88be28" in english["finding"]
finding = d["finding"]
assert any("Ali as the named reported authority" in x for x in finding["supported"])
assert any("translation-clarity risk" in x for x in finding["supported"])
assert any("do not reconstruct a chain" in x for x in finding["supported"])
s = d["status"]
assert s["qurtubi_active_holds"] == 8 and s["chapter_active_holds"] == 48
assert s["holds_cleared"] == 0 and s["independent_scholarly_review"] == "pending"
assert s["human_approval"] == "pending" and s["published"] is False and s["ui_validated"] is False
assert s["live_changed"] is False
print("PASS: Qurtubi voice and lexical/gloss boundary is documented without changing the text, route, or any hold.")
