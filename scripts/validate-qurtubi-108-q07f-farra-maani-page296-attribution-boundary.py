import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/tafsir/staging/qurtubi-108-q07f-farra-maani-page296-attribution-boundary-2026-11-29.json"

def check():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["checkpoint_id"] == "qurtubi-108-q07f-farra-maani-page296-attribution-boundary-2026-11-29"
    assert d["scope"] == "QuranHikma Tafsir only; separate from Global Equb"
    assert d["pull_request"]["number"] == 470 and d["pull_request"]["state"] == "open"
    assert d["pull_request"]["draft"] is True and d["pull_request"]["merged"] is False
    assert d["target"]["claim_id"] == "108-Q07" and d["target"]["subclaim_id"] == "108-Q07-F2"
    pre = d["preflight"]
    assert pre["blocker_matrix"]["claims"] == 74
    assert pre["blocker_matrix"]["active_holds"] == 48
    assert pre["blocker_matrix"]["resolved_holds"] == 0
    assert pre["six_scholar_readiness"]["qurtubi_active_holds"] == 8
    assert pre["six_scholar_readiness"]["qurtubi_publication_ready_claims"] == 0
    live = d["live_read_only"]
    assert live["writes"] == 0 and live["entries_sura108"] == 27
    assert live["accuracy_analysis_sura108"] == 0
    ar, en = live["witnesses"]
    assert (ar["id"], ar["language"], ar["source_url"], ar["md5"]) == (13240, "ar", "671", "3d2217a0c2f75f6efc3f01b0b64c41cd")
    assert (en["id"], en["language"], en["source_url"], en["md5"]) == (38031, "en", "671", "3ed8c6131721eb40bfd56416ad88be28")
    assert "قال ابن الأعرابي" in ar["anchor"] and "قال الفراء" in ar["anchor"]
    src = {s["source"]: s for s in d["source_anchors"]}
    assert "vol. 3, printed p. 296" in src["al-Farra, Ma'ani al-Qur'an, IslamWeb digital text"]["locator"]
    assert "vol. 14" in src["Ibn Manzur, Lisan al-Arab, IslamWeb digital text"]["locator"]
    assert "printed p. 219" in src["al-Qurtubi, al-Jami li-Ahkam al-Qur'an, Quranpedia edition-bearing text"]["locator"]
    note = next(s for s in d["source_anchors"] if "editor's note" in s["source"])
    assert "note (2)" in note["locator"] and "وفيه تحريف" in note["text"]
    findings = d["findings"]
    assert "does not establish direct descent" in findings["editorial_note_boundary"]
    assert "unnamed Arabs" in findings["source_layering"]
    assert "does not prove" in findings["identity_boundary"]
    assert "do not establish direct copying" in findings["conclusion"]
    status = d["status"]
    assert status["staging"] == "staged"
    assert status["independent_review"] == "pending"
    assert status["scholarly_approval"] == "pending"
    assert status["published"] is False and status["ui_validated"] is False
    assert status["live_database"] == "read_only_unchanged"
    assert status["sql_executed"] is False and status["pr_merged"] is False
    assert status["holds_cleared"] == 0 and status["chapter_complete"] is False
    assert len(d["unresolved_holds"]) >= 10
    assert d["reviewer"]["independent_review_complete"] is False
    assert d["approval"]["human_approval"] is False
    return True

if __name__ == "__main__":
    check()
    print("PASS: Q07-F source attribution boundary checkpoint; 74 claims/48 holds preserved")
