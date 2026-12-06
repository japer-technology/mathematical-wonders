"""One-way, lossless import of the archived manuscript into the catalogue.

The archive copy under ``archive/original-import/`` is the record of what the
author delivered.  This tool reads it and writes one structured file per wonder
under ``content/entries/``.  It never edits the archive, and it refuses to
overwrite an entry that has been hand-authored (``editorial.imported: false``).
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

import yaml

from . import notation
from .loader import count_words
from .paths import (BACK_MATTER, ENTRIES, EXPORT, FRONT_MATTER,
                    MANUSCRIPT_SOURCE, PARTS_FILE, ROOT)

CONTENT_PARTS_DIR = ROOT / "content"

# Part metadata: a classification decision, not a historical claim.
PART_META = {
    "I": ("numbers-foundations", "foundations of mathematics",
          ["numbers", "proof", "infinity"]),
    "II": ("algebra-combinatorics", "algebra and combinatorics",
           ["algebra", "combinatorics", "discrete-mathematics"]),
    "III": ("geometry-trigonometry", "geometry",
            ["geometry", "trigonometry"]),
    "IV": ("calculus-analysis", "analysis",
           ["calculus", "analysis", "limits"]),
    "V": ("complex-numbers", "complex analysis",
          ["complex-numbers", "analysis"]),
    "VI": ("number-theory", "number theory", ["number-theory", "primes"]),
    "VII": ("linear-algebra", "linear algebra",
            ["linear-algebra", "matrices", "eigenvalues"]),
    "VIII": ("algebra-symmetry", "abstract algebra",
             ["groups", "symmetry", "abstract-algebra"]),
    "IX": ("topology", "topology",
           ["topology", "geometry", "invariants"]),
    "X": ("probability-statistics", "probability and statistics",
          ["probability", "statistics"]),
    "XI": ("information-computation", "information and computation",
           ["information", "computation", "complexity"]),
    "XII": ("differential-equations", "differential equations",
            ["differential-equations", "dynamics", "chaos"]),
    "XIII": ("mechanics-fields", "classical physics",
             ["physics", "mechanics", "fields"]),
    "XIV": ("relativity-gravity", "relativity and gravitation",
            ["relativity", "gravity", "cosmology"]),
    "XV": ("quantum-mechanics", "quantum theory",
           ["quantum-mechanics", "particle-physics"]),
    "XVI": ("entropy-emergence", "statistical mechanics and complexity",
            ["entropy", "emergence", "information"]),
}

ENTRY_RE = re.compile(r"^## (\d{3})\. (.+)$")
PART_RE = re.compile(r"^# ([IVX]+)\. (.+)$")
LABEL_RE = re.compile(r"^\*\*(.+?)\.?\*\*\s*(.*)$")
STOPWORDS = {"a", "an", "the", "of", "and", "or", "to", "in", "on", "for"}

BASE_GAPS = [
    "historical origin and attribution not researched",
    "no citations or sources recorded",
    "symbol table not authored",
    "worked example or demonstration not authored",
    "connections to other entries not specified",
]


def slugify(title: str, limit: int = 52) -> str:
    text = unicodedata.normalize("NFKD", title)
    text = "".join(c for c in text if not unicodedata.combining(c))
    # Apostrophes vanish rather than becoming hyphens: "Euler's" -> "euler".
    text = re.sub(r"['\u2018\u2019]s\b", "", text)
    text = re.sub(r"['\u2018\u2019`\u00b4]", "", text)
    text = text.replace("\u2013", "-").replace("\u2014", "-")
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    words, out = text.split("-"), []
    for word in words:
        if word and not (len(out) >= 2 and word in STOPWORDS):
            out.append(word)
    return "-".join(out)[:limit].strip("-")


def _clean_paragraph(lines: list[str]) -> str:
    text = "\n".join(lines).strip()
    text = re.sub(r"[ \t]+$", "", text, flags=re.M)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def parse_manuscript(path: Path) -> dict:
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    text = raw.decode("utf-8-sig")
    lines = text.splitlines()

    part_idx = [(i, m.group(1), m.group(2)) for i, l in enumerate(lines)
                if (m := PART_RE.match(l))]
    entry_idx = [(i, m.group(1), m.group(2)) for i, l in enumerate(lines)
                 if (m := ENTRY_RE.match(l))]

    parts = []
    for n, (i, numeral, title) in enumerate(part_idx):
        end = part_idx[n + 1][0] if n + 1 < len(part_idx) else len(lines)
        intro_lines = []
        for line in lines[i + 1:end]:
            if line.startswith("## "):
                break
            intro_lines.append(line)
        slug, discipline, themes = PART_META[numeral]
        parts.append({
            "numeral": numeral,
            "slug": slug,
            "title": title.strip(),
            "discipline": discipline,
            "themes": themes,
            "intro": _clean_paragraph(intro_lines),
        })

    def part_for(line_no: int) -> dict:
        current = None
        for p_i, numeral, _title in part_idx:
            if p_i < line_no:
                current = numeral
        return next(p for p in parts if p["numeral"] == current)

    entries = []
    for n, (i, number, title) in enumerate(entry_idx):
        end = entry_idx[n + 1][0] if n + 1 < len(entry_idx) else len(lines)
        block = lines[i + 1:end]
        # trim an epilogue or heading that follows the final entry
        cut = [k for k, l in enumerate(block) if l.startswith("# ")]
        if cut:
            block = block[:cut[0]]

        form = None
        body: list[str] = []
        expect_form_value = False
        for line in block:
            stripped = line.strip()
            if stripped.startswith("**The form**"):
                expect_form_value = True
                continue
            if expect_form_value and stripped:
                candidate = stripped.strip("`").strip()
                if candidate:
                    form = candidate
                    expect_form_value = False
                    continue
            body.append(line)
        entries.append({
            "id": number,
            "title": title.strip(),
            "part": part_for(i),
            "form": form,
            "body": _clean_paragraph(body),
        })

    # front and back matter, verbatim
    def slice_between(start_pat: str, end_pat: str) -> str:
        start = next(k for k, l in enumerate(lines) if re.match(start_pat, l))
        end = next(k for k, l in enumerate(lines) if k > start and re.match(end_pat, l))
        return _clean_paragraph(lines[start + 1:end])

    preface = slice_between(r"^## Preface$", r"^## How to read this book$")
    how_to = slice_between(r"^## How to read this book$", r"^# I\. ")
    epilogue = slice_between(r"^# Epilogue", r"^$^")
    return {"sha256": digest, "parts": parts, "entries": entries,
            "preface": preface, "how_to_read": how_to, "epilogue": epilogue}


def body_sections(body: str) -> list[str]:
    """Labels of the run-in sections present in an imported body."""
    labels = []
    for para in body.split("\n\n"):
        m = LABEL_RE.match(para.strip())
        if m:
            labels.append(re.sub(r"[^a-z0-9]+", "-", m.group(1).lower()).strip("-"))
    return labels


def build_entry(entry: dict, source_sha: str) -> tuple[dict, dict]:
    conv = notation.convert(entry["form"])
    # The canonical prose count (loader.count_words): words are words, maths
    # is maths. Counting the raw body here would stamp every re-imported entry
    # with the retired math-inclusive figure and fail the words.count gate.
    words = count_words(entry["body"])
    gaps = list(BASE_GAPS)
    if conv["kind"] in ("math", "mixed"):
        gaps.insert(1, "derivation or proof not authored")
    if conv["kind"] == "statement":
        gaps.insert(1, "given as a verbal statement; confirm whether a canonical formula exists")
    if conv["kind"] == "absent":
        gaps.insert(1, "no explicit formula in the imported text")

    meta = {
        "id": entry["id"],
        "slug": slugify(entry["title"]),
        "title": entry["title"],
        "part": {
            "numeral": entry["part"]["numeral"],
            "slug": entry["part"]["slug"],
            "title": entry["part"]["title"],
        },
        "discipline": entry["part"]["discipline"],
        "themes": entry["part"]["themes"],
        "expression": {
            "kind": conv["kind"],
            "latex": conv["latex"],
            "source": conv["source"],
            "confidence": conv["confidence"],
            "notes": conv["reasons"],
        },
        "symbols": [],
        "connections": [],
        "sources": [],
        "status": "draft",
        "accessibility": {
            "spoken": conv["spoken"],
            "status": "auto" if conv["spoken"] else "missing",
        },
        "editorial": {
            "imported": True,
            "word_count": words,
            "sections": body_sections(entry["body"]),
            "gaps": gaps,
        },
        "provenance": {
            "source_file": "archive/original-import/256_Mathematical_Wonders.md",
            "source_sha256": source_sha,
            "imported": _dt.date.today().isoformat(),
        },
    }
    report = {
        "id": entry["id"],
        "title": entry["title"],
        "kind": conv["kind"],
        "confidence": conv["confidence"],
        "source": conv["source"],
        "latex": conv["latex"],
        "reasons": conv["reasons"],
    }
    return meta, report


def render_entry(meta: dict, body: str) -> str:
    front = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False,
                           default_flow_style=False, width=88)
    return f"---\n{front}---\n\n{body}\n"


def run(force: bool = False, dry_run: bool = False) -> int:
    data = parse_manuscript(MANUSCRIPT_SOURCE)
    if len(data["entries"]) != 256:
        print(f"ABORT: expected 256 entries, found {len(data['entries'])}", file=sys.stderr)
        return 1

    ENTRIES.mkdir(parents=True, exist_ok=True)
    (FRONT_MATTER).mkdir(parents=True, exist_ok=True)
    (BACK_MATTER).mkdir(parents=True, exist_ok=True)
    EXPORT.mkdir(parents=True, exist_ok=True)

    written, skipped = 0, []
    report = []
    for entry in data["entries"]:
        meta, rep = build_entry(entry, data["sha256"])
        report.append(rep)
        target = ENTRIES / f"{meta['id']}-{meta['slug']}.md"
        if target.exists():
            existing = target.read_text(encoding="utf-8")
            authored = "imported: false" in existing
            if authored or not force:
                skipped.append(target.name)
                continue
        if not dry_run:
            target.write_text(render_entry(meta, entry["body"]), encoding="utf-8")
        written += 1

    if dry_run:
        print(f"[dry run] would write {written} entries, skip {len(skipped)}")
        return 0

    PARTS_FILE.write_text(
        yaml.safe_dump(data["parts"], allow_unicode=True, sort_keys=False,
                       default_flow_style=False, width=88),
        encoding="utf-8")

    (FRONT_MATTER / "preface.md").write_text(
        "---\ntitle: \"Preface\"\n---\n\n" + data["preface"] + "\n", encoding="utf-8")
    (FRONT_MATTER / "how-to-read.md").write_text(
        "---\ntitle: \"How to read this book\"\n---\n\n" + data["how_to_read"] + "\n",
        encoding="utf-8")
    (BACK_MATTER / "epilogue.md").write_text(
        "---\ntitle: \"Epilogue: The recurring pattern\"\n---\n\n"
        + data["epilogue"] + "\n", encoding="utf-8")

    (EXPORT / "migration-report.json").write_text(
        json.dumps({"source": str(MANUSCRIPT_SOURCE.name),
                    "sha256": data["sha256"],
                    "imported": _dt.date.today().isoformat(),
                    "entries": report}, indent=2, ensure_ascii=False),
        encoding="utf-8")

    # Windows text mode writes CRLF; the repository stores LF so that diffs and
    # generated artefacts are identical on every platform.
    for folder in (ENTRIES, FRONT_MATTER, BACK_MATTER, EXPORT, CONTENT_PARTS_DIR):
        paths = (list(folder.glob("*.md")) + list(folder.glob("*.json"))
                 + list(folder.glob("*.yaml")))
        for path in paths:
            blob = path.read_bytes()
            if b"\r\n" in blob:
                path.write_bytes(blob.replace(b"\r\n", b"\n"))

    stats: dict[str, int] = {}
    for rep in report:
        key = f"{rep['kind']}/{rep['confidence']}"
        stats[key] = stats.get(key, 0) + 1
    summary = {
        "entries": len(data["entries"]),
        "written": written,
        "skipped": len(skipped),
        "by_kind_confidence": dict(sorted(stats.items())),
        "needs_review": sum(1 for r in report if r["confidence"] in ("low", "medium")),
    }
    (EXPORT / "migration-summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8")

    print(json.dumps(summary, indent=2))
    if skipped:
        print("skipped (authored or existing):", ", ".join(skipped[:8]),
              "…" if len(skipped) > 8 else "")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(force="--force" in sys.argv))
