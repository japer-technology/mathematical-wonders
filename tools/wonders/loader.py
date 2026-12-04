"""Loading the manuscript: parts, entries, metadata, and derived fields.

One authoritative source per fact.  Structured facts live in each entry's YAML
front matter; narrative lives in its body.  Anything needed by several outputs
(poster summary, catalogue export, accessibility text) is *derived* here at build
time rather than copied into a second file.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

import yaml

from .paths import BOOK_CONFIG, ENTRIES, EXPORT, PARTS_FILE

STATUS_LADDER = [
    "draft", "math-review", "history-review", "editorial-review",
    "design-review", "author-approved", "publication-ready",
]

PREFACE = "content/front-matter/preface.md"
HOW_TO_READ = "content/front-matter/how-to-read.md"
EPILOGUE = "content/back-matter/epilogue.md"


def split_front_matter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    return yaml.safe_load(parts[1]) or {}, parts[2].lstrip("\n")


def squash(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def strip_inline_markdown(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = re.sub(r"\[(.+?)\]\(.+?\)", r"\1", text)
    return squash(text)


def plain_body(text: str) -> str:
    """An entry body as searchable plain text: maths and markup removed.

    One function serves both the search index and the catalogue page, so the
    two searches cannot drift apart.
    """
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    # Inline spans may wrap across lines; the corpus keeps $ pairs balanced
    # (checked), so a non-greedy newline-tolerant match is safe.
    text = re.sub(r"\$[^$]*?\$", " ", text, flags=re.S)
    text = re.sub(r"^#{1,6}\s*", "", text, flags=re.M)
    return strip_inline_markdown(text)


def count_words(text: str) -> int:
    """The canonical word count: prose words, maths excluded.

    "Words are words, maths is maths": the count runs over ``plain_body``,
    so inline and display mathematics, markup and link syntax contribute
    nothing. The migrator's historical count included math tokens; that
    method is retired.
    """
    return len(re.findall(r"[A-Za-z0-9\u2019'\-]+", plain_body(text)))


def first_sentences(text: str, limit: int = 240) -> str:
    text = strip_inline_markdown(text)
    if len(text) <= limit:
        return text
    cut = text[:limit]
    stop = max(cut.rfind(". "), cut.rfind("; "), cut.rfind("? "), cut.rfind("! "))
    if stop > 80:
        return cut[: stop + 1].strip()
    return cut.rsplit(" ", 1)[0].rstrip(",;:") + "…"


@dataclass
class Entry:
    meta: dict
    body: str
    path: Path

    # -- convenience accessors -------------------------------------------------
    @property
    def id(self) -> str:
        return str(self.meta["id"])

    @property
    def order(self) -> int:
        return int(self.id)

    @property
    def title(self) -> str:
        return self.meta["title"]

    @property
    def slug(self) -> str:
        return self.meta["slug"]

    @property
    def part(self) -> dict:
        return self.meta["part"]

    @property
    def expression(self) -> dict:
        return self.meta.get("expression") or {}

    @property
    def kind(self) -> str:
        return self.expression.get("kind", "absent")

    @property
    def latex(self) -> str | None:
        return self.expression.get("latex")

    @property
    def source_form(self) -> str | None:
        return self.expression.get("source")

    @property
    def status(self) -> str:
        return self.meta.get("status", "draft")

    @property
    def label(self) -> str:
        return f"{self.id}. {self.title}"

    @property
    def filename(self) -> str:
        return self.path.name

    def section(self, *names: str) -> str | None:
        """Return a labelled run-in paragraph, e.g. 'What it says'."""
        for name in names:
            pattern = rf"\*\*{re.escape(name)}\.?\*\*\s*(.+?)(?:\n\s*\n|\Z)"
            match = re.search(pattern, self.body, re.S)
            if match:
                return squash(match.group(1))
        return None

    @property
    def connection(self) -> str | None:
        """The author's 'hidden connection' pairing.

        Hand-authored entries state it as structured front matter; imported ones
        still carry it as a labelled paragraph in the body.
        """
        return self.meta.get("connection") or self.section(
            "The hidden connection", "Hidden connection")

    @property
    def payoff(self) -> str | None:
        """The editor's one-sentence completion of 'this entry earns a separate
        place because the reader gains ...'. Written in the editorial pass; not
        part of the author's original manuscript."""
        return self.meta.get("payoff")

    @property
    def summary(self) -> str:
        stated = self.section("What it says", "The meaning")
        if stated:
            return first_sentences(stated)
        for para in self.body.split("\n\n"):
            block = para.strip()
            if not block or block.startswith(("#", "$$", ">", "**", "|", "*")):
                continue
            return first_sentences(block)
        return ""

    @property
    def gaps(self) -> list[str]:
        return list((self.meta.get("editorial") or {}).get("gaps") or [])

    @property
    def words(self) -> int:
        return int((self.meta.get("editorial") or {}).get("word_count") or 0)


