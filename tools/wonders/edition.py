"""The art editions: one engine, every trim.

A trim is two numbers. Everything else — how many wonders a page holds, how
large the type, how wide the gutter, whether the page carries a mark — is
solved from those two numbers, so a new size is one line in book.yaml and no
new layout.

The rule that keeps every size honest:

    body size = measure / (66 characters × 0.52 em), clamped 6.5–34 pt

so the line lands near 66 characters at every trim. The clamp is what makes the
extremes: at the miniature it bottoms out and the page settles at about 36
characters; at the giant it tops out and the page becomes a plate.

Information follows the area, and the mark follows the information: a card or a
plate small enough carries no code at all; a gallery page carries a 20 mm one; a
folio plate a 28–35 mm one.
"""
from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

from pypdf import PdfReader

from . import build as B
from .records import load_records

OUT = B.OUT["machine"].parent  # build/


def sizes(book) -> list[dict]:
    return list(book.config.get("editions") or [])


def solve(item: dict) -> dict:
    """Derive the whole typographic spec from a trim."""
    w, h = float(item["width"]), float(item["height"])
    area = w * h / 100.0                      # cm²

    if area < 120:
        tier, per = "micro", 1
    elif area < 250:
        tier, per = "pocket", 2
    elif area < 500:
        tier, per = "plate", 1
    elif area < 1200:
        tier, per = "gallery", 1
    else:
        tier, per = "folio", 1

    short = min(w, h)
    mout = max(4.0, round(0.075 * short, 1))
    gutter = min(12.7 if per == 1 else 9.6, round(0.22 * w, 1))
    text_w = w - gutter - mout

    body = text_w / (66 * 0.52) * 72 / 25.4   # mm per em → pt
    body = max(6.5, min(body, 34.0))

    # The formula is the page's subject, so it grows with the tier rather than
    # with the body size alone; Typst then fits it to the measure.
    multiple = {"micro": 1.5, "pocket": 1.35, "plate": 1.7,
                "gallery": 2.2, "folio": 3.0}[tier]

    code_mm = 0.0
    if tier == "gallery":
        code_mm = max(20.0, 0.06 * w)
    elif tier == "folio":
        code_mm = max(28.0, 0.07 * w)

    return {
        "name": item["name"],
        "label": item.get("label", item["name"]),
        "w": w, "h": h, "tier": tier, "per": per,
        "gutter": round(gutter, 1), "mout": mout, "mtop": mout, "mbot": mout,
        "maxw": round(text_w, 1),
        "body": round(body, 2),
        "title": round(min(max(body * 1.9, 8.0), 96.0), 2),
        "formula": round(min(max(body * multiple, 8.0), 200.0), 2),
        "kicker": round(max(5.0, body * 0.55), 2),
        "ghost": round(min(short * 0.28, text_w * 0.55), 1),
        "rule": round(max(8.0, text_w * 0.12), 1),
        "code_mm": round(code_mm, 1),
        "show_date": tier in ("plate", "gallery", "folio"),
        "show_summary": tier in ("gallery", "folio"),
        "show_symbols": tier == "folio",
        "pages": 17 + math.ceil(256 / per),
        "spine_mm": round((17 + math.ceil(256 / per)) * 0.0572, 1),
        "weight_g": round((w * h / 1e6) * 0.1 * (17 + math.ceil(256 / per)) * 1000),
    }


def _project(book) -> dict:
    """One record per wonder: the fields any edition may ask for."""
    figures = []
    math_map = B.typst_math_map(book)
    records = {r.id: r for r in load_records(book)}
    for entry in book.entries:
        figure = B.poster_data(book, entry, math_map.get(entry.id, ""))
        record = records.get(entry.id)
        display = ""
        if record is not None:
            chron = record.chronology
            if chron.get("status") != "unknown":
                display = str(chron.get("display") or "")
        figure["date"] = display
        figures.append(figure)

    # One compile per bad gloss, exactly as the poster pipeline does: a string
    # Typst refuses falls back to the author's own words before any page is set.
    refs: list[tuple[dict, str, int | None, str]] = []
    for figure in figures:
        if figure.get("math"):
            refs.append((figure, "math", None, figure["math"]))
        for key in ("summaryParts", "connectionParts"):
            for index, part in enumerate(figure[key]):
                if part.get("m"):
                    refs.append((figure, key, index, part["m"]))
        for index, symbol in enumerate(figure["symbols"]):
            if symbol.get("m"):
                refs.append((figure, "symbols", index, symbol["m"]))
    if refs:
        for (figure, key, index, _), good in zip(refs, B._compilable([r[3] for r in refs]), strict=True):
            if good:
                continue
            if key == "math":
                figure["math"] = ""
            elif key == "symbols":
                figure["symbols"][index]["m"] = ""
            else:
                figure[key][index] = {"t": figure[key][index].get("raw", "")}

    return {
        "book": {"title": book.title, "author": book.config.get("author", "")},
        "parts": [
            {"numeral": part["numeral"], "title": part["title"],
             "intro": str(part.get("intro") or "").strip()}
            for part in book.parts
        ],
        "entries": figures,
    }


