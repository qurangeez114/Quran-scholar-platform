import json, pathlib, sys

d=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"]=="quranhikma-saadi-108-s04-edition-provenance-followup-v1"
assert d["claim"]["id"]=="108-S04" and d["claim"]["verse"]=="108:2"
assert d["preflight"]["source_claim_baseline"]==74
assert d["preflight"]["active_holds"]==48
assert d["preflight"]["publication_ready_rows"]==0
assert d["preflight"]["main_sha"]=="5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert d["live_read_only"]["mode"]=="SELECT-only" and d["live_read_only"]["writes"]==0
assert len(d["live_read_only"]["rows"])==2
ar,en=d["live_read_only"]["rows"]
assert (ar["id"],en["id"])==(36287,48104)
assert ar["language"]=="ar" and en["language"]=="en"
assert ar["source_url"]==en["source_url"]=="1376"
assert ar["sha256"]=="94b52b9fc5d2c9345998c69b4eeb7e3a9c98fe308440c91e162a7f48a691a368"
assert en["sha256"]=="b592916ce3c51178cc313e96a714c70b23f8a136917c7620f2e5bd279e333696"
assert "وتنقلها" in ar["anchor"] and "moves them" in en["anchor"]
assert "Quranpedia" in d["new_source_anchors"][0]["provider"]
assert "1420 AH / 2000 CE" in d["new_source_anchors"][1]["edition"]
assert d["assessment"]["source_provenance"].find("does not count as direct image-level print verification")>=0
assert "وتنقله" in d["new_source_anchors"][2]["reading"]
assert d["lifecycle"]["independent_scholarly_review"]=="pending"
assert d["lifecycle"]["human_approval"]=="pending"
assert d["lifecycle"]["published"] is False and d["lifecycle"]["deployed"] is False
assert d["lifecycle"]["ui_validation"]=="not performed"
assert d["lifecycle"]["holds_cleared"]==0 and d["lifecycle"]["surah108_complete"] is False
assert d["preflight"]["pr493_independent_review_count"]==0
print("PASS: S04 named-edition provenance, exact paired hashes, and held lifecycle")