def load_entry(path: Path) -> Entry:
    meta, body = split_front_matter(path.read_text(encoding="utf-8"))
    if "id" not in meta:
        raise ValueError(f"{path.name}: front matter has no id")
    return Entry(meta=meta, body=body.rstrip() + "\n", path=path)


def load_entries() -> list[Entry]:
    entries = [load_entry(p) for p in sorted(ENTRIES.glob("*.md"))]
    entries.sort(key=lambda e: e.order)
    return entries


def load_parts() -> list[dict]:
    return yaml.safe_load(PARTS_FILE.read_text(encoding="utf-8")) or []


def load_config() -> dict:
    return yaml.safe_load(BOOK_CONFIG.read_text(encoding="utf-8")) or {}


def load_fragment(relative: str) -> dict | None:
    from .paths import ROOT
    path = ROOT / relative
    if not path.exists():
        return None
    meta, body = split_front_matter(path.read_text(encoding="utf-8"))
    return {"meta": meta, "body": body.strip(), "relative": relative}


class Book:
    """The assembled manuscript: metadata, parts, entries."""

    def __init__(self, config: dict, parts: list[dict], entries: list[Entry]):
        self.config = config
        self.parts = parts
        self.entries = entries
        self.by_id = {e.id: e for e in entries}

    def part_of(self, entry: Entry) -> dict:
        for part in self.parts:
            if part["numeral"] == entry.part.get("numeral"):
                return part
        return self.parts[0]

    def entries_in(self, numeral: str) -> list[Entry]:
        return [e for e in self.entries if e.part.get("numeral") == numeral]

    @property
    def title(self) -> str:
        return self.config["title"]

    def stats(self) -> dict:
        by_kind: dict[str, int] = {}
        by_status: dict[str, int] = {}
        for entry in self.entries:
            by_kind[entry.kind] = by_kind.get(entry.kind, 0) + 1
            by_status[entry.status] = by_status.get(entry.status, 0) + 1
        return {
            "entries": len(self.entries),
            "parts": len(self.parts),
            "words": sum(e.words for e in self.entries),
            "by_kind": by_kind,
            "by_status": by_status,
            "gaps": sum(len(e.gaps) for e in self.entries),
        }


def load_book() -> Book:
    return Book(load_config(), load_parts(), load_entries())


def catalogue(book: Book, include_body: bool = False) -> dict:
    """Machine-readable export used by posters, cards, and agents."""
    payload = {
        "schema_version": "1",
        "book": {
            "title": book.title,
            "subtitle": book.config.get("subtitle"),
            "author": book.config.get("author"),
            "edition": book.config.get("edition"),
            "language": book.config.get("language"),
        },
        "parts": book.parts,
        "entries": [],
    }
    for entry in book.entries:
        item = {
            "id": entry.id,
            "slug": entry.slug,
            "title": entry.title,
            "part": entry.part,
            "discipline": entry.meta.get("discipline"),
            "themes": entry.meta.get("themes", []),
            "expression": entry.expression,
            "symbols": entry.meta.get("symbols", []),
            "connections": entry.meta.get("connections", []),
            "sources": entry.meta.get("sources", []),
            "status": entry.status,
            "accessibility": entry.meta.get("accessibility", {}),
            "editorial": entry.meta.get("editorial", {}),
            "summary": entry.summary,
            "connection": entry.connection,
            "payoff": entry.payoff,
            "path": entry.path.relative_to(entry.path.parents[2]).as_posix(),
        }
        if include_body:
            item["body"] = entry.body
        payload["entries"].append(item)
    payload["stats"] = book.stats()
    return payload


def write_catalogue(book: Book) -> list[Path]:
    EXPORT.mkdir(parents=True, exist_ok=True)
    slim = EXPORT / "catalogue.json"
    slim.write_text(json.dumps(catalogue(book), indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8", newline="\n")
    from .paths import BUILD
    (BUILD / "machine").mkdir(parents=True, exist_ok=True)
    full = BUILD / "machine" / "catalogue-full.json"
    full.write_text(json.dumps(catalogue(book, include_body=True), indent=2,
                               ensure_ascii=False) + "\n",
                    encoding="utf-8", newline="\n")
    return [slim, full]
