"""Offline comparison of staged excerpts; no network or database."""
import json
import re
from pathlib import Path
from urllib.parse import urlparse

root = Path(__file__).resolve().parents[1]
d = json.loads((root / "data/tafsir/staging/ibn-kathir-108-i02-r09-bracket-azim-2026-12-16.json").read_text(encoding="utf-8"))
reply, ascent = d["reports"]
notes = d["apparatus"]["notes"]
number = int(re.search(r"\((\d{4})\)", notes["22"])[1])
assert number == 4965 and urlparse(reply["url"]).path == f"/bukhari:{number}"
assert ascent["url"].endswith(":4964") and ascent["reporter"] == "Anas"
assert reply["answer"] == "Aisha" and reply["questioner"] == "Abu Ubayda"
assert notes["21"].endswith("زيادة من أ") and d["apparatus"]["identity"] is None
line = d["live"]["normalized"]
assert re.findall(r"\[(.*?)\]", line) == ["عظيم"]
assert line.replace("[عظيم] ", "") == reply["normalized"] == "نهر أعطيه نبيكم"
assert d["controls"]["holds"] == 48 and d["status"]["holds_cleared"] == 0
assert not any(d["status"][k] for k in ("reviewed", "published", "ui_validated"))
print("PASS: bracket delta, citation and report separation, holds")
