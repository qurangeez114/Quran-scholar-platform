#!/usr/bin/env python3
"""Validate the staged Ibn Kathir 108 grouped English witness checkpoint."""
import json
from pathlib import Path

CHECKPOINT = Path(__file__).resolve().parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-qurancom-group-scope-cross-witness-2026-12-13.json"
data = json.loads(CHECKPOINT.read_text(encoding="utf-8"))
assert data["baseline"]["claims"] == 74
assert data["baseline"]["active_holds"] == 48
assert data["baseline"]["resolved_holds"] == 0
assert data["baseline"]["ibn_kathir_active"] == 8
assert data["baseline"]["ibn_kathir_resolved"] == 0
english = data["live_readback"]["english_108_1_to_3"]
arabic = data["live_readback"]["arabic_108_1_to_3"]
assert english["rows"] == [11079, 11080, 11081]
assert english["shared_md5"] == "5593d647a3c023779db6fe6b778325e5"
assert english["shared_chars"] == 8683
assert arabic["rows"] == [48457, 48458, 48459]
assert arabic["shared_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert arabic["source_url"] is None
assert data["witness"]["page_108_1"].startswith("https://quran.com/")
assert data["witness"]["page_108_2"].startswith("https://quran.com/")
assert data["live_readback"]["english_108_1"]["source_url"] == "774"
assert data["status"]["staged"] is True
assert data["status"]["independent_review"] is False
assert data["status"]["published"] is False
assert data["status"]["ui_validated"] is False
assert data["status"]["live_changed"] is False
assert data["status"]["holds_cleared"] == 0
assert data["global_equb_related"] is False
print("PASS: grouped-witness scope recorded without inferring source mapping or changing live status.")
