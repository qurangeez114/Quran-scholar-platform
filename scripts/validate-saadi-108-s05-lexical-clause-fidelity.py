import json, pathlib, sys

d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"] == "quranhikma-saadi-108-s05-lexical-clause-fidelity-v1"
assert d["claim"]["id"] == "108-S05" and d["claim"]["verse"] == "108:3"
assert d["preflight"]["main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["resolved_holds"] == d["preflight"]["waived_holds"] == 0
assert d["preflight"]["publication_ready_rows"] == 0 and not d["preflight"]["database_written"]
assert [p["number"] for p in d["preflight"]["related_pull_requests"]] == [470,489,492,493]
assert d["preflight"]["blocker_matrix_blob"] == "c867554bad096b2c3c66cd4d55266ef58929f42d"
assert d["preflight"]["closure_readiness_blob"] == "a11c785d921c8f34b96fc8d4403a05d316800165"
assert len(d["live_read_only"]["rows"]) == 2
ar,en = d["live_read_only"]["rows"]
assert (ar["id"],ar["sura"],ar["aya"],ar["language"],ar["source_url"],ar["sha256"]) == (36288,108,3,"ar","1376","b351d82179de0e097132df2b07940bb2c2af77bace9836b449ce772b6b0794cc")
assert (en["id"],en["sura"],en["aya"],en["language"],en["source_url"],en["sha256"]) == (48105,108,3,"en","1376","dec0d77ea35a7debd407e43c7c7a97fdfffbc82f14c8365bddb8c4c6540951c7")
assert "مبغضك وذامك ومنتقصك" in ar["anchor"]
assert "المقطوع من كل خير" in ar["anchor"] and "مقطوع العمل" in ar["anchor"] and "مقطوع الذكر" in ar["anchor"]
assert all(x in en["anchor"] for x in ["detest you","revile you","disparage you","cut off from all good","cut off in deeds","cut off in remembrance"])
assert "تسمى" not in d["claim"]["voice"] and "no reporter" in d["claim"]["voice"]
assert "not a proven independent print witness" in d["sources"][1]["finding"]
assert d["live_read_only"]["live_counts"] == {"tafsir_entries":54992,"surah108_entries":27,"tafsir_accuracy_analysis":331,"surah108_accuracy_analysis":0}
assert d["lifecycle"]["independent_scholarly_review"] == "pending"
assert d["lifecycle"]["human_approval"] == "pending"
assert d["lifecycle"]["publication"] == "not published"
assert d["lifecycle"]["holds_cleared"] == 0
assert d["next_bounded_step"].startswith("Review 108-S06")
print("PASS: S05 lexical span, voice attribution, bilingual live hashes, and held lifecycle")
