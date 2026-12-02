#!/usr/bin/env python3
"""Offline checks for J04 lexical alternatives and J04/J05 voice boundary."""
import hashlib, json
from pathlib import Path

d=json.loads(Path("data/tafsir/staging/jalalayn-108-j04-lexical-alternatives-2026-12-02.json").read_text(encoding="utf-8"))
assert d["scope"] == {"surah":108,"claim_id":"108-J04","verse":3,"scholar_key":"jalalayn","bounded_question":"Does the live English preserve Jalalayn's two lexical alternatives at 108:3, and where does the immediately following occasion report begin?"}
live=d["live_read_only_witness"]
assert (live["entry_id"],live["sura"],live["aya"],live["source_url_value"])==(23673,108,3,"864")
assert hashlib.md5(live["content"].encode()).hexdigest()==live["md5"]
assert hashlib.sha256(live["content"].encode()).hexdigest()==live["sha256"]
assert "refraining from all acts of good or the one whose line of offspring" in live["content"]
ar=d["source_anchors"][0]["exact_arabic"]
assert "الْمُنْقَطِع عَنْ كُلّ خَيْر أَوْ الْمُنْقَطِع الْعَقِب نَزَلَتْ فِي" in ar
assert d["claim_finding"]["classification"].startswith("J04 is the Jalalayn commentary's own lexical")
assert d["planned_semantic_fields"]["originating_voice_type"]=="exegete_own_view"
assert d["planned_semantic_fields"]["transmission_route_action"]=="none"
assert d["hold_state"]["chapter_claims"]==74 and d["hold_state"]["chapter_active_holds"]==48
assert d["hold_state"]["chapter_resolved_holds"]==0 and d["hold_state"]["jalalayn_active_holds"]==8
assert d["hold_state"]["jalalayn_resolved_holds"]==0 and d["hold_state"]["holds_cleared"]==0
assert d["status_ledger"]["staged"] is True
assert d["status_ledger"]["independent_review"]=="pending"
assert d["status_ledger"]["human_approval"]=="pending"
assert d["status_ledger"]["published"] is False and d["status_ledger"]["database_written"] is False
assert d["status_ledger"]["live_rows_modified"] is False and d["status_ledger"]["ui_validated"] is False
assert d["validation"]["status"]=="pending_exact_branch_readback"
print("PASS J04: both lexical alternatives preserved, report boundary begins at J05, all holds active")
