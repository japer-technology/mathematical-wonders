"""Measure what each wonder can carry, at every page size.

Two passes, because one is not enough to be honest:

  pass one  composes each page cumulatively, item by item, so the difference
            between two compositions is an item's true cost in context;
  pass two  composes exactly the plan that pass one chose, measures it, and drops
            or restores items until it genuinely fits.

Claims and people are measured but never placed: they are web apparatus, not page
apparatus. The page fills identity, summary, symbols, declared connections, then
one image, then its caption.

    python tools/wonders/fit.py                       # every entry, every trim
    python tools/wonders/fit.py --limit 12            # a pilot
    python tools/wonders/fit.py --ids 067,146         # named entries
    python tools/wonders/fit.py --order summary,symbols,image

Writes build/fit/fit.csv and build/fit/fit.json.
"""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from wonders import build as B  # noqa: E402
from wonders import edition, loader  # noqa: E402
import yaml  # noqa: E402
from wonders.records import load_records  # noqa: E402

OUT = ROOT / "build" / "fit"

# Web-only apparatus: measured, never placed.
WEB_ONLY = ("claims", "people")

# The order a page fills in. The author's decision, recorded here: a caption is
# mandatory, so it is placed before the image — an image that cannot afford its
# caption is not placed at all.
PRINT_ORDER = ["head", "formula", "title", "connection", "summary",
               "symbols", "code", "connections", "caption", "image"]

# Everything the probe measures: the page items in order, then the web apparatus.
MEASURE_ORDER = [k for k in PRINT_ORDER if k != "image"] + list(WEB_ONLY)

# The QR block is in the template unconditionally when the trim carries a code,
# so it is never a planning decision — and it is 20 mm at A4 and 28 at A3, which
# is exactly what the large trims were overflowing by. It is charged as a box.
FIXED = ("head", "formula", "title", "connection", "code")
GAPS = {"head": 0.0, "formula": 2.5, "title": 2.4, "connection": 2.4,
        "summary": 4.0, "symbols": 5.0, "connections": 4.0,
        "claims": 4.0, "people": 4.0, "caption": 1.5, "image": 4.0,
        "code": 4.0}

# A page packed to its last millimetre spills its last block: the template's
# gaps differ from the probe's by a fraction of a millimetre per item, and the
# fractions add up. Reserve a margin no typesetter would begrudge, so that a plan
# that says "fits" produces one page rather than two.
SAFETY_MM = 10.0

# The per-item costs are marginal: each is measured as the difference between
# two compositions, so their sum is a little optimistic against a page composed
# once. The shortfall grows with the page, so the reserve does too.
SAFETY_FRACTION = 0.06


def budget(avail: float) -> float:
    return min(avail - SAFETY_MM, avail * (1.0 - SAFETY_FRACTION))

# The image tiers, in millimetres of width, square.
IMAGE_TIERS = [116, 80, 40, 25, 14]

# Body size below which an item stops being readable rather than merely present.
LEGIBLE = {"summary": 7.5, "symbols": 6.5, "connections": 6.5,
           "claims": 7.0, "people": 6.5, "caption": 6.0}

PT = 25.4 / 72.0                          # one Typst point in millimetres

# The smallest width at which each entry's mark still reads. Set when the mark is
# drawn; entries not yet drawn take the default, which is stated rather than guessed.
PLATES = ROOT / "design" / "plates.yaml"


def plate_floor(ident: str) -> tuple[float, str]:
    """The minimum legible image width for one wonder, and its status."""
    if not PLATES.exists():
        return 25.0, "undrawn"
    spec = yaml.safe_load(PLATES.read_text(encoding="utf-8")) or {}
    defaults = spec.get("defaults") or {}
    marks = spec.get("marks") or {}
    mark = marks.get(ident) or {}
    return float(mark.get("min_mm", defaults.get("min_mm", 25))), str(
        mark.get("status", defaults.get("status", "undrawn")))


def spec_for(item: dict) -> dict:
    """A trim's typographic spec, honouring a profile's explicit margins."""
    spec = edition.solve(item)
    width = float(item["width"])
    inside = item.get("margin_inside")
    outside = item.get("margin_outside")
    if inside is not None and outside is not None:
        spec["gutter"] = float(str(inside).removesuffix("mm"))
        spec["mout"] = float(str(outside).removesuffix("mm"))
        spec["mtop"] = float(str(item.get("margin_top", outside)).removesuffix("mm"))
        spec["mbot"] = float(str(item.get("margin_bottom", outside)).removesuffix("mm"))
        spec["maxw"] = round(width - spec["gutter"] - spec["mout"], 1)
        body = spec["maxw"] / (66 * 0.52) * 72 / 25.4
        spec["body"] = round(max(6.5, min(body, 34.0)), 2)
    return spec


