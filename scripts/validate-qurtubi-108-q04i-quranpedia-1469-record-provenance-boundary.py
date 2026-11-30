#!/usr/bin/env python3
"""Reject unsupported provenance or closure claims in the T66 Q04I checkpoint."""

import json
from pathlib import Path


DATA = Path(__file__).with_name(
    "qurtubi-108-q04i-quranpedia-1469-record-provenance-boundary-2026-11-30.json"
)


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["target"]["claim_id"] == "108-Q04I"
    assert data["preflight"]["matrix"]["source_level_claims"] == 74
    assert data["preflight"]["matrix"]["active_holds"] == 48
    assert data["preflight"]["matrix"]["cleared_holds"] == 0
    assert data["preflight"]["six_scholar_readiness"]["publication_ready"] is False
    assert data["preflight"]["six_scholar_readiness"]["advance_to_surah_107"] is False
    assert data["preflight"]["independent_reviews_on_pr_470"] == 0
    assert data["pull_request"]["state"] == "open"
    assert data["pull_request"]["draft"] is True
    assert data["pull_request"]["merged"] is False
    assert data["live_read_only"]["select_only"] is True
    assert data["live_read_only"]["writes"] == 0
    assert data["live_read_only"]["rows"][0]["source_url"] == "671"
    assert data["live_read_only"]["rows"][1]["source_url"] == "671"
    assert data["status"]["q04i"] == "held"
    assert data["status"]["reviewed"] is False
    assert data["status"]["published"] is False
    assert data["status"]["live_changed"] is False
    assert data["status"]["ui_validated"] is False
    assert "eleventh_gloss_pronoun_antecedent" in data["unresolved_holds"]
    assert "not_established" in data["finding"]
    print("PASS: T66 keeps Quranpedia 1469 unclassified, Q04I held, legacy ID unmapped, and all 48 holds intact.")


if __name__ == "__main__":
    main()
