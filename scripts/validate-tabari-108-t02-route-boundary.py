#!/usr/bin/env python3
"""Validate the live Tabari T02 route-boundary checkpoint."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/tafsir/staging/tabari-108-t02-route-boundary-2026-12-08.json"

def require(ok, label):
    if not ok:
        raise ValueError(label)

d = json.loads(FILE.read_text(encoding="utf-8"))
require(d["checkpoint_id"] == "2026-12-08-s108-tabari-108-T02-route-boundary", "checkpoint")
require(d["scope"] == {"surah":108,"scholar_key":"tabari","claim_id":"108-T02","unit":"unnamed abundant-good interpretation and following source reports"}, "scope")
require(d["preflight"]["source_level_claims"] == 74 and d["preflight"]["active_chapter_holds"] == 48, "chapter hold baseline")
require(d["preflight"]["tabari_holds"] == {"active":8,"resolved":0,"waived":0,"publication_ready":False,"english_witness":"absent_for_all_claims"}, "Tabari hold baseline")
row = d["evidence"]["current_live_row"]
require((row["entry_id"],row["aya"],row["language"],row["source_url"],row["content_md5"]) == (5261,1,"ar","310","c7008e66655d6b5138a26da25e2744d3"), "live row")
require(row["anonymous_heading"]["text"].startswith("وقال آخرون:"), "anonymous heading")
require(row["next_boundary"]["text"] == "ذكر من قال ذلك:", "route boundary")
require(d["evidence"]["english_witness"]["current_live_tabari_english_rows"] == 0, "English witness absence")
require("sura108-aya1.html" in d["evidence"]["external_witness"]["url"], "witness locator")
require(d["statuses"]["live_database_changed"] is False and d["statuses"]["published"] is False, "no-write/no-publish")
require(d["holds"]["chapter_hold_cleared"] is False and d["holds"]["tabari_resolved"] == 0, "holds preserved")
require(d["review"]["independent_reviewer"] is None and d["review"]["scholarly_approval"] == "pending", "review gate")
print("PASS: T02 scope, source sequence, route boundary, absent English row, hold baseline, and publication gates")
