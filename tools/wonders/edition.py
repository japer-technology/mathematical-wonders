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

Information follows the area, and the mark follows the information: a plate
small enough carries no per-wonder code, and instead one code for the whole
book on its title page; a gallery page carries a 20 mm wonder code; a folio
plate a 28–35 mm one.
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import time
import yaml
from pathlib import Path

from pypdf import PdfReader

from . import build as B
from .qr import base_address
from .records import load_records

OUT = B.OUT["machine"].parent  # build/


def _write_text(path: Path, text: str, attempts: int = 5) -> Path:
    """Write a build file, retrying while a syncer or scanner holds it open.

    This repository lives inside OneDrive, which opens each new file just after
    it appears; a write landing in that window fails on Windows with
    ``OSError: [Errno 22] Invalid argument`` and took the whole edition sweep
    down at a5. A short retry clears it. Build files are cheaper to rewrite
    than to explain.
    """
    for attempt in range(attempts):
        try:
            path.write_text(text, encoding="utf-8", newline="\n")
            return path
        except OSError:
            if attempt == attempts - 1:
                raise
            time.sleep(0.25 * (attempt + 1))
    return path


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

    # The mark is placed at the size the ladder gives this trim.
    image_mm = {"micro": 25.0, "pocket": 25.0, "plate": 40.0,
                "gallery": 40.0, "folio": 116.0}[tier]

    code_mm = 0.0
    if tier == "gallery":
        code_mm = max(20.0, 0.06 * w)
    elif tier == "folio":
        code_mm = max(28.0, 0.07 * w)

    # A trim that carries no per-wonder codes carries one code for the whole
    # book instead: a route to the digital edition that never depends on the
    # page's size. The address makes a 29-module version-3 code, so 16 mm
    # gives 0.43 mm per module — above the 0.40 mm print floor — and larger
    # trims get a larger mark up to the book's standard 20 mm.
    book_code_mm = 0.0
    if code_mm == 0.0:
        book_code_mm = min(20.0, max(16.0, round(0.16 * short, 1)))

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
        "book_code_mm": round(book_code_mm, 1),
        "image_mm": round(min(image_mm, round(text_w, 1)), 1),
        "show_date": tier in ("plate", "gallery", "folio"),
        "show_summary": tier in ("gallery", "folio"),
        "show_symbols": tier == "folio",
        "pages": 17 + math.ceil(256 / per),
        "spine_mm": round((17 + math.ceil(256 / per)) * 0.0572, 1),
        "weight_g": round((w * h / 1e6) * 0.1 * (17 + math.ceil(256 / per)) * 1000),
    }


def _plans() -> dict:
    """The measured plan per trim and wonder: which items fit, and how big the mark.

    Produced by tools/wonders/fit.py. Absent until that has run, in which case the
    template falls back to its tier ladder rather than failing.
    """
    path = OUT / "fit" / "fit.json"
    if not path.exists():
        return {}
    plans: dict = {}
    for record in json.loads(path.read_text(encoding="utf-8")):
        items = [x for x in str(record.get("plan", "")).split(";") if x]
        if not items:
            continue
        plans.setdefault(record["size"], {})[record["id"]] = {
            "items": items,
            "image_mm": float(record.get("plan_image", 0) or 0),
        }
    return plans


def _marks() -> dict[str, str]:
    """The drawn marks, by entry id, as paths relative to the project root."""
    folder = B.ROOT / "design" / "plates"
    if not folder.exists():
        return {}
    return {path.stem: f"/design/plates/{path.name}"
            for path in sorted(folder.glob("*.svg"))
            if not path.stem.endswith("-small")}


def _captions() -> dict[str, str]:
    """Authored captions, by entry id. A mark without a caption is not placed."""
    path = B.ROOT / "design" / "plate-captions.yaml"
    if not path.exists():
        return {}
    return {str(k): str(v) for k, v in (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).items()}