def specs(book) -> list[dict]:
    out = [spec_for(item) for item in edition.sizes(book)]
    for name, profile in (book.config.get("profiles") or {}).items():
        item = {
            "name": f"profile-{name}",
            "label": f"{name.title()} {profile['page_width']} × {profile['page_height']}",
            "width": float(str(profile["page_width"]).removesuffix("mm")),
            "height": float(str(profile["page_height"]).removesuffix("mm")),
            "margin_inside": profile["margin_inside"],
            "margin_outside": profile["margin_outside"],
            "margin_top": profile["margin_top"],
            "margin_bottom": profile["margin_bottom"],
        }
        out.append(spec_for(item))
    return out


def entries(book, only: set[str] | None) -> list[dict]:
    data = edition._project(book)
    records = {r.id: r for r in load_records(book)}
    keep = []
    for figure in data["entries"]:
        if only and figure["id"] not in only:
            continue
        record = records.get(figure["id"])
        figure["claims"] = [] if record is None else [
            {"kind": str(c.get("kind", "")), "text": str(c.get("text", ""))}
            for c in (record.claims or [])
        ]
        figure["people"] = [] if record is None else [
            {"name": str(p.get("name", "")), "role": str(p.get("role", ""))}
            for p in (record.people or [])
        ]
        keep.append(figure)
    return keep


def query() -> list[dict]:
    cmd = [B.find_tool("typst"), "query", "design/fit.typ", "<fit>",
           "--root", str(ROOT), "--format", "json"]
    done = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        print(done.stderr[-4000:], file=sys.stderr)
        raise SystemExit("typst query failed")
    return [item.get("value", item) for item in json.loads(done.stdout)]


def plan_for(order: list[str], costs: dict[str, float], avail: float, maxw: float,
             body: float, min_mm: float = 0.0) -> dict:
    """Fill the page in the given order and report what survived.

    Each item is charged the measured difference between two compositions, so the
    cost is its true cost in context. An image is a box of known size. Anything
    that overflows, or that the trim sets below its legibility floor, is dropped
    and named; the fill continues, because a smaller item later may still fit.
    """
    avail = budget(avail)
    carried: list[str] = []
    dropped: list[str] = []
    used = 0.0
    image = 0
    caption_cost = costs.get("caption", 0.0)
    for key in order:
        if key == "caption":
            # Charged with the image, because the page renders them as one
            # block: image, a 2 mm gap, then the caption. A planner that charges
            # the caption where it sits in the order and the image separately
            # will pack a page to its last millimetre and then spill the caption.
            carried.append("caption")
            continue
        if key == "image":
            tier = next((t for t in IMAGE_TIERS
                         if t >= min_mm and t <= maxw
                         and used + GAPS["image"] + t + 2.0 + caption_cost <= avail), 0)
            if tier:
                used += GAPS["image"] + tier + 2.0 + caption_cost
                carried.append("image")
                image = tier
            else:
                dropped.append("image")
                if "caption" in carried:
                    carried.remove("caption")
                    dropped.append("caption")
            continue
        cost = costs.get(key, 0.0)
        if cost <= 0:
            continue
        if body < LEGIBLE.get(key, 0.0) or used + cost > avail:
            dropped.append(key)
        else:
            used += cost
            carried.append(key)

    return {"items": carried, "image": image, "used": round(used, 2),
            "left": round(avail - used, 2), "dropped": dropped}


def analyse(order: list[str], spec_list: list[dict], rows: list[dict],
            measured: list[dict]) -> list[dict]:
    cum: dict[tuple[str, str], dict[str, float]] = {}
    for record in measured:
        if record.get("kind") != "prefix":
            continue
        cum.setdefault((record["id"], record["size"]), {})[record["item"]] = float(record["h"]) * PT

    specs = {s["name"]: s for s in spec_list}
    out = []
    for row in rows:
        for name, spec in specs.items():
            heights = cum.get((row["id"], name))
            if not heights:
                continue
            per = spec["per"]
            avail = (spec["h"] - spec["mtop"] - spec["mbot"] - (6.0 if per == 2 else 0.0)) / per

            costs: dict[str, float] = {}
            previous = 0.0
            for key in MEASURE_ORDER:
                if key not in heights:
                    continue
                costs[key] = heights[key] - previous
                previous = heights[key]

            floor_mm, status = plate_floor(row["id"])
            record = {
                "id": row["id"], "title": row["title"], "size": name,
                "img_min_mm": floor_mm, "img_status": status,
                "label": spec["label"], "tier": spec["tier"], "per": per,
                "page_w": spec["w"], "page_h": spec["h"],
                "maxw": spec["maxw"], "body": spec["body"],
                "avail_mm": round(avail, 2),
            }
            for key, cost in costs.items():
                record[f"{key}_cost"] = round(cost, 2)

            plan = plan_for(order, costs, avail, spec["maxw"], spec["body"], floor_mm)
            record["plan"] = plan["items"]
            record["plan_image"] = plan["image"]
            record["plan_dropped"] = plan["dropped"]
            out.append(record)
    return out