def build(book, only: list[str] | None = None, out: Path | None = None,
          per_part: bool = False) -> list[dict]:
    typst = B.find_tool("typst")
    root = Path(out) if out else OUT / "editions"
    root.mkdir(parents=True, exist_ok=True)
    data = _project(book)
    (root / "entries.json").write_text(
        json.dumps(data, ensure_ascii=False), encoding="utf-8", newline="\n")

    wanted = set(only) if only else None
    results = []
    for item in sizes(book):
        if wanted and item["name"] not in wanted:
            continue
        spec = solve(item)
        specs = root / "specs"
        specs.mkdir(exist_ok=True)
        (specs / f"{spec['name']}.json").write_text(
            json.dumps(spec, indent=1), encoding="utf-8", newline="\n")

        folder = root / spec["name"]
        folder.mkdir(exist_ok=True)
        wrapper = root / f"_{spec['name']}.typ"
        wrapper.write_text(
            '#import "/design/edition.typ": edition\n'
            f'#edition(json("/build/editions/entries.json"), '
            f'json("/build/editions/specs/{spec["name"]}.json"))\n',
            encoding="utf-8", newline="\n")
        target = folder / f"{spec['name']}.pdf"
        proc = subprocess.run(
            [typst, "compile", str(wrapper), str(target), "--root", str(B.ROOT)],
            capture_output=True, text=True, encoding="utf-8", errors="replace")
        wrapper.unlink(missing_ok=True)
        if proc.returncode != 0:
            spec["error"] = proc.stderr.strip().splitlines()[-1][:300] if proc.stderr.strip() else "compile failed"
            results.append(spec)
            continue

        spec["pages_actual"] = len(PdfReader(str(target)).pages)
        spec["spine_actual_mm"] = round(spec["pages_actual"] * 0.0572, 1)
        spec["bytes"] = target.stat().st_size
        results.append(spec)

        # A physical edition can also be issued as one book per chapter: the
        # same spec, the same page, a subset of the parts. Sixteen thin volumes
        # weigh less than one brick and each opens with its own chapter page.
        if per_part:
            for part in data["parts"]:
                subset = dict(data)
                subset["parts"] = [part]
                subset["entries"] = [e for e in data["entries"]
                                     if e["part"] == part["numeral"]]
                vname = f"{spec['name']}-{part['numeral'].lower()}"
                (root / f"entries-{vname}.json").write_text(
                    json.dumps(subset, ensure_ascii=False), encoding="utf-8", newline="\n")
                vspec = dict(spec)
                vspec["name"] = vname
                vspec["label"] = f"{spec['label']} · Part {part['numeral']}"
                vspec["pages"] = 2 + len(subset["entries"])
                (specs / f"{vname}.json").write_text(
                    json.dumps(vspec, indent=1), encoding="utf-8", newline="\n")
                vwrapper = root / f"_{vname}.typ"
                vwrapper.write_text(
                    '#import "/design/edition.typ": edition\n'
                    f'#edition(json("/build/editions/entries-{vname}.json"), '
                    f'json("/build/editions/specs/{vname}.json"))\n',
                    encoding="utf-8", newline="\n")
                vtarget = folder / f"part-{part['numeral'].lower()}.pdf"
                proc = subprocess.run(
                    [typst, "compile", str(vwrapper), str(vtarget), "--root", str(B.ROOT)],
                    capture_output=True, text=True, encoding="utf-8", errors="replace")
                vwrapper.unlink(missing_ok=True)
                row = dict(vspec)
                if proc.returncode != 0:
                    row["error"] = "compile failed"
                else:
                    row["pages_actual"] = len(PdfReader(str(vtarget)).pages)
                    row["spine_actual_mm"] = round(row["pages_actual"] * 0.0572, 1)
                    row["bytes"] = vtarget.stat().st_size
                results.append(row)

    (root / "manifest.json").write_text(
        json.dumps(results, indent=1), encoding="utf-8", newline="\n")
    return results
