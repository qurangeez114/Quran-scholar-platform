"""Run with 01_113015p.pdf, PyMuPDF and NumPy to reproduce the plate count."""
import hashlib
import json
import sys
from pathlib import Path

import fitz
import numpy as np

path = Path(__file__).resolve().parents[1] / "data/tafsir/staging/ibn-kathir-108-i02-r09-hamidiyya-opening-lines-2026-12-17.json"
d = json.loads(path.read_text())
prior = json.loads(path.with_name("ibn-kathir-108-i02-r09-hamidiyya-colophon-2026-12-17.json").read_text())
conflict = json.loads(path.with_name("ibn-kathir-108-i02-r09-hamidiyya-43-conflict-2026-12-17.json").read_text())
plate = d["plate"]
raw = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == plate["sha256"] == prior["scan"]["sha256"]
assert d["comparison"] == conflict["salamah"]
with fitz.open(stream=raw, filetype="pdf") as pdf:
    page = pdf[47]
    scale = 660 / page.rect.width
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
    rgb = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, 3)
    # Monochrome scan: exclude borders, basmala, catchword and caption.
    body = rgb[155:904, 70:580, 0]
    for threshold in (120, 170, 210):
        ink = np.convolve((body < threshold).sum(1), np.ones(11), "same")
        peaks = [i for i in range(12, len(ink)-12)
                 if np.argmax(ink[i-12:i+13]) == 12]
        assert len(peaks) == plate["body_lines"] == 28
        assert all(20 <= gap <= 32 for gap in np.diff(peaks))
assert plate["body_lines"] + 1 == plate["including_basmala"] < min(d["comparison"]["lines"])
assert d["selected_copy"] is None and plate["shelfmark"] is None
assert d["manuscript_leaf_verified"] is False
assert d["controls"] == prior["controls"] and d["controls"]["holds"] == 48
assert d["status"] == prior["status"] and not d["status"]["published"]
print("PASS: 28 body lines at three thresholds; no shelfmark inferred")
