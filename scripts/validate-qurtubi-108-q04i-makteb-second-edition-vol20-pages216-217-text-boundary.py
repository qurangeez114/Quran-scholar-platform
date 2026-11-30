#!/usr/bin/env python3
"""Validate the T67 Q04I edition-limited evidence checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "qurtubi-108-q04i-makteb-second-edition-vol20-pages216-217-text-boundary-2026-11-30"
assert d["repository"] == "qurangeez114/Quran-scholar-platform"
assert d["branch"] == "research/tafsir-108-qurtubi-opening-fidelity-20261120"
assert d["pull_request"]["number"] == 470 and d["pull_request"]["state"] == "open"
assert d["pull_request"]["draft"] is True and d["pull_request"]["merged"] is False
p = d["preflight"]
assert p["latest_main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert p["chapter_matrix"]["source_level_claims"] == 74
assert p["chapter_matrix"]["active_holds"] == 48 and p["chapter_matrix"]["cleared_holds"] == 0
assert p["six_scholar_readiness"]["complete_scholars"] == 0
assert p["six_scholar_readiness"]["publication_ready"] is False
assert p["six_scholar_readiness"]["advance_to_surah_107"] is False
assert p["qurtubi"]["active_holds"] == 8 and p["independent_reviews_on_pr_470"] == 0
anchors = d["source_anchors"]
mk = next(x for x in anchors if x["source"] == "Makteb al-Jamiʿ li-aḥkām al-Qurʾān catalog")
reader = next(x for x in anchors if x["source"] == "Makteb second-edition reader")
assert "1384/1964" in mk["observed"] and "second edition" in mk["observed"]
assert "volume 20, reader pages 216–217" == reader["locator"]
assert "not a physical page image" in reader["observed"]
f = d["finding"]
assert "leaves the tenth gloss unnamed" in f["supported"]
assert "without an explicit local antecedent" in f["supported"]
assert any("al-Mawardi or any other named authority" in x for x in f["not_established"])
assert any("antecedent" in x for x in f["not_established"])
assert any("lineage is known" in x for x in f["not_established"])
live = d["live_read_only"]
assert live["select_only"] is True and live["writes"] == 0
assert (live["surah108_entries"], live["surah108_accuracy_rows"]) == (27, 0)
assert live["rows"][0]["md5"] == "d813e9174d86a6f60a76cb2d88d67a0c"
assert live["rows"][1]["md5"] == "a2ed72b9348cbf3c4fbcfff5e7567bb7"
assert all(row["source_url"] == "671" for row in live["rows"])
s = d["status"]
assert s["staged"] and s["reviewed"] is False and s["published"] is False
assert s["live_changed"] is False and s["ui_validated"] is False and s["q04i"] == "held"
h = d["unresolved_holds"]
assert h["source_level_claims"] == 74 and h["active_holds"] == 48
assert h["cleared"] == 0 and h["qurtubi_active_holds"] == 8
assert h["source_id_671_mapping"] == "unresolved"
assert h["tenth_gloss_authority"] == "unresolved"
assert h["eleventh_gloss_pronoun_antecedent"] == "unresolved"
print("PASS: T67 keeps the digital-text evidence edition-limited, attribution unresolved, and live/publication boundaries intact.")
