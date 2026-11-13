"""Reading research/references.bib for the views.

The printed book renders the whole bibliography; a page needs only the works an
entry rests on.  Both read the one file, so a record's `basis` key and the
printed citation cannot drift.
"""
from __future__ import annotations

import re
from functools import lru_cache

from ..paths import RESEARCH


def _field(block: str, name: str) -> str:
    match = re.search(rf"(?im)^\s*{name}\s*=\s*\{{(.*?)\}}\s*,?\s*$", block, re.S | re.M)
    if match:
        return re.sub(r"\s+", " ", match.group(1)).strip()
    match = re.search(rf'(?im)^\s*{name}\s*=\s*"(.*?)"\s*,?\s*$', block, re.S | re.M)
    return re.sub(r"\s+", " ", match.group(1)).strip() if match else ""


@lru_cache(maxsize=1)
def load() -> dict[str, dict]:
    path = RESEARCH / "references.bib"
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    out: dict[str, dict] = {}
    for block in re.split(r"\n(?=@)", text):
        match = re.match(r"@(\w+)\{([^,]+),", block)
        if not match:
            continue
        key = match.group(2).strip()
        out[key] = {
            "type": match.group(1).lower(),
            "key": key,
            "author": _field(block, "author"),
            "title": _field(block, "title"),
            "year": _field(block, "year"),
            "note": _field(block, "note"),
        }
    return out


def format_entry(record: dict) -> str:
    """`Author, *Title*, Year` — the same order the printed bibliography uses."""
    parts = []
    if record.get("author"):
        parts.append(record["author"].replace(" and ", "; "))
    if record.get("title"):
        parts.append(f"*{record['title']}*")
    if record.get("year"):
        parts.append(record["year"])
    return ", ".join(parts) + "." if parts else record.get("key", "")


def format_html(record: dict) -> str:
    """The same citation as safe HTML, with the title in italics."""
    from html import escape
    parts = []
    if record.get("author"):
        parts.append(escape(record["author"].replace(" and ", "; ")))
    if record.get("title"):
        parts.append(f"<em>{escape(record['title'])}</em>")
    if record.get("year"):
        parts.append(escape(record["year"]))
    return ", ".join(parts) + "." if parts else escape(record.get("key", ""))


def keys_for(record) -> list[str]:
    """Every bibliography key a record cites, in a stable order."""
    keys: list[str] = []
    if record is None:
        return keys
    candidates = [record.chronology.get("basis")]
    candidates += [item.get("basis") for item in (record.chronology.get("also") or [])]
    candidates += [person.get("basis") for person in record.people]
    candidates += [claim.get("basis") for claim in record.claims]
    for key in candidates:
        if key and key != "unverified" and key not in keys:
            keys.append(str(key))
    return keys
