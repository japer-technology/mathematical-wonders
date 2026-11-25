"""Audit: for every wonder, is its displayed formula (or proposition) on its page?

Reads build/editions/<trim>/<trim>.pdf and build/editions/entries.json, finds the
page each wonder owns, and checks that the hero the template should print is
actually in the page's text. NFKC folds Typst's math italics (𝑢) back to ASCII (u)
so a match can be tested without guessing at glyph variants.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

import pypdfium2 as pdfium

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "build" / "editions"


def norm(text: str) -> str:
    return unicodedata.normalize("NFKC", text)


def tokens(text: str) -> list[str]:
    """Alphanumeric runs, lowercased; the tokens a page must contain."""
    return [t for t in re.findall(r"[A-Za-z0-9]+", norm(text).lower())]


def hero_tokens(entry: dict) -> list[str]:
    raw = entry.get("display") or ""
    if entry.get("math"):
        raw = entry["math"]
    toks = tokens(raw)
    # drop single characters and pure noise like 'frac'
    return [t for t in toks if len(t) > 1]


def audit(trim: str) -> list[dict]:
    pdf_path = BUILD / trim / f"{trim}.pdf"
    doc = pdfium.PdfDocument(str(pdf_path))
    pages = [norm(doc[i].get_textpage().get_text_range()) for i in range(len(doc))]
    flat = [re.sub(r"\s+", " ", p).lower() for p in pages]
    joined = [re.sub(r"[^a-z0-9]+", "", p) for p in flat]

    data = json.loads((BUILD / "entries.json").read_text(encoding="utf-8"))
    report = []
    for entry in data["entries"]:
        title = re.sub(r"\s+", " ", norm(entry["title"])).lower()
        # body pages only: front matter is 17 pages in every trim
        candidates = [i for i in range(17, len(pages)) if title in flat[i]]
        if not candidates:
            report.append({"id": entry["id"], "title": entry["title"],
                           "kind": entry["kind"], "status": "no page"})
            continue
        wanted = hero_tokens(entry)
        best = None
        for page in candidates:
            body = joined[page]
            found = sum(1 for t in wanted if t in body)
            ratio = found / len(wanted) if wanted else 1.0
            if best is None or ratio > best[0]:
                best = (ratio, page)
        ratio, page = best
        status = "ok" if ratio >= 0.6 else ("proposition-only" if not entry.get("math") else "MISSING HERO")
        report.append({"id": entry["id"], "title": entry["title"], "kind": entry["kind"],
                       "page": page + 1, "match": round(ratio, 2), "status": status,
                       "wanted": " ".join(wanted)[:80]})
    doc.close()
    return report


def main() -> int:
    trims = sys.argv[1:] or ["a4", "a6"]
    for trim in trims:
        rows = audit(trim)
        bad = [r for r in rows if r["status"] in ("MISSING HERO", "no page")]
        props = [r for r in rows if r["status"] == "proposition-only"]
        print(f"\n=== {trim}: {len(rows)} wonders, {len(bad)} missing hero, "
              f"{len(props)} proposition-only ===")
        for row in bad:
            print(f"  {row['status']:12s} {row['id']} {row['title'][:44]:44s} "
                  f"page {row.get('page')} match {row.get('match')} :: {row.get('wanted','')}")
        for row in props:
            print(f"  proposition  {row['id']} {row['title'][:44]:44s} page {row.get('page')} "
                  f"match {row.get('match')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
