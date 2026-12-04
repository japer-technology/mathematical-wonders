"""A pre-built search index: 256 entries, no server, no query language."""
from __future__ import annotations

import json
from pathlib import Path

from ..loader import plain_body

SPEC = {
    "id": "search-index",
    "grain": "corpus",
    "form": ("json",),
    "inputs": ("facets.themes",),
    "outputs": ("html/search.json",),
    "cost": "generated",
    "gate": "under 2.5 MB; every entry present",
}


def render(ctx) -> list[Path]:
    rows = []
    for entry in ctx.book.entries:
        record = ctx.record(entry.id)
        rows.append({
            "id": entry.id,
            "title": entry.title,
            "part": entry.part.get("numeral"),
            "partTitle": entry.part.get("title"),
            "discipline": entry.meta.get("discipline", ""),
            "themes": (record.facets.get("themes") if record else []) or [],
            "people": [p.get("name") for p in (record.people if record else [])],
            "date": (record.chronology.get("display") if record else None),
            "difficulty": (record.facets.get("difficulty") if record else None),
            "summary": entry.summary,
            "url": ctx.href(f"w/{entry.id}/"),
            "text": " ".join(filter(None, [
                entry.title, entry.summary, " ".join(entry.meta.get("themes") or []),
                entry.expression.get("source") or "",
                plain_body(entry.body),
            ])),
        })
    payload = {"schema_version": 1, "count": len(rows), "entries": rows}
    target = ctx.site / "search.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
                      encoding="utf-8", newline="\n")
    return [target]
