#!/usr/bin/env python3
"""Validate the bounded importer/payload provenance checkpoint."""
import json
import sys
from pathlib import Path

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert d["checkpoint_id"] == "ibn-kathir-108-i02-r10-seeder-and-current-payload-provenance-screen-2026-12-12"
assert d["target"]["claim_id"] == "108-I02"
assert d["target"]["route_id"] == "108-I02-R10"
assert d["preflight_baseline"]["blocker_matrix"] == {"as_of": "2026-11-11", "claims": 74, "active_holds": 48}
ready = d["preflight_baseline"]["six_scholar_closure_readiness"]
assert ready["ibn_kathir_active_holds"] == 8 and ready["ibn_kathir_resolved_holds"] == 0
assert d["preflight_baseline"]["pr470"]["state"] == "merged"
assert d["preflight_baseline"]["pr470"]["qurtubi_correction_applied_to_live"] is False
actions = d["actions"]
assert actions[0]["kind"] == "repository_importer_code_inspection"
assert actions[0]["introducing_commit"].endswith("51823b5a852217841ce45d2ab1e085742bf5ae5c")
assert "mutable main path" in actions[0]["observation"]
assert "not that this script executed" in actions[0]["evidentiary_limit"]
payload = actions[1]
assert payload["kind"] == "external_payload_to_live_normalized_text_screen"
assert payload["external_witness"]["file_blob_sha"] == "48c028dca52ae288ddc0a3b7cfcb502bf143aa3e"
assert payload["live_read"]["source_url"] is None
assert payload["live_read"]["content_md5"] == "56aa011d81a20c7c3a557d76a6305007"
assert payload["live_read"]["local_comparison_normalized_character_count"] == 11976
assert payload["live_read"]["external_payload_local_normalized_character_count"] == 14178
assert "not identical" in payload["finding"]
assert len(payload["limits"]) == 4
assert d["live_readback"]["table_access"] == "SELECT only"
assert d["live_readback"]["writes"] == 0
assert d["action_summary"]["holds_cleared"] == 0
assert d["action_summary"]["live_writes"] == 0
assert d["reviewer"]["independent_scholarly_review"] == "pending"
assert d["reviewer"]["human_approval"] == "pending"
assert d["status"] == {"staged": True, "reviewed": False, "published": False, "ui_validated": False, "live_database_written": False}
assert d["unresolved"]["row48457_importer_execution"] == "unproven"
assert d["unresolved"]["active_holds"] == 48
assert d["unresolved"]["ibn_kathir_active_holds"] == 8
assert d["unresolved"]["ibn_kathir_resolved_holds"] == 0
print("PASS: seeder is only a candidate; live/upstream route pattern aligns, payload identity and provenance remain unproven; holds/data unchanged.")
