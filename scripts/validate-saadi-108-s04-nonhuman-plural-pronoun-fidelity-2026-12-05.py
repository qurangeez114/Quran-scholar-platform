#!/usr/bin/env python3
"""Validate the bounded Saʿdi S04 pronoun-antecedent evidence checkpoint."""
import json,sys
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"]=="saadi-108-s04-nonhuman-plural-pronoun-fidelity-2026-12-05"
assert d["claim"]["claim_id"]=="108-S04" and d["claim"]["live_entry_ids"]==[36287,48104]
assert d["preflight"]["source_level_claims"]==74 and d["preflight"]["active_holds"]==48 and d["preflight"]["holds_cleared"]==0
r=next(s for s in d["sources"] if s["source"].startswith("Karin C. Ryding"))
assert "including pronouns" in r["finding"] and "does not identify the antecedent" in r["finding"]
q=next(s for s in d["sources"] if s["source"].startswith("Quranpedia"))
assert "الجوارح" in q["finding"] and "scan not visually inspected" in q["finding"]
live=next(s for s in d["sources"] if s["source"].startswith("Live Supabase"))
assert all(x in live["finding"] for x in ["36287","48104","1376"])
assert d["status"]["staged"] and not d["status"]["reviewed"] and not d["status"]["published"] and not d["status"]["live_changed"]
assert d["unresolved_holds"]["source_id_1376"]=="unmapped" and d["unresolved_holds"]["digital_variant"]=="unresolved"
print("PASS: S04 antecedent remains a grammatical candidate; variant, source ID, holds, and publication gates remain unresolved.")
