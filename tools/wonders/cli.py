"""Command line interface for the publishing system.

Every build is a single command, and every command works on Windows, Linux and
macOS without a POSIX shell:

    python wonders.py status
    python wonders.py validate
    python wonders.py build all
    python wonders.py posters --ids 067 --sizes A4,square --formats pdf,png
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import build, edition, editorial_audit, loader, migrate, notation, qr, records, validate, views
from .paths import OUT, ROOT


def _book():
    return loader.load_book()


def cmd_status(args: argparse.Namespace) -> int:
    book = _book()
    stats = book.stats()
    print(f"{book.title} — {stats['entries']} wonders in {stats['parts']} parts")
    print(f"words: {stats['words']:,} · recorded gaps: {stats['gaps']}")
    print("by kind:   " + ", ".join(f"{k}={v}" for k, v in sorted(stats["by_kind"].items())))
    print("by status: " + ", ".join(f"{k}={v}" for k, v in sorted(stats["by_status"].items())))
    print()
    artefacts = [
        OUT["pdf"] / "256-mathematical-wonders-print.pdf",
        OUT["pdf"] / "256-mathematical-wonders-digital.pdf",
        OUT["pdf"] / "cover-print.pdf",
        OUT["docx"] / "256-mathematical-wonders.docx",
        OUT["epub"] / "256-mathematical-wonders.epub",
        OUT["html"] / "index.html",
        OUT["html"] / "catalogue.html",
        OUT["text"] / "256-mathematical-wonders.txt",
        OUT["machine"] / "book.md",
    ]
    for path in artefacts:
        if path.exists():
            size = path.stat().st_size
            print(f"  present  {path.relative_to(ROOT).as_posix():52s} {size:>10,} bytes")
        else:
            print(f"  missing  {path.relative_to(ROOT).as_posix()}")
    # Posters are grouped by file type and size, so count the rendered files
    # and leave the per-wonder JSON data out of the total.
    poster_files = ([p for p in OUT["posters"].rglob("*")
                     if p.is_file() and p.suffix in build.POSTER_SUFFIXES]
                    if OUT["posters"].exists() else [])
    if poster_files:
        print(f"  posters: {len(poster_files)} files")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    book = _book()
    report = validate.run_validation()
    path = validate.write_report(report, book)
    counts = report.counts
    print(f"{report.checks} checks · {counts['error']} errors · "
          f"{counts['warning']} warnings · {counts['note']} notes")
    print(f"report: {path.relative_to(ROOT).as_posix()}")
    return 0 if report.ok else 1


def cmd_audit(args: argparse.Namespace) -> int:
    book = _book()
    for path in editorial_audit.run(book):
        print(f"report: {path.relative_to(ROOT).as_posix()}")
    return 0


def cmd_catalogue(args: argparse.Namespace) -> int:
    book = _book()
    paths = loader.write_catalogue(book)
    for path in paths:
        print(f"wrote {path.relative_to(ROOT).as_posix()} ({path.stat().st_size:,} bytes)")
    return 0


def cmd_migrate(args: argparse.Namespace) -> int:
    return migrate.run(force=args.force)


def cmd_build(args: argparse.Namespace) -> int:
    targets = args.targets or ["all"]
    book = _book()
    loader.write_catalogue(book)
    source = build.assemble(book)
    results: dict[str, Path] = {"markdown": source}

    if "text" in targets or "all" in targets:
        results["text"] = build.build_text(book)
    if "word" in targets or "docx" in targets or "all" in targets:
        results["docx"] = build.build_docx(book, source)
    if "epub" in targets or "all" in targets:
        cover = results.get("cover") or build.build_cover_ebook(book)
        results["cover"] = cover
        results["epub"] = build.build_epub(book, source, cover)
    if "web" in targets or "html" in targets or "all" in targets:
        results["html"] = build.build_html(book, source)
    if "pdf" in targets or "book" in targets or "all" in targets:
        results["pdf"] = build.build_pdf(book, source, "print")
        results["pdf_digital"] = build.build_pdf(book, source, "digital")
        if args.pdf_standard:
            results["pdf_archival"] = build.build_pdf(book, source, "digital",
                                                pdf_standard=args.pdf_standard)
        results["cover_print"] = build.build_cover_print(
            book, build.count_pages(results["pdf"]))
    if "posters" in targets or (args.posters and "all" in targets):
        ids = [i.strip() for i in (args.ids or "").split(",") if i.strip()]
        if "posters" in targets and not ids:
            ids = ["067"]
        sizes = [s.strip() for s in (args.sizes or "A4").split(",")]
        formats = [f.strip() for f in (args.formats or "pdf").split(",")]
        for path in build.build_posters(book, ids, sizes, formats):
            # The same wonder appears once per size and format; the relative
            # path is what tells the four files apart.
            results[f"poster:{path.relative_to(OUT['posters']).as_posix()}"] = path
    elif "all" in targets:
        print("posters: skipped — `make posters-all`, or `make all POSTERS=1` to include them")

    for name, path in results.items():
        print(f"{name:22s} {path.relative_to(ROOT).as_posix():58s} {path.stat().st_size:>10,}")
    return 0


def cmd_posters(args: argparse.Namespace) -> int:
    book = _book()
    ids = [i.strip() for i in (args.ids or "").split(",") if i.strip()]
    if args.all:
        ids = []
    sizes = [s.strip() for s in (args.sizes or "A4,A3,A2,square").split(",")]
    formats = [f.strip() for f in (args.formats or "pdf,svg,png").split(",")]
    produced = build.build_posters(book, ids, sizes, formats)
    print(f"{len(produced)} poster files in {OUT['posters'].relative_to(ROOT).as_posix()}/")
    return 0


def cmd_proof(args: argparse.Namespace) -> int:
    formats = tuple(f.strip() for f in args.formats.split(",") if f.strip())

    if not args.watch:
        book = _book()
        produced = build.build_proof(book, args.id, formats)
        for name, path in produced.items():
            print(f"{name:9s} {path.relative_to(ROOT).as_posix():48s} "
                  f"{path.stat().st_size:>8,}")
        return 0

    # Watch mode exists so the loop can close without leaving the editor: save a
    # file, and the proof of that wonder is rebuilt a second later. The catalogue
    # is reloaded every time, so front matter edits take effect too.
    import time

    book = _book()
    if args.id not in book.by_id:
        print(f"no wonder with id {args.id}", file=sys.stderr)
        return 1
    entry_path = book.by_id[args.id].path
    print(f"watching {entry_path.relative_to(ROOT).as_posix()} "
          f"({','.join(formats)}); Ctrl+C to stop")
    last = -1.0
    try:
        while True:
            stamp = entry_path.stat().st_mtime
            if stamp != last:
                last = stamp
                when = time.strftime("%H:%M:%S")
                try:
                    produced = build.build_proof(loader.load_book(), args.id, formats)
                    shown = produced.get("pdf") or produced.get("html") or produced["markdown"]
                    print(f"[{when}] rebuilt -> {shown.relative_to(ROOT).as_posix()}")
                except build.BuildError as exc:
                    print(f"[{when}] BUILD FAILED\n{exc}")
            time.sleep(0.7)
    except KeyboardInterrupt:
        print("\nstopped")
    return 0


def cmd_notation(args: argparse.Namespace) -> int:
    """Inspect what the notation converter makes of a string."""
    result = notation.convert(args.text)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


def cmd_records(args: argparse.Namespace) -> int:
    """Summarise the resource layer: coverage, provenance, dates, claims."""
    book = _book()
    cov = records.coverage(book)
    print(f"records: {cov.present}/{cov.total}")
    print("by tier:       " + ", ".join(f"{k}={v}" for k, v in sorted(cov.by_tier.items())))
    print("by provenance: " + ", ".join(f"{k}={v}" for k, v in sorted(cov.by_provenance.items())))
    print("by date status:" + " " + ", ".join(f"{k}={v}" for k, v in sorted(cov.by_status.items())))
    print("by era:        " + ", ".join(f"{k}={v}" for k, v in sorted(cov.by_era.items())))
    print(f"with a citable basis: {cov.with_basis} · claims: {cov.claims} · "
          f"people named: {cov.people}")
    print(f"primary exits: {cov.with_primary_exit} · plates: {cov.with_plate}")
    if cov.missing:
        print(f"\nmissing ({len(cov.missing)}): " + " ".join(cov.missing))
    print("\nby part:")
    for part in book.parts:
        ids = [e.id for e in book.entries_in(part["numeral"])]
        have = sum(1 for i in ids if i not in cov.missing)
        print(f"  {part['numeral']:>4}  {have:>2}/{len(ids):<2}  {part['title']}")
    return 0


def cmd_record_check(args: argparse.Namespace) -> int:
    """Audit records against their entries, the schema and the bibliography."""
    book = _book()
    only = {i.strip() for i in (args.ids or "").split(",") if i.strip()} or None
    findings = records.audit(book, only)
    errors = [f for f in findings if f.level == "error"]
    warnings = [f for f in findings if f.level == "warning"]
    for f in errors:
        print(f"  E {f.where}: {f.message} [{f.rule}]")
    for f in warnings[:args.limit]:
        print(f"  W {f.where}: {f.message} [{f.rule}]")
    if len(warnings) > args.limit:
        print(f"  … {len(warnings) - args.limit} more warnings")
    print(f"records checked: {len(only) if only else len(book.entries)} · "
          f"errors: {len(errors)} · warnings: {len(warnings)}")
    if errors:
        return 1
    if args.strict and warnings:
        return 1
    return 0


def cmd_record_draft(args: argparse.Namespace) -> int:
    """Print (or write) a starting record for one wonder."""
    book = _book()
    entry = book.by_id.get(args.id)
    if entry is None:
        print(f"no entry {args.id}", file=sys.stderr)
        return 2
    if args.write:
        path = records.write_skeleton(entry)
        print(f"wrote {path.relative_to(ROOT).as_posix()}")
    else:
        print(records.skeleton(entry), end="")
    return 0


def cmd_views(args: argparse.Namespace) -> int:
    """Build every view, or prove that the views are sound."""
    book = _book()
    if args.check:
        problems = views.check(book)
        for problem in problems[:args.limit]:
            print(f"  E {problem}")
        print(f"views checked · problems: {len(problems)}")
        return 1 if problems else 0
    only = {i.strip() for i in (args.only or "").split(",") if i.strip()} or None
    written = views.build(book, only=only)
    site = sum(1 for p in written if p.suffix == ".html")
    print(f"{len(written)} files written ({site} pages)")
    return 0


def cmd_qr(args: argparse.Namespace) -> int:
    """Generate the mark each wonder page carries.

    The address is a parameter on the single-file edition, so a code is a
    function of the entry id and one value in book.yaml: nothing per entry is
    authored, stored in the manuscript or committed.
    """
    book = _book()
    ids = [i.strip() for i in (args.ids or "").split(",") if i.strip()]
    written = build.write_codes(book, OUT["qr"], ids or None)
    total = sum(path.stat().st_size for path in written.values())
    print(f"{len(written)} code(s) in build/qr/ ({total:,} bytes): "
          f"{qr.base_address(book)}?w=NNN for the wonders, "
          f"{qr.base_address(book)} for the book")
    return 0


def cmd_edition(args: argparse.Namespace) -> int:
    """Build the art editions: one engine, every trim in book.yaml."""
    book = _book()
    only = None
    if args.sizes and args.sizes != "all":
        only = [s.strip() for s in args.sizes.split(",") if s.strip()]
    results = edition.build(book, only, per_part=args.per_part)
    spilled = []
    for r in results:
        if "error" in r:
            print(f"{r['name']:18} FAILED  {r['error']}")
            continue
        spill = r.get("spill", 0)
        flag = "" if spill == 0 else f"  SPILL +{spill} pp ({r['pages']} planned)"
        if spill:
            spilled.append(r["name"])
        print(f"{r['name']:18} {r['label']:20} {r['w']:.0f} × {r['h']:.0f} mm  "
              f"{r['pages_actual']:4d} pp  spine {r['spine_actual_mm']:5.1f} mm  "
              f"{r['bytes'] / 1e6:6.1f} MB{flag}")
    if spilled:
        # The edition is still written — it is the artefact the author may want to
        # look at — but the run is not a success, because a page that spills is a
        # page whose plan did not survive the render.
        print(f"\n{len(spilled)} of {len(results)} trims spilled: {', '.join(spilled)}")
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="wonders",
        description="Build, validate and publish 256 Mathematical Wonders.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_status = sub.add_parser("status", help="summarise the catalogue and artefacts")
    p_status.set_defaults(func=cmd_status)

    p_validate = sub.add_parser("validate", help="run all quality checks")
    p_validate.set_defaults(func=cmd_validate)

    p_audit = sub.add_parser("audit", help="editorial audit: dates, spoken "
                                           "descriptions, ranked gaps")
    p_audit.set_defaults(func=cmd_audit)

    p_catalogue = sub.add_parser("catalogue", help="export the machine-readable catalogue")
    p_catalogue.set_defaults(func=cmd_catalogue)

    p_migrate = sub.add_parser("migrate", help="re-import the archived manuscript")
    p_migrate.add_argument("--force", action="store_true",
                           help="rewrite imported entries (hand-authored ones are kept)")
    p_migrate.set_defaults(func=cmd_migrate)

    p_build = sub.add_parser("build", help="build publication formats")
    p_build.add_argument("targets", nargs="*",
                         help="all, pdf, book, word, epub, web, text, posters")
    p_build.add_argument("--ids", help="comma-separated wonder ids for posters")
    p_build.add_argument("--sizes", help="comma-separated A4,A3,A2,square")
    p_build.add_argument("--formats", help="comma-separated pdf,svg,png")
    p_build.add_argument("--posters", action="store_true",
                         help="with `build all`, also build all 256 posters (slow)")
    p_build.add_argument("--pdf-standard", default="a-2b",
                         help="PDF standard for the archival copy (default a-2b; ua-1 is not achievable while inline mathematics has no alt text)")
    p_build.set_defaults(func=cmd_build)

    p_posters = sub.add_parser("posters", help="generate posters")
    p_posters.add_argument("--ids", help="comma-separated ids, e.g. 067,129")
    p_posters.add_argument("--all", action="store_true", help="every wonder")
    p_posters.add_argument("--sizes", default="A4,A3,A2,square")
    p_posters.add_argument("--formats", default="pdf,svg,png")
    p_posters.set_defaults(func=cmd_posters)

    p_proof = sub.add_parser("proof", help="render one wonder for quick review")
    p_proof.add_argument("id", help="wonder id, e.g. 067")
    p_proof.add_argument("--formats", default="pdf,html",
                         help="comma-separated: pdf,html,docx")
    p_proof.add_argument("--watch", action="store_true",
                         help="rebuild whenever the entry file changes")
    p_proof.set_defaults(func=cmd_proof)

    p_notation = sub.add_parser("notation", help="show the conversion of one expression")
    p_notation.add_argument("text")
    p_notation.set_defaults(func=cmd_notation)

    p_records = sub.add_parser("records", help="summarise the resource layer")
    p_records.set_defaults(func=cmd_records)

    p_check = sub.add_parser("record-check", help="audit records against entries and sources")
    p_check.add_argument("--ids", help="comma-separated ids, e.g. 067,129")
    p_check.add_argument("--strict", action="store_true", help="warnings fail the check")
    p_check.add_argument("--limit", type=int, default=40, help="warnings to print")
    p_check.set_defaults(func=cmd_record_check)

    p_draft = sub.add_parser("record-draft", help="print a starting record for one wonder")
    p_draft.add_argument("id", help="wonder id, e.g. 067")
    p_draft.add_argument("--write", action="store_true", help="write it to content/resources/")
    p_draft.set_defaults(func=cmd_record_draft)

    p_views = sub.add_parser("views", help="build the derived views (site, citations, dataset)")
    p_views.add_argument("--check", action="store_true",
                         help="coverage, determinism and internal links")
    p_views.add_argument("--only", help="comma-separated view ids")
    p_views.add_argument("--limit", type=int, default=40)
    p_views.set_defaults(func=cmd_views)

    p_qr = sub.add_parser("qr", help="generate the QR codes the printed pages carry")
    p_qr.add_argument("--ids", help="comma-separated ids, e.g. 067,129")
    p_qr.set_defaults(func=cmd_qr)

    p_edition = sub.add_parser("edition", help="build the art editions at every trim")
    p_edition.add_argument("--sizes", help="comma-separated names, or 'all'")
    p_edition.add_argument("--per-part", action="store_true",
                           help="also issue one book per chapter")
    p_edition.set_defaults(func=cmd_edition)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except build.BuildError as error:
        print(f"wonders: error: {error}", file=sys.stderr)
        return 2
    except FileNotFoundError as error:
        print(f"wonders: error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
