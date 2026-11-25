"""Build a compact extract of build/fit/fit.json for the sizing viewer.

    python tools/wonders/fit_extract.py

Writes build/fit/extract.json: the page sizes, the items, and one row per wonder
per size, as arrays rather than objects so the preview can carry all 7 424 rows.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIT = ROOT / "build" / "fit" / "fit.json"
OUT = ROOT / "build" / "fit" / "extract.json"

ITEMS = ["head", "formula", "title", "connection", "summary", "symbols",
         "connections", "claims", "people", "caption"]


def main() -> int:
    records = json.loads(FIT.read_text(encoding="utf-8"))

    sizes: dict[str, dict] = {}
    for record in records:
        sizes.setdefault(record["size"], {
            "name": record["size"],
            "label": record["label"],
            "tier": record["tier"],
            "per": record["per"],
            "page_w": record["page_w"],
            "page_h": record["page_h"],
            "maxw": record["maxw"],
            "body": record["body"],
        })
    order = sorted(sizes.values(), key=lambda s: (s["tier"], s["page_w"] * s["page_h"]))
    index = {s["name"]: i for i, s in enumerate(order)}

    entries: dict[str, dict] = {}
    rows = []
    for record in records:
        entries.setdefault(record["id"], {"id": record["id"], "title": record["title"]})
        carried = record["plan"].split(";") if record["plan"] else []
        dropped = record["plan_dropped"].split(";") if record["plan_dropped"] else []
        row = [
            record["id"],
            index[record["size"]],
            carried,
            dropped,
            record.get("plan_image", 0),
            record.get("plan_mm", 0),
            record.get("plan_left_mm", 0),
            record["avail_mm"],
            record.get("img_min_mm", 0),
        ]
        for item in ITEMS:
            row.append(record.get(f"{item}_cost", 0))
        rows.append(row)

    payload = {
        "sizes": order,
        "items": ITEMS,
        "entries": sorted(entries.values(), key=lambda e: e["id"]),
        "rows": rows,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(rows)} rows, {len(order)} sizes, {OUT.stat().st_size / 1024:.0f} kB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
