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

from . import build, loader, migrate, notation, validate
from .paths import BUILD, OUT, ROOT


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
    posters = sorted(OUT["posters"].glob("*.*")) if OUT["posters"].exists() else []
    if posters:
        print(f"  posters: {len(posters)} files")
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
    if "posters" in targets:
        ids = [i.strip() for i in (args.ids or "067").split(",") if i.strip()]
        sizes = [s.strip() for s in (args.sizes or "A4").split(",")]
        formats = [f.strip() for f in (args.formats or "pdf").split(",")]
        for path in build.build_posters(book, ids, sizes, formats):
            results[f"poster:{path.name}"] = path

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


def cmd_notation(args: argparse.Namespace) -> int:
    """Inspect what the notation converter makes of a string."""
    result = notation.convert(args.text)
    print(json.dumps(result, indent=2, ensure_ascii=False))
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

    p_catalogue = sub.add_parser("catalogue", help="export the machine-readable catalogue")
    p_catalogue.set_defaults(func=cmd_catalogue)

    p_migrate = sub.add_parser("migrate", help="re-import the archived manuscript")
    p_migrate.add_argument("--force", action="store_true",
                           help="rewrite imported entries (hand-authored ones are kept)")
    p_migrate.set_defaults(func=cmd_migrate)

    p_build = sub.add_parser("build", help="build publication formats")
    p_build.add_argument("targets", nargs="*",
                         help="all, pdf, book, digital, word, epub, web, text, posters")
    p_build.add_argument("--ids", help="comma-separated wonder ids for posters")
    p_build.add_argument("--sizes", help="comma-separated A4,A3,A2,square")
    p_build.add_argument("--formats", help="comma-separated pdf,svg,png")
    p_build.add_argument("--pdf-standard", default="a-2b",
                         help="PDF standard for the archival copy (default a-2b; ua-1 is not achievable while inline mathematics has no alt text)")
    p_build.set_defaults(func=cmd_build)

    p_posters = sub.add_parser("posters", help="generate posters")
    p_posters.add_argument("--ids", help="comma-separated ids, e.g. 067,129")
    p_posters.add_argument("--all", action="store_true", help="every wonder")
    p_posters.add_argument("--sizes", default="A4,A3,A2,square")
    p_posters.add_argument("--formats", default="pdf,svg,png")
    p_posters.set_defaults(func=cmd_posters)

    p_notation = sub.add_parser("notation", help="show the conversion of one expression")
    p_notation.add_argument("text")
    p_notation.set_defaults(func=cmd_notation)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
