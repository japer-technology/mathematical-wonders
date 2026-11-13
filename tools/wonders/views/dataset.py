"""The corpus as data: a CSV, a JSON export and a data dictionary.

This is the artefact a third party can cite, load into a spreadsheet or build
against.  It is compiled from the entries and their records, so it cannot drift
from the book.
"""
from __future__ import annotations

import csv
import io
import json
from pathlib import Path

SPEC = {
    "id": "dataset",
    "grain": "corpus",
    "form": ("csv", "json", "json-schema"),
    "inputs": ("chronology.status", "claims"),
    "outputs": ("dataset/wonders.csv", "dataset/wonders.json"),
    "cost": "generated",
    "gate": "one row per wonder; every row schema-valid",
}

COLUMNS = [
    ("id", "string", "Permanent identifier, 001–256"),
    ("slug", "string", "Stable URL slug"),
    ("title", "string", "Entry title"),
    ("part", "string", "Part numeral, I–XVI"),
    ("part_title", "string", "Part name"),
    ("discipline", "string", "The entry's discipline, from its front matter"),
    ("kind", "string", "math, mixed, statement or absent"),
    ("expression_latex", "string", "Canonical LaTeX, without delimiters"),
    ("expression_source", "string", "The imported source string, unchanged"),
    ("date_first", "integer", "First year, astronomical numbering; empty if unknown"),
    ("date_last", "integer", "Last year, when the work spans years"),
    ("date_precision", "string", "year, decade, century, millennium or unknown"),
    ("date_display", "string", "The date as the book prints it"),
    ("date_status", "string", "attested, attributed, traditional, disputed or unknown"),
    ("date_basis", "string", "Bibliography key, or 'unverified'"),
    ("era", "string", "Derived from date_first"),
    ("themes", "string", "Canonical themes, semicolon-separated"),
    ("difficulty", "integer", "1 (five minutes) to 5 (the setting is the subject)"),
    ("prerequisites", "string", "Entry ids the text builds on, semicolon-separated"),
    ("connections", "string", "Declared connections, semicolon-separated"),
    ("people", "string", "Named people with roles, semicolon-separated"),
    ("claims", "integer", "Number of claims in the register"),
    ("theorems", "integer", "Claims of kind theorem"),
    ("conjectures", "integer", "Claims of kind conjecture"),
    ("open_problem", "boolean", "Whether the entry presents the question as open"),
    ("url", "string", "Canonical URL of the entry page"),
]


def _row(ctx, entry) -> dict:
    record = ctx.record(entry.id)
    chron = record.chronology if record else {}
    facets = record.facets if record else {}
    claims = record.claims if record else []
    return {
        "id": entry.id,
        "slug": entry.slug,
        "title": entry.title,
        "part": entry.part.get("numeral", ""),
        "part_title": entry.part.get("title", ""),
        "discipline": entry.meta.get("discipline", ""),
        "kind": entry.kind,
        "expression_latex": entry.expression.get("latex") or "",
        "expression_source": entry.expression.get("source") or "",
        "date_first": "" if chron.get("first") is None else chron.get("first"),
        "date_last": "" if chron.get("last") is None else chron.get("last"),
        "date_precision": chron.get("precision", "unknown"),
        "date_display": chron.get("display", "unknown"),
        "date_status": chron.get("status", "unknown"),
        "date_basis": chron.get("basis", "unverified"),
        "era": record.era if record else "unclassified",
        "themes": ";".join(facets.get("themes") or []),
        "difficulty": facets.get("difficulty", ""),
        "prerequisites": ";".join(facets.get("prerequisites") or []),
        "connections": ";".join(entry.meta.get("connections") or []),
        "people": ";".join(f"{p.get('name')} ({p.get('role')})" for p in (record.people if record else [])),
        "claims": len(claims),
        "theorems": sum(1 for c in claims if c.get("kind") == "theorem"),
        "conjectures": sum(1 for c in claims if c.get("kind") == "conjecture"),
        "open_problem": bool(facets.get("open_problem")),
        "url": ctx.url(f"wonders/{entry.id}-{entry.slug}/"),
    }


def render(ctx) -> list[Path]:
    rows = [_row(ctx, entry) for entry in ctx.book.entries]
    out = ctx.out / "dataset"
    out.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=[c[0] for c in COLUMNS], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    csv_path = out / "wonders.csv"
    csv_path.write_text(buffer.getvalue(), encoding="utf-8", newline="\n")
    written.append(csv_path)

    json_path = out / "wonders.json"
    json_path.write_text(json.dumps({"schema_version": 1, "count": len(rows), "entries": rows},
                                    indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8", newline="\n")
    written.append(json_path)

    schema_path = out / "schema.json"
    schema_path.write_text(json.dumps({
        "schema_version": 1,
        "title": "256 Mathematical Wonders — corpus dataset",
        "description": "One row per wonder, compiled from content/entries and content/resources.",
        "columns": [{"name": n, "type": t, "description": d} for n, t, d in COLUMNS],
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    written.append(schema_path)
    return written
