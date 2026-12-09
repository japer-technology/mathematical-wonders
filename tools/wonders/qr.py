"""One deterministic QR code per wonder, addressed by parameter.

The printed wonder marks carry the single-file edition's address and one
parameter::

    https://www.japer.tools/mw.html?w=067

The small art editions carry one code for the whole book, which is the base
address with no parameter.  Nothing else.  The generator takes values — an id,
a base address, a folder — and derives what it writes; no caller passes a path
it could have computed.

Modules are emitted as filled path runs, not strokes.  A printed page is
rasterised at press resolution, and a one-module stroke landing on a half pixel
is the failure a filled square cannot have.  The SVG carries a viewBox, so the
same file scales to the printed box in Typst, in an inline ``<svg>``, or on a
proof sheet.

The size is a consequence of the address, not of taste; the real figures for
the current address live in the generated manifest (build/qr/manifest.json)::

    https://www.japer.tools/mw.html?w=067
    minimum box at 0.40 mm per module
    printed box in the book             20 mm
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import segno

DEFAULT_BASE = "https://www.japer.tools/mw.html"
BOOK = "book"          # the whole-book code's stem in build/qr/
LEVEL = "q"           # 25% recovery; pinned, never boosted
BORDER = 4            # the ISO quiet zone, in modules
PRINT_MM = 20.0       # the printed width, including the quiet zone
PITCH_FLOOR_MM = 0.40


def _write(path: Path, text: str) -> None:
    """Write with a short retry: the build tree lives in a OneDrive-synced
    folder, and a write landing in the syncer's window dies with EINVAL."""
    import time

    for attempt in range(5):
        try:
            path.write_text(text, encoding="utf-8", newline="\n")
            return
        except OSError:
            if attempt == 4:
                raise
            time.sleep(0.25)


def base_address(book) -> str:
    """The address every printed code carries, from one place in book.yaml."""
    return str(book.config.get("app_url") or DEFAULT_BASE)


def resolver_url(entry_id: str, base: str) -> str:
    """The printed address: one static file, one parameter, nothing else."""
    return f"{base}?w={entry_id}"


def svg_text(url: str) -> tuple[str, int, int]:
    """Return (SVG text, version, modules including the quiet zone)."""
    code = segno.make(url, error=LEVEL, boost_error=False)
    version = int(code.version)  # a QR version, never a micro-QR string
    matrix = code.matrix
    modules = len(matrix) + 2 * BORDER
    runs = []
    for y, row in enumerate(matrix, start=BORDER):
        x = 0
        while x < len(row):
            if row[x]:
                run = 1
                while x + run < len(row) and row[x + run]:
                    run += 1
                runs.append(f"M{x + BORDER} {y}h{run}v1h-{run}z")
                x += run
            else:
                x += 1
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {modules} {modules}" '
        f'width="{modules}" height="{modules}" shape-rendering="crispEdges">'
        f'<path fill="#000000" d="{"".join(runs)}"/>'
        "</svg>\n"
    )
    return svg, version, modules


def write_book_code(book, folder: Path) -> dict:
    """Write the whole-book code: the base address, no entry parameter.

    The small art editions carry one of these on the title page, because a
    trim that cannot hold the full text still needs a route to the digital
    edition.  It is the same address the wonder codes point at, minus ``?w``.
    """
    folder.mkdir(parents=True, exist_ok=True)
    url = base_address(book)
    svg, version, modules = svg_text(url)
    target = folder / f"{BOOK}.svg"
    _write(target, svg)
    return {
        "url": url,
        "bytes": len(url.encode("utf-8")),
        "version": version,
        "modules": modules,
        "sha256": hashlib.sha256(svg.encode("utf-8")).hexdigest(),
    }


def write_codes(book, folder: Path, ids: list[str] | None = None) -> dict[str, Path]:
    """Write one SVG per wonder, plus a manifest of what was generated.

    Derived output: the codes are committed, never authored, and never the
    only place a fact lives.  The manifest records the address each file carries
    and its hash, so a print run can be reconciled with the source that made it.
    """
    folder.mkdir(parents=True, exist_ok=True)
    base = base_address(book)
    wanted = set(ids) if ids else None
    written: dict[str, Path] = {}
    rows = []
    for entry in book.entries:
        if wanted is not None and entry.id not in wanted:
            continue
        url = resolver_url(entry.id, base)
        svg, version, modules = svg_text(url)
        target = folder / f"{entry.id}.svg"
        _write(target, svg)
        written[entry.id] = target
        rows.append({
            "id": entry.id,
            "url": url,
            "bytes": len(url.encode("utf-8")),
            "version": version,
            "modules": modules,
            "print_mm": PRINT_MM,
            "pitch_mm": round(PRINT_MM / modules, 3),
            "sha256": hashlib.sha256(svg.encode("utf-8")).hexdigest(),
        })
    if wanted is None:
        book_row = write_book_code(book, folder)
        written[BOOK] = folder / f"{BOOK}.svg"
        manifest = folder / "manifest.json"
        _write(manifest,
               json.dumps({"base": base, "level": LEVEL, "border": BORDER,
                           "print_mm": PRINT_MM, "codes": rows,
                           "book": book_row},
                          indent=1, sort_keys=True) + "\n")
    return written