def verify(order: list[str], spec_list: list[dict], records: list[dict], rounds: int = 4) -> None:
    """Measure each chosen plan exactly, then drop or restore until it truly fits."""
    specs = {s["name"]: s for s in spec_list}

    def avail_for(record: dict) -> float:
        spec = specs[record["size"]]
        per = spec["per"]
        return (spec["h"] - spec["mtop"] - spec["mbot"] - (6.0 if per == 2 else 0.0)) / per

    def add(record: dict, item: str) -> None:
        position = order.index(item)
        for at, existing in enumerate(record["plan"]):
            if order.index(existing) > position:
                record["plan"].insert(at, item)
                return
        record["plan"].append(item)

    def measure_plans() -> dict[str, float]:
        payload = [{"id": r["id"], "size": r["size"], "items": r["plan"],
                    "image": r["plan_image"]} for r in records if r["plan"]]
        (OUT / "plans.json").write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        (OUT / "mode.json").write_text(json.dumps({"prefix": False, "plans": True}), encoding="utf-8")
        return {f"{m['id']}|{m['size']}": float(m["h"]) * PT
                for m in query() if m.get("kind") == "plan"}

    for _ in range(rounds):
        measured = measure_plans()
        changed = 0
        for record in records:
            height = measured.get(f"{record['id']}|{record['size']}")
            if height is None or not record["plan"]:
                continue
            avail = budget(avail_for(record))
            spec = specs[record["size"]]

            if height > avail:
                removable = [i for i, item in enumerate(record["plan"]) if item not in FIXED]
                if not removable:
                    record["plan_note"] = "identity alone overflows"
                    continue
                index = removable[-1]
                if record["plan"][index] == "image":
                    record["plan_image"] = 0
                record["plan_dropped"].append(record["plan"].pop(index))
                changed += 1
                continue

            # Room to spare: put back the first dropped item that fits with a
            # safety margin, so an early drop does not leave the page half empty.
            left = avail - height
            for candidate in order:
                if candidate not in record["plan_dropped"]:
                    continue
                if candidate == "image":
                    cap = record.get("caption_cost", 0.0)
                    tier = next((t for t in IMAGE_TIERS
                                 if t >= record.get("img_min_mm", 0.0)
                                 and t <= spec["maxw"]
                                 and GAPS["image"] + t + 2.0 + cap <= left - 3.0), 0)
                    if not tier:
                        continue
                    add(record, "image")
                    record["plan_image"] = tier
                    if "caption" in record["plan_dropped"] and cap > 0:
                        add(record, "caption")
                        record["plan_dropped"].remove("caption")
                else:
                    if spec["body"] < LEGIBLE.get(candidate, 0.0):
                        continue
                    if record.get(f"{candidate}_cost", 1e9) > left - 3.0:
                        continue
                    add(record, candidate)
                record["plan_dropped"].remove(candidate)
                changed += 1
                break
        if not changed:
            break

    # Final pass: measure, and drop only where a restored item still overflows.
    for _ in range(3):
        measured = measure_plans()
        again = False
        for record in records:
            height = measured.get(f"{record['id']}|{record['size']}")
            if height is None:
                continue
            record["plan_mm"] = round(height, 2)
            record["plan_left_mm"] = round(budget(avail_for(record)) - height, 2)
            if height <= budget(avail_for(record)) + 0.01:
                continue
            removable = [i for i, item in enumerate(record["plan"]) if item not in FIXED]
            if not removable:
                record["plan_note"] = "identity alone overflows"
                continue
            index = removable[-1]
            if record["plan"][index] == "image":
                record["plan_image"] = 0
            record["plan_dropped"].append(record["plan"].pop(index))
            record.pop("plan_mm", None)
            record.pop("plan_left_mm", None)
            again = True
        if not again:
            break

    (OUT / "mode.json").write_text(json.dumps({"prefix": False, "plans": False}), encoding="utf-8")


