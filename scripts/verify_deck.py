#!/usr/bin/env python3
"""Deterministic verification gate for master-presentation outputs.

Usage: python verify_deck.py <deck.pptx | deck.html>
Exit 0 = pass, 1 = fail.
"""
import re
import sys
from pathlib import Path


def check_pptx(path):
    from pptx import Presentation
    from pptx.util import Pt

    errors = []
    prs = Presentation(path)
    n = len(prs.slides)
    print(f"slides: {n}")
    if n == 0:
        errors.append("no slides")
    ratio = prs.slide_width / prs.slide_height
    if abs(ratio - 16 / 9) > 0.01:
        errors.append(f"not 16:9 (ratio={ratio:.3f})")
    small = 0
    for i, slide in enumerate(prs.slides, 1):
        for shp in slide.shapes:
            if not shp.has_text_frame:
                continue
            for para in shp.text_frame.paragraphs:
                for run in para.runs:
                    if run.font.size is not None and run.font.size < Pt(14):
                        small += 1
    if small:
        errors.append(f"{small} text runs smaller than 14pt (body must be >= 14pt)")
    return errors


def check_html(path):
    errors = []
    src = Path(path).read_text(encoding="utf-8", errors="ignore")
    if "<html" not in src.lower():
        errors.append("missing <html>")
    for key in ("ArrowRight", "ArrowLeft"):
        if key not in src:
            errors.append(f"missing keyboard handler: {key}")
    for key, label in (("'o'", "O overview"), ("'s'", "S notes"), ("'f'", "F fullscreen")):
        if not re.search(re.escape(key), src, re.I) and key.strip("'") not in src.lower():
            errors.append(f"missing shortcut: {label}")
    if "requestFullscreen" not in src:
        errors.append("missing fullscreen support")
    if not re.search(r"progress", src, re.I):
        errors.append("missing progress bar")
    return errors


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    p = Path(sys.argv[1])
    if not p.exists():
        print(f"not found: {p}")
        return 1
    ext = p.suffix.lower()
    if ext == ".pptx":
        errors = check_pptx(str(p))
    elif ext in (".html", ".htm"):
        errors = check_html(str(p))
    else:
        print("unsupported file type")
        return 1
    if errors:
        print("FAIL:")
        for e in errors:
            print(" -", e)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
