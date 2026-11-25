"""Audit v2: every wonder's hero — equation or proposition — on its own page.

Keyed by the number printed at the top of each page (001..256), which is exact,
rather than by title text (titles also appear in connection lines elsewhere).

For equations, the Typst *rendering* of the math string is compiled to a probe
PDF and its text extracted, so the tokens compared are the glyphs that actually
print, not Typst's source keywords (frac, upright, dot, ...).
"""
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "build" / "editions"
TYPST = "typst"


def norm(text: str) -> str:
    return unicodedata.normalize("NFKC", text)


def flat(text: str) -> str:
    return re.sub(r"\s+", " ", norm(text))


def alnum(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", norm(text).lower())


def toks(text: str, minlen: int = 2) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", norm(text).lower()) if len(t) >= minlen]


def render_tokens(math: str) -> list[str]:
    """Tokens Typst actually prints for a math string."""
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "probe.typ"
        out = Path(tmp) / "probe.pdf"
        src.write_text(f"$ {math} $\n", encoding="utf-8")
        proc = subprocess.run([TYPST, "compile", str(src), str(out)],
                              capture_output=True, text=True)
        if proc.returncode != 0 or not out.exists():
            return []
        doc = pdfium.PdfDocument(str(out))
        text = doc[0].get_textpage().get_text_range()
        doc.close()
        return toks(text)


def page_map(doc) -> dict[str, int]:
    mapping: dict[str, int] = {}
    for index in range(len(doc)):
        head = flat(doc[index].get_textpage().get_text_range())[:14]
        digits = re.match(r"([0-9])\s?([0-9])\s?([0-9])(?!\s?[0-9])", head)
        if digits:
            mapping.setdefault("".join(digits.groups()), index)
    return mapping


def audit(trim: str) -> list[dict]:
    doc = pdfium.PdfDocument(str(BUILD / trim / f"{trim}.pdf"))
    pages = [flat(doc[i].get_textpage().get_text_range()) for i in range(len(doc))]
    joined = [alnum(p) for p in pages]
    mapping = page_map(doc)
    data = json.loads((BUILD / "entries.json").read_text(encoding="utf-8"))
    cache: dict[str, list[str]] = {}
    rows = []
    for entry in data["entries"]:
        page = mapping.get(entry["id"])
        if page is None:
            rows.append({"id": entry["id"], "title": entry["title"],
                         "kind": entry["kind"], "status": "NO PAGE"})
            continue
        if entry.get("math"):
            if entry["math"] not in cache:
                cache[entry["math"]] = render_tokens(entry["math"])
            wanted = cache[entry["math"]]
            source = "equation"
        else:
            wanted = toks(entry.get("display") or "", 3)
            source = "proposition"
        if not wanted:
            rows.append({"id": entry["id"], "title": entry["title"], "kind": entry["kind"],
                         "page": page + 1, "source": source, "status": "EMPTY HERO"})
            continue
        body = joined[page]
        ratio = sum(1 for t in wanted if t in body) / len(wanted)
        status = "ok" if ratio >= 0.6 else "MISSING"
        rows.append({"id": entry["id"], "title": entry["title"], "kind": entry["kind"],
                     "page": page + 1, "source": source, "ratio": round(ratio, 2),
                     "status": status, "wanted": " ".join(wanted)[:70]})
    doc.close()
    return rows


def main() -> int:
    trims = sys.argv[1:] or ["a4"]
    for trim in trims:
        rows = audit(trim)
        bad = [r for r in rows if r["status"] != "ok"]
        print(f"=== {trim}: {len(rows)} wonders, {len(bad)} not ok ===")
        for row in bad:
            print(f"  {row['status']:11s} {row['id']} {row['title'][:42]:42s} "
                  f"p{row.get('page')} {row.get('source','')} ratio {row.get('ratio')} "
                  f":: {row.get('wanted','')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
