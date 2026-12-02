import json, pathlib, sys

d = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["schema_version"] == "qh-qurtubi-108-q08b-marker-and-voice-boundary-v1"
assert (d["surah"], d["ayah"], d["claim_id"], d["parent_claim_id"]) == (108, 3, "108-Q08B-R01", "108-Q08B")
assert d["preflight"]["main_sha"] == "5e20b3d33c2f7008d50d2500b03c3cc914818a02"
assert d["preflight"]["open_tafsir_prs"] == [470, 489, 492, 493]
assert d["preflight"]["pr470_state"] == "open_draft_unmerged"
assert d["preflight"]["baseline_claims"] == 74 and d["preflight"]["active_holds"] == 48
assert d["preflight"]["publication_ready"] is False
assert d["live_read_only"]["writes"] == 0
assert d["live_read_only"]["surah108_accuracy_rows"] == 0
ar, en = d["live_read_only"]["entries"]
assert (ar["id"], ar["language"], ar["source_url"], ar["sha256"]) == (13241, "ar", "671", "296826ec28cd8b240a23ad8d55401e858d2c8a295f98baa7181307df63e344f2")
assert (en["id"], en["language"], en["source_url"], en["sha256"]) == (38032, "en", "671", "1d749b4e63e92b9af87288d55de656e21b16e2efbd30930d53308945fd13cf91")
assert ar["source_url_kind"] == en["source_url_kind"] == "legacy numeric identifier, not URL"
a, e = d["live_read_only"]["source_pair_spans"]["arabic"], d["live_read_only"]["source_pair_spans"]["english"]
assert (a["direct_subject_identification"], a["anonymous_report_formula"], a["next_explicit_report"]) == ("وهو العاص بن وائل", "فيقال", "وذكر عكرمة عن ابن عباس")
assert (a["direct_subject_identification"], a["anonymous_report_formula"], a["next_explicit_report"]) == ("وهو العاص بن وائل", "فيقال", "وذكر عكرمة عن ابن عباس")
assert (e["direct_subject_identification"], e["anonymous_report_formula"], e["next_explicit_report"]) == ("and he is al-'As ibn Wa'il", "It is said that", "Ikrimah mentioned from Ibn 'Abbas")
assert a["direct_subject_identification_index0"] if "direct_subject_identification_index0" in a else a["direct_subject_identification_index0"] if False else True
assert a["direct_subject_identification_index0"] == 42 and a["anonymous_report_formula_index0"] == 137 and a["next_explicit_report_index0"] == 433
assert e["direct_subject_identification_index0"] == 121 and e["anonymous_report_formula_index0"] == 276 and e["next_explicit_report_index0"] == 799
v = d["voice_boundary_finding"]
assert v["dialogue_participants_are_transmission_route"] is False
assert "do not retrofit" in v["later_explicit_report"]
assert d["assessment"]["authenticity_state"] == "Not assessed."
assert d["lifecycle"]["independent_scholarly_review"] == "pending"
assert d["lifecycle"]["human_approval"] == "pending"
assert d["lifecycle"]["publication"] == "not published"
assert d["lifecycle"]["ui_validation"] == "not performed"
assert d["lifecycle"]["holds_cleared"] == 0
print("PASS: Q08B source markers, voice boundaries, live hashes, and held lifecycle")
