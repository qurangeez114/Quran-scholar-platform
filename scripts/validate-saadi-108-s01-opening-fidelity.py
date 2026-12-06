import json, pathlib, sys

data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert data["schema_version"] == "quranhikma-saadi-108-s01-opening-fidelity-v1"
assert data["claim"]["id"] == "108-S01"
assert data["claim"]["verse"] == "108:1"
assert data["preflight"]["main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert data["preflight"]["blocker_matrix"]["baseline_claims"] == 74
assert data["preflight"]["blocker_matrix"]["active_holds"] == 48
assert data["preflight"]["closure_readiness"]["publication_ready"] is False
assert data["preflight"]["existing_saadi_pr_scope"] == "108-S02 through 108-S06"
assert len(data["live_read_only"]["rows"]) == 2
ar, en = data["live_read_only"]["rows"]
assert (ar["id"], ar["language"], ar["source_url"]) == (36286, "ar", "1376")
assert (en["id"], en["language"], en["source_url"]) == (48103, "en", "1376")
assert ar["sha256"] == "36210cd035e92d8e4213fa2a6cb4cbd8f51ad5fe93cba93590e141a453d279db"
assert en["sha256"] == "6bed6b833bf0002498f317866b9bb15277495f540c1313b0ff0bb2c8d54223a5"
assert "الخير الكثير، والفضل الغزير" in ar["anchor"]
assert "abundant good and copious favor" in en["anchor"]
assert data["live_read_only"]["writes"] == 0
assert data["lifecycle"]["independent_scholarly_review"] == "pending"
assert data["lifecycle"]["human_approval"] == "pending"
assert data["lifecycle"]["publication"] == "not published"
assert data["lifecycle"]["ui_validation"] == "not performed"
assert data["lifecycle"]["holds_cleared"] == 0
assert "does not identify translator" in data["sources"][1]["limitation"]
assert "not proof of exact translation provenance" in data["assessment"]["translation_fidelity"]
assert "no named reporter" in data["claim"]["voice"]
assert "Keep separate from S02" in data["claim"]["scope"]
print("PASS: S01 evidence scope, paired live hashes, provenance limits, and held lifecycle")
