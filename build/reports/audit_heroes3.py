"""Audit v3: every wonder's hero — equation or proposition — on its own page.

Pages are keyed by the number printed at the top of each page (001..256), which
is exact. The comparison is character-level after whitespace removal: equations
in a PDF are laid out glyph by glyph and each glyph may be its own text run, so
token matching both misses short formulas and matches Typst source keywords.

For an equation entry the expected string is the *rendering*: the math source is
compiled to a probe PDF and its text taken back out.
"""
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "build" / "editions"
TYPST = "typst"


def norm(text: str) -> str:
    return unicodedata.normalize("NFKC", text)


def squash(text: str) -> str:
    """Everything except letters, digits and maths signs, whitespace removed."""
    keep = re.sub(r"[^0-9A-Za-z\u0370-\u03ff\u2200-\u22ff+=<>^()\[\]|/.,'\\-]", "", norm(text))
    return keep.lower()


def render_text(math: str) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "probe.typ"
        out = Path(tmp) / "probe.pdf"
        src.write_text(f"$ {math} $\n", encoding="utf-8")
        proc = subprocess.run([TYPST, "compile", str(src), str(out)],
                              capture_output=True, text=True)
        if proc.returncode != 0 or not out.exists():
            return ""
        doc = pdfium.PdfDocument(str(out))
        text = doc[0].get_textpage().get_text_range()
        doc.close()
        return squash(text)


def page_map(doc) -> dict[str, int]:
    mapping: dict[str, int] = {}
    for index in range(len(doc)):
        head = re.sub(r"\s+", " ", norm(doc[index].get_textpage().get_text_range()))[:16]
        if head.startswith("256 Mathematical"):
            continue                      # the title page, not wonder 256
        digits = re.match(r"([0-9])\s?([0-9])\s?([0-9])(?!\s?[0-9])", head)
        if digits:
            mapping.setdefault("".join(digits.groups()), index)
    return mapping


def audit(trim: str, verbose: bool = False) -> list[dict]:
    doc = pdfium.PdfDocument(str(BUILD / trim / f"{trim}.pdf"))
    pages = [squash(doc[i].get_textpage().get_text_range()) for i in range(len(doc))]
    mapping = page_map(doc)
    data = json.loads((BUILD / "entries.json").read_text(encoding="utf-8"))
    cache: dict[str, str] = {}
    rows = []
    last_page = None
    for entry in data["entries"]:
        page = mapping.get(entry["id"])
        if page is None and last_page is not None:
            # two wonders to a page: the page carries one number, the first's
            page = last_page
        if page is None:
            rows.append({"id": entry["id"], "title": entry["title"], "status": "NO PAGE"})
            continue
        last_page = page
        if entry.get("math"):
            math = entry["math"]
            if math not in cache:
                cache[math] = render_text(math)
            expected, source = cache[math], "equation"
        else:
            expected, source = squash(entry.get("display") or ""), "proposition"
        if not expected:
            rows.append({"id": entry["id"], "title": entry["title"], "page": page + 1,
                         "source": source, "status": "EMPTY HERO"})
            continue
        body = pages[page]
        if expected in body:
            ratio = 1.0
        else:
            match = SequenceMatcher(None, expected, body, autojunk=False).find_longest_match(
                0, len(expected), 0, len(body))
            ratio = match.size / len(expected)
        rows.append({"id": entry["id"], "title": entry["title"], "page": page + 1,
                     "source": source, "ratio": round(ratio, 2),
                     "status": "ok" if ratio >= 0.8 else "MISSING",
                     "expected": expected[:70]})
    doc.close()
    return rows


def main() -> int:
    trims = sys.argv[1:] or ["a4"]
    for trim in trims:
        rows = audit(trim)
        bad = [r for r in rows if r["status"] != "ok"]
        print(f"=== {trim}: {len(rows)} wonders, {len(bad)} not ok ===")
        for row in bad:
            print(f"  {row['status']:11s} {row['id']} {row['title'][:40]:40s} "
                  f"p{row.get('page')} {row.get('source','')} ratio {row.get('ratio')} "
                  f":: {row.get('expected','')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