def _project(book) -> dict:
    """One record per wonder: the fields any edition may ask for."""
    figures = []
    math_map = B.typst_math_map(book)
    records = {r.id: r for r in load_records(book)}
    marks = _marks()
    captions = _captions()
    for entry in book.entries:
        figure = B.poster_data(book, entry, math_map.get(entry.id, ""))
        record = records.get(entry.id)
        display = ""
        if record is not None:
            chron = record.chronology
            if chron.get("status") != "unknown":
                display = str(chron.get("display") or "")
        figure["date"] = display
        figure["image"] = marks.get(entry.id, "")
        figure["caption"] = captions.get(entry.id, "")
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

    # The part emblems, if they have been drawn: a wreath of the part's sixteen
    # marks, for the chapter opener.
    emblems = Path(B.ROOT) / "design" / "emblems"

    return {
        "book": {"title": book.title, "author": book.config.get("author", ""),
                 "year": int(book.config.get("year", 2026)),
                 "address": base_address(book),
                 "address_display": base_address(book).replace("https://", "").replace("http://", "")},
        "plans": _plans(),
        "parts": [
            {"numeral": part["numeral"], "title": part["title"],
             "intro": str(part.get("intro") or "").strip(),
             "emblem": (f"/design/emblems/part-{part['numeral']}.svg"
                        if (emblems / f"part-{part['numeral']}.svg").exists() else "")}
            for part in book.parts
        ],
        "entries": figures,
    }


def _claim_build_lock(specs: Path):
    """One sweep at a time.

    Two editions running together write the same PDFs and the same log, and the
    artefacts end up a mix of the two — which happened twice while this pipeline
    was being finished. A lock cannot make that correct; it can only refuse it.
    """
    lock = specs / ".building"
    if lock.exists():
        age = time.time() - lock.stat().st_mtime
        if age < 3600:
            held = lock.read_text(encoding="utf-8").strip()
            raise SystemExit(
                f"an edition build is already running ({held}, {age/60:.0f} min). "
                f"If that is wrong, delete {lock}")
    lock.write_text(f"pid {os.getpid()} at {time.strftime('%H:%M:%S')}", encoding="utf-8")
    return lock


def build(book, only: list[str] | None = None, out: Path | None = None,
          per_part: bool = False) -> list[dict]:
    typst = B.find_tool("typst")
    root = Path(out) if out else OUT / "editions"
    root.mkdir(parents=True, exist_ok=True)
    data = _project(book)
    _write_text(root / "entries.json", json.dumps(data, ensure_ascii=False))

    wanted = set(only) if only else None
    specs_dir = root / "specs"
    specs_dir.mkdir(exist_ok=True)
    lock = _claim_build_lock(specs_dir)
    results = []
    try:
      for item in sizes(book):
        if wanted and item["name"] not in wanted:
            continue
        spec = solve(item)
        specs = specs_dir
        _write_text(specs / f"{spec['name']}.json", json.dumps(spec, indent=1))

        folder = root / spec["name"]
        folder.mkdir(exist_ok=True)
        wrapper = root / f"_{spec['name']}.typ"
        _write_text(
            wrapper,
            '#import "/design/edition.typ": edition\n'
            f'#edition(json("/build/editions/entries.json"), '
            f'json("/build/editions/specs/{spec["name"]}.json"))\n')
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
        # The gate. A page whose planned content does not fit flows onto a second
        # one, so the page count is the only evidence that the plan survived the
        # render. Anything else is a silent spill.
        spec["spill"] = spec["pages_actual"] - spec["pages"]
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
                _write_text(root / f"entries-{vname}.json",
                            json.dumps(subset, ensure_ascii=False))
                vspec = dict(spec)
                vspec["name"] = vname
                vspec["label"] = f"{spec['label']} · Part {part['numeral']}"
                vspec["pages"] = 2 + len(subset["entries"])
                _write_text(specs / f"{vname}.json", json.dumps(vspec, indent=1))
                vwrapper = root / f"_{vname}.typ"
                _write_text(
                    vwrapper,
                    '#import "/design/edition.typ": edition\n'
                    f'#edition(json("/build/editions/entries-{vname}.json"), '
                    f'json("/build/editions/specs/{vname}.json"))\n')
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
    finally:
        lock.unlink(missing_ok=True)

    # The manifest is the record of the whole ladder, not just this run. A
    # filtered build (--sizes a6) used to overwrite it with a single record and
    # leave the file claiming the book existed at one trim.
    manifest_path = root / "manifest.json"
    previous: list[dict] = []
    if manifest_path.exists():
        try:
            previous = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            previous = []
    touched = {r.get("name", "") for r in results}

    def trim_of(record: dict) -> str:
        """The trim a record belongs to: its own name, or the variant's prefix."""
        name = str(record.get("name", ""))
        match = [item["name"] for item in sizes(book)
                 if name == item["name"] or name.startswith(item["name"] + "-")]
        return max(match, key=len) if match else ""

    order = {item["name"]: index for index, item in enumerate(sizes(book))}
    merged = [record for record in previous
              if record.get("name") not in touched and trim_of(record)] + results
    merged.sort(key=lambda record: order.get(trim_of(record), 999))

    _write_text(manifest_path, json.dumps(merged, indent=1))
    return results
