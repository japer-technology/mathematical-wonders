"""A citation record for every wonder: BibTeX now, JSON-LD for machines.

The citation describes the *entry*, not its sources: a reader citing the book
needs a stable record for the page they read.  The sources themselves live in
`research/references.bib` and reach the page through the record's `basis` keys.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

SPEC = {
    "id": "citation",
    "grain": "entry",
    "form": ("bibtex", "json-ld"),
    "inputs": ("chronology.display",),
    "outputs": ("html/w/*/cite.bib", "citations/wonders.bib"),
    "cost": "generated",
    "gate": "parses; matches the printed entry",
}


def _bib(entry, ctx) -> str:
    config = ctx.book.config
    author = str(config.get("author", ""))
    # BibTeX wants "Surname, Given" — but only for a personal name.  A credit
    # like "Eric Mourant +AI" has no surname at the end, and braced double
    # braces keep BibTeX from splitting it into a family name of "+AI".
    surname = author.rsplit(" ", 1)[-1] if " " in author else ""
    if "," not in author and surname and re.fullmatch(r"[^\W\d_][\w'’\-]*", surname):
        given, _, family = author.rpartition(" ")
        author = f"{family}, {given}"
    elif "," not in author:
        author = f"{{{author}}}"
    fields = [
        ("author", author),
        ("title", entry.title),
        ("booktitle", str(config.get("title", ""))),
        ("edition", str(config.get("edition", ""))),
        ("year", str(config.get("year", ""))),
        ("publisher", str(config.get("publisher", ""))),
        ("url", ctx.url(f"wonders/{entry.id}-{entry.slug}/")),
        ("note", f"Wonder {entry.id}, part {entry.part.get('numeral')}"),
    ]
    body = ",\n".join(f"  {name} = {{{value}}}" for name, value in fields if value)
    return f"@incollection{{mw{entry.id},\n{body}\n}}\n"


def _jsonld(entry, ctx) -> str:
    config = ctx.book.config
    payload = {
        "@context": "https://schema.org",
        "@type": "LearningResource",
        "name": entry.title,
        "identifier": entry.id,
        "description": entry.summary,
        "url": ctx.url(f"wonders/{entry.id}-{entry.slug}/"),
        "inLanguage": str(config.get("language", "en-AU")),
        "learningResourceType": "entry",
        "isPartOf": {
            "@type": "Book",
            "name": str(config.get("title", "")),
            "author": {"@type": "Person", "name": str(config.get("author", ""))},
            "bookEdition": str(config.get("edition", "")),
            "datePublished": str(config.get("year", "")),
        },
        "about": (entry.expression or {}).get("source") or entry.title,
        "keywords": list(entry.meta.get("themes") or []),
    }
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def render(ctx) -> list[Path]:
    written: list[Path] = []
    combined: list[str] = []
    for entry in ctx.book.entries:
        bib = _bib(entry, ctx)
        combined.append(bib)
        for route in (f"w/{entry.id}", f"wonders/{entry.id}-{entry.slug}"):
            directory = ctx.site / route
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "cite.bib").write_text(bib, encoding="utf-8", newline="\n")
            (directory / "cite.json").write_text(_jsonld(entry, ctx), encoding="utf-8", newline="\n")
            written.extend([directory / "cite.bib", directory / "cite.json"])
    target = ctx.out / "citations" / "wonders.bib"
    target.parent.mkdir(parents=True, exist_ok=True)
    header = "% 256 Mathematical Wonders — one record per entry\n\n"
    target.write_text(header + "\n".join(combined), encoding="utf-8", newline="\n")
    written.append(target)
    return written
