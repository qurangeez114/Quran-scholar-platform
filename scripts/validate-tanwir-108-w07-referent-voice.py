#!/usr/bin/env python3
"""Validate the bounded Tanwir 108-W07 evidence checkpoint without DB access."""
import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "data/tafsir/staging/tanwir-108-w07-referent-voice-2026-12-06.json"
data = json.loads(path.read_text(encoding="utf-8"))

assert data["checkpoint_id"] == "QH-108-T75"
assert data["scope"]["claim_id"] == "108-W07"
assert data["scope"]["claim_type"] == "reported_only"
assert data["scope"]["author_preference"] == "not established"
assert data["scope"]["speaker_attribution"] == "not established by this clause"
assert data["scope"]["oral_transmission_chain"].startswith("not present")
assert data["scope"]["status"] == "staged"
assert data["preflight"]["chapter_matrix"] == {
    "source_claims": 74, "active_holds": 48, "resolved_holds": 0,
    "publication_ready": False, "published": False
}
assert data["preflight"]["draft_pr_470"]["merged"] is False
assert "unapplied" in data["preflight"]["draft_pr_470"]["finding"]
assert "not a URL" in data["preflight"]["draft_pr_470"]["finding"]
assert "W06 only" in data["preflight"]["tanwir_w06_pr_499"]["scope_boundary"]
assert len(data["source_anchors"]) == 3
arabic = data["source_anchors"][0]
assert "quranpedia.net/surah/1/108/book/363" in arabic["url"]
assert "الْعَاصِ بْنُ وَائِلٍ السَّهْمِي" in arabic["excerpt"]
live = data["source_anchors"][1]
assert live["row_id"] == 29982 and live["source_url"] == "68"
assert live["md5"] == "8b649c9f739059ea6ef498d0549435df"
assert live["sha256"] == "6122617e7838708a2b33368485668b9f3ec7e6aca695fb552c62196978f59e42"
assert "U+FFFD" in live["known_encoding_issue"]
metadata = data["source_anchors"][2]
assert "quranpedia.net/surah/1/108/book/363" in metadata["url"]
assert "work-level" in metadata["observation"]
assert data["independent_reviewer"].endswith("pending")
assert data["human_approval"] == "pending"
assert len(data["unresolved_holds"]) >= 4
assert data["live_changes"]["tafsir_entries"] == 0
assert data["live_changes"]["tafsir_accuracy_analysis"] == 0
assert data["live_changes"]["sql_executed"] is False
assert data["live_changes"]["publication"] is False
assert data["live_changes"]["ui_validation"] is False
assert data["live_changes"]["production_deployment"] is False
preview = data["live_changes"]["automated_pr_preview"]
assert preview["status"] == "processing"
assert preview["production"] is False and preview["ui_validation"] is False
assert "app.netlify.com/projects/fascinating-sunburst-516df8/deploys/" in preview["log_url"]
assert "no live change" in data["next_bounded_target"]
print("PASS: 108-W07 source alignment, voice boundary, disputed attribution, hashes, holds, and no-write gates")