def write(order: list[str], records: list[dict]) -> None:
    columns = ["id", "title", "size", "label", "tier", "per", "page_w", "page_h", "maxw",
               "body", "avail_mm", "img_min_mm", "img_status"]
    for key in MEASURE_ORDER:
        columns.append(f"{key}_cost")
    columns += ["plan_mm", "plan_left_mm", "plan_image", "plan_note"]

    for record in records:
        record["plan"] = ";".join(record.get("plan", []))
        record["plan_dropped"] = ";".join(record.get("plan_dropped", []))
    columns += ["plan", "plan_dropped"]

    (OUT / "fit.json").write_text(json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")
    with (OUT / "fit.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for record in records:
            writer.writerow({k: record.get(k, "") for k in columns})


def summary(records: list[dict]) -> None:
    by_size: dict[str, list[dict]] = {}
    for record in records:
        by_size.setdefault(record["size"], []).append(record)

    order = sorted(by_size, key=lambda n: (by_size[n][0]["tier"],
                                           by_size[n][0]["page_w"] * by_size[n][0]["page_h"]))
    head = (f"{'size':<20} {'tier':<8} {'per':>3} {'body':>5} {'avail':>6} {'plan':>6} "
            f"{'items':>5} {'sym':>4} {'img':>4} {'tier':>4} {'left':>5} {'full':>4}")
    print(head)
    print("-" * len(head))
    for name in order:
        rows = by_size[name]
        spec = rows[0]
        med = lambda key, _rows=rows: sorted(r.get(key, 0) for r in _rows)[len(_rows) // 2]  # noqa: E731
        counts = sorted(len(r["plan"].split(";")) if r["plan"] else 0 for r in rows)
        images = [r["plan_image"] for r in rows]
        common = max(set(images), key=images.count)
        with_image = sum(1 for r in rows if r["plan_image"])
        symbols = sum(1 for r in rows if "symbols" in r["plan"].split(";"))
        full = sum(1 for r in rows if r.get("plan_left_mm", -1) >= 0)
        print(f"{name[:20]:<20} {spec['tier']:<8} {spec['per']:>3} {spec['body']:>5.1f} "
              f"{med('avail_mm'):>6.1f} {med('plan_mm'):>6.1f} {counts[len(counts) // 2]:>5} "
              f"{symbols:>4} {with_image:>4} {common:>4} {med('plan_left_mm'):>5.1f} {full:>4}")
    print(f"\n{len(records)} plans across {len(by_size)} sizes, "
          f"{len({r['id'] for r in records})} entries.")


def main(argv: list[str] | None = None) -> int:
    global MEASURE_ORDER
    parser = argparse.ArgumentParser(description="Measure what fits at every page size")
    parser.add_argument("--limit", type=int, default=0, help="first N entries only")
    parser.add_argument("--ids", default="", help="comma-separated entry ids")
    parser.add_argument("--order", default="", help="comma-separated fill order")
    args = parser.parse_args(argv)

    only = {x.strip() for x in args.ids.split(",") if x.strip()} or None
    order = [x.strip() for x in args.order.split(",") if x.strip()] or PRINT_ORDER
    unknown = [k for k in order if k not in PRINT_ORDER]
    if unknown:
        print(f"unknown items: {', '.join(unknown)}", file=sys.stderr)
        return 2
    MEASURE_ORDER = [k for k in order if k != "image"] + list(WEB_ONLY)

    book = loader.load_book()
    spec_list = specs(book)
    rows = entries(book, only)
    if args.limit:
        rows = rows[: args.limit]
    if not rows:
        print("no entries selected", file=sys.stderr)
        return 1

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "specs.json").write_text(json.dumps(spec_list, ensure_ascii=False), encoding="utf-8")
    (OUT / "entries.json").write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
    (OUT / "order.json").write_text(json.dumps(MEASURE_ORDER), encoding="utf-8")
    (OUT / "mode.json").write_text(json.dumps({"prefix": True, "plans": False}), encoding="utf-8")

    print(f"pass one: {len(rows)} entries × {len(spec_list)} page sizes …", file=sys.stderr)
    measured = query()
    records = analyse(order, spec_list, rows, measured)

    print("pass two: measuring each chosen plan exactly …", file=sys.stderr)
    verify(order, spec_list, records)

    write(order, records)
    summary(records)
    print(f"\nwrote {OUT / 'fit.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
