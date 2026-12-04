"""Quality assurance: catalogue integrity, manuscript hygiene, artefact checks.

Every rule reports as ``error`` (blocks a release), ``warning`` (needs an author
decision), or ``note`` (informational).  The distinction matters: an incomplete
entry is not a build failure, but a duplicate ID or a broken reference is.

Automated checks cannot prove a theorem or verify a historical claim.  They check
structure, references, notation and artefacts only; mathematical and historical
review remain human procedures (see docs/03-publishing.md).
"""
from __future__ import annotations

import json
import os
import re
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

import jsonschema

from .loader import STATUS_LADDER, Book, load_book
from .paths import BUILD, ROOT, SCHEMA

SCHEMA_FILE = SCHEMA / "entry.schema.json"
REPORTS = BUILD / "reports"

# Phrases that make prose read as machine-generated filler.  Treated as warnings:
# the author may use them deliberately, but each one deserves a second look.
BANNED = {
    "delve": "filler verb",
    "tapestry": "cliché",
    "testament to": "empty superlative",
    "it is important to note": "throat-clearing",
    "in conclusion": "throat-clearing",
    "navigate the complexities": "cliché",
    "ever-evolving": "cliché",
    "game-changer": "hype",
    "seamlessly": "hype",
    "leverage": "jargon verb",
    "utilize": "jargon verb",
    "in today's world": "cliché",
    "unlock the": "hype",
    "revolutionize": "hype",
    "paradigm shift": "cliché",
    "at the end of the day": "cliché",
}

REQUIRED_FONTS = ("Libertinus Serif", "DejaVu Sans Mono")

# GitHub will not render a directory listing with more than a thousand entries,
# and a release zip unpacks into the same shape, so no folder in the repository
# or its generated tree may grow past this.  A generated set that multiplies by
# entry must be split into subfolders (see build.poster_target).
DIRECTORY_LIMIT = 1000
SKIP_DIRS = {".git", ".venv", "__pycache__", "node_modules", ".pytest_cache",
             ".ruff_cache", ".mypy_cache"}


@dataclass
class Finding:
    level: str
    rule: str
    message: str
    where: str = ""


@dataclass
class Report:
    findings: list[Finding] = field(default_factory=list)
    checks: int = 0

    def add(self, level: str, rule: str, message: str, where: str = "") -> None:
        self.findings.append(Finding(level, rule, message, where))

    def error(self, rule: str, message: str, where: str = "") -> None:
        self.add("error", rule, message, where)

    def warn(self, rule: str, message: str, where: str = "") -> None:
        self.add("warning", rule, message, where)

    def note(self, rule: str, message: str, where: str = "") -> None:
        self.add("note", rule, message, where)

    @property
    def counts(self) -> dict[str, int]:
        out = {"error": 0, "warning": 0, "note": 0}
        for finding in self.findings:
            out[finding.level] = out.get(finding.level, 0) + 1
        return out

    @property
    def ok(self) -> bool:
        return self.counts["error"] == 0


def check_catalogue(book: Book, report: Report, schema: dict) -> None:
    ids = [entry.id for entry in book.entries]
    expected = [f"{n:03d}" for n in range(1, 257)]
    report.checks += 1
    if ids != expected:
        missing = sorted(set(expected) - set(ids))
        extra = sorted(set(ids) - set(expected))
        duplicates = sorted({i for i in ids if ids.count(i) > 1})
        if missing:
            report.error("catalogue.complete", f"missing ids: {', '.join(missing[:12])}")
        if extra:
            report.error("catalogue.range", f"ids outside 001-256: {', '.join(extra[:12])}")
        if duplicates:
            report.error("catalogue.unique", f"duplicate ids: {', '.join(duplicates)}")
        if not (missing or extra or duplicates):
            report.error("catalogue.order", "entries are not in identifier order")

    slugs = [entry.slug for entry in book.entries]
    report.checks += 1
    for slug in sorted({s for s in slugs if slugs.count(s) > 1}):
        report.error("catalogue.slug", f"duplicate slug: {slug}")

    report.checks += 1
    for entry in book.entries:
        if entry.path.name != f"{entry.id}-{entry.slug}.md":
            report.error("catalogue.filename",
                         f"filename {entry.path.name} does not match id-slug", entry.id)

    report.checks += 1
    for entry in book.entries:
        try:
            jsonschema.validate(entry.meta, schema)
        except jsonschema.ValidationError as exc:
            report.error("schema", f"{exc.message} at {list(exc.absolute_path)}", entry.id)


def check_expressions(book: Book, report: Report) -> None:
    for entry in book.entries:
        expression = entry.expression
        report.checks += 1
        if entry.kind in ("math", "mixed"):
            latex = expression.get("latex") or ""
            if not latex.strip():
                report.error("expression.missing", "kind is a formula but no LaTeX is recorded", entry.id)
                continue
            if latex.count("{") != latex.count("}"):
                report.error("expression.braces", "unbalanced braces in LaTeX", entry.id)
            if latex.count("(") != latex.count(")"):
                report.warn("expression.parens", "unbalanced parentheses in LaTeX", entry.id)
            stray = sorted({c for c in latex if ord(c) > 127})
            if stray:
                report.error("expression.ascii",
                             f"unconverted characters in LaTeX: {' '.join(stray)}", entry.id)
            bare = re.sub(r"\\text\{[^}]*\}", " ", latex)
            bare = re.sub(r"\\[A-Za-z]+", " ", bare)
            bare = re.sub(r"\{[^}]*\}", " ", bare)
            suspicious = re.findall(r"[A-Za-z]{4,}", bare)
            if suspicious:
                report.warn("expression.words",
                            f"letters in math mode may be prose: {', '.join(sorted(set(suspicious))[:5])}",
                            entry.id)
        if entry.kind == "statement":
            if not (expression.get("source") or "").strip():
                report.error("expression.statement", "verbal statement is empty", entry.id)
        if entry.kind == "absent":
            report.warn("expression.absent",
                        "no expression recorded; supply one or confirm the entry is prose-only",
                        entry.id)
        confidence = expression.get("confidence")
        if confidence in ("low", "medium"):
            report.note("notation.review",
                        f"notation conversion is {confidence}: {'; '.join(expression.get('notes') or [])[:160]}",
                        entry.id)


def check_accessibility(book: Book, report: Report) -> None:
    for entry in book.entries:
        report.checks += 1
        spoke = (entry.meta.get("accessibility") or {}).get("spoken")
        status = (entry.meta.get("accessibility") or {}).get("status")
        if entry.kind in ("math", "mixed") and not spoke:
            report.error("a11y.spoken", "equation has no spoken description", entry.id)
        if status == "auto":
            report.note("a11y.review",
                        "spoken description is machine-generated and needs editorial review", entry.id)
        if status == "missing" and entry.kind in ("math", "mixed"):
            report.error("a11y.missing", "accessibility status is missing for a formula", entry.id)


def check_references(book: Book, report: Report) -> None:
    known = set(book.by_id)
    for entry in book.entries:
        report.checks += 1
        for target in entry.meta.get("connections") or []:
            if target not in known:
                report.error("ref.connection",
                             f"connection points at missing wonder {target}", entry.id)
            if target == entry.id:
                report.error("ref.self", "entry connects to itself", entry.id)
        for key in entry.meta.get("sources") or []:
            bib = ROOT / "research" / "references.bib"
            text = bib.read_text(encoding="utf-8") if bib.exists() else ""
            if key not in text:
                report.error("ref.source", f"citation key {key} not in references.bib", entry.id)


def check_bibliography_syntax(report: Report) -> None:
    """The bibliography must be real BibTeX: unique keys, comma-separated fields.

    A verification pass that appends a note after a field without a separator
    comma, or a duplicate key introduced by a merge, breaks every BibTeX
    parser while a validator that only greps keys stays green.
    """
    bib = ROOT / "research" / "references.bib"
    report.checks += 1
    if not bib.exists():
        report.error("bib.missing", "references.bib is missing")
        return
    text = bib.read_text(encoding="utf-8")
    keys = re.findall(r"@\w+\{([^,\s]+)", text)
    for key in sorted({k for k in keys if keys.count(k) > 1}):
        report.error("bib.duplicate", f"duplicate bibliography key {key}")
    # A field assignment on a new line directly after a closing brace: the
    # separator comma between the two fields is missing.
    for hit in re.findall(r"\}[ \t]*\r?\n[ \t]*[A-Za-z][A-Za-z0-9_\-]*"
                          r"[ \t]*=[ \t]*[\{][^\n]{0,48}", text):
        report.error("bib.separator",
                     f"bibliography field missing its separator comma near: "
                     f"{' '.join(hit.split())[:64]}")


def check_manuscript_hygiene(book: Book, report: Report) -> None:
    for entry in book.entries:
        body = entry.body
        report.checks += 1
        # A decoded escape (\t in \tau, \f in \frac) leaves a control character
        # where a backslash used to be.  It prints as a wrong symbol, or as
        # nothing, so it is an error rather than a style warning.
        controls = sorted({hex(ord(c)) for c in body
                           if ord(c) < 32 and ord(c) not in (10, 13)})
        if controls:
            report.error("body.control",
                         "control character(s) " + ", ".join(controls) + " in the body: "
                         "a backslash escape was decoded (tab, form feed or backspace)",
                         entry.id)
        lowered = body.lower()
        for phrase, reason in BANNED.items():
            if phrase in lowered:
                report.warn("style.banned", f"'{phrase}' ({reason})", entry.id)
        # Only a double space *inside* a line is a typographic fault; leading
        # indentation is Markdown structure (list continuations, code).
        if any(re.search(r"\S {2,}\S", line.strip()) for line in body.splitlines()):
            report.warn("style.spacing", "double space in body text", entry.id)
        if re.search(r"\b\w+'\w+", body) and "'" in body:
            report.warn("style.apostrophe",
                        "straight apostrophe found; the manuscript uses typographic quotes", entry.id)
        if re.search(r"\bcolour", lowered) and re.search(r"\bcolor\b", lowered):
            report.warn("style.spelling", "mixes British and American spelling", entry.id)
        if len(body.split()) < 40:
            report.note("editorial.thin", f"only {len(body.split())} words", entry.id)


def check_status(book: Book, report: Report) -> None:
    for entry in book.entries:
        report.checks += 1
        if entry.status not in STATUS_LADDER:
            report.error("status.unknown", f"status '{entry.status}' is not on the ladder", entry.id)
        if entry.status in ("author-approved", "publication-ready"):
            problems = []
            if not entry.meta.get("symbols"):
                problems.append("no symbol table")
            if not entry.meta.get("sources"):
                problems.append("no sources")
            if (entry.meta.get("accessibility") or {}).get("status") != "reviewed":
                problems.append("accessibility not reviewed")
            for problem in problems:
                report.error("status.premature",
                             f"status is {entry.status} but entry has {problem}", entry.id)


def check_artefacts(book: Book, report: Report) -> None:
    pdf = BUILD / "pdf" / "256-mathematical-wonders-print.pdf"
    report.checks += 1
    if pdf.exists():
        from pypdf import PdfReader
        reader = PdfReader(str(pdf))
        if len(reader.pages) < 50:
            report.error("artefact.pdf", f"PDF has only {len(reader.pages)} pages")
        meta = reader.metadata
        if not meta or not meta.title:
            report.warn("artefact.pdf", "PDF has no title metadata")
        else:
            report.note("artefact.pdf", f"{len(reader.pages)} pages, title '{meta.title}'")
        try:
            outline = reader.outline
        except Exception:
            outline = []
        if not outline:
            report.warn("artefact.pdf", "PDF has no bookmarks/outline")
        front = "".join((page.extract_text() or "") for page in reader.pages[:12])
        for needed in ("Preface", "Numbers"):
            if needed not in front:
                report.warn("artefact.pdf", f"front matter '{needed}' not found in first pages")
    else:
        report.warn("artefact.pdf", "print PDF not built")

    docx = BUILD / "docx" / "256-mathematical-wonders.docx"
    report.checks += 1
    if docx.exists():
        with zipfile.ZipFile(docx) as archive:
            document = archive.read("word/document.xml").decode("utf-8")
        equations = document.count("<m:oMath")
        headings = document.count('w:val="Heading2"')
        if equations < 100:
            report.error("artefact.docx",
                         f"only {equations} native Word equations; expected one per formula")
        if headings < 200:
            report.warn("artefact.docx", f"only {headings} Heading 2 paragraphs")
        report.note("artefact.docx", f"{equations} native equations, {headings} level-2 headings")
    else:
        report.warn("artefact.docx", "Word edition not built")

    epub = BUILD / "epub" / "256-mathematical-wonders.epub"
    report.checks += 1
    if epub.exists():
        with zipfile.ZipFile(epub) as archive:
            names = archive.namelist()
            if "mimetype" not in names:
                report.error("artefact.epub", "EPUB has no mimetype entry")
            else:
                first = archive.infolist()[0]
                if first.filename != "mimetype" or first.compress_type != zipfile.ZIP_STORED:
                    report.error("artefact.epub", "mimetype must be the first, uncompressed entry")
                if archive.read("mimetype") != b"application/epub+zip":
                    report.error("artefact.epub", "mimetype content is wrong")
            opf = [n for n in names if n.endswith(".opf")]
            nav = [n for n in names if n.endswith("nav.xhtml") or n.endswith("toc.xhtml")]
            if not opf:
                report.error("artefact.epub", "no OPF package document")
            if not nav:
                report.error("artefact.epub", "no navigation document (EPUB 3 requires one)")
            maths = sum(archive.read(n).decode("utf-8", "ignore").count("<math")
                        for n in names if n.endswith((".xhtml", ".html")))
            if maths < 100:
                report.error("artefact.epub",
                             f"only {maths} MathML expressions found; mathematics may not survive")
            report.note("artefact.epub", f"{len(names)} files, {maths} MathML expressions")
    else:
        report.warn("artefact.epub", "EPUB edition not built")

    html = BUILD / "html" / "index.html"
    report.checks += 1
    if html.exists():
        text = html.read_text(encoding="utf-8")
        anchors = len(re.findall(r'id="w\d{3}"', text))
        if anchors < 250:
            report.error("artefact.html", f"only {anchors} stable wonder anchors")
        if text.count("<math") < 100:
            report.error("artefact.html", "MathML missing from the web edition")
        if "catalogue.html" not in text:
            report.warn("artefact.html", "no link to the catalogue page")
        report.note("artefact.html", f"{anchors} anchors, {text.count('<math')} MathML expressions")
    else:
        report.warn("artefact.html", "web edition not built")

    text_edition = BUILD / "text" / "256-mathematical-wonders.txt"
    report.checks += 1
    if text_edition.exists():
        content = text_edition.read_text(encoding="utf-8")
        headings = len(re.findall(r"(?m)^\d{3}\. ", content))
        if headings < 256:
            report.error("artefact.text",
                         f"plain-text edition has {headings} entry headings, expected 256")
        if "glossary of mathematical symbols" not in content.lower():
            report.warn("artefact.text", "plain-text edition has no glossary")
    else:
        report.warn("artefact.text", "plain-text edition not built")




def check_preservation(book: Book, report: Report) -> None:
    """Authorial text must survive migration word for word.

    For every entry still marked imported, each paragraph of its body must appear
    verbatim (modulo whitespace) in the archived manuscript. A hand-edited entry is
    expected to differ, and is reported as authored instead.
    """
    from .paths import MANUSCRIPT_SOURCE
    if not MANUSCRIPT_SOURCE.exists():
        report.warn("preserve.archive", "archived manuscript missing; cannot verify preservation")
        return
    archive = re.sub(r"\s+", " ", MANUSCRIPT_SOURCE.read_text(encoding="utf-8-sig"))
    for entry in book.entries:
        if not (entry.meta.get("editorial") or {}).get("imported"):
            report.note("preserve.authored", "hand-authored entry (not migrated verbatim)", entry.id)
            continue
        report.checks += 1
        for paragraph in entry.body.split("\n\n"):
            snippet = re.sub(r"\s+", " ", paragraph).strip()
            if len(snippet) < 40:
                continue
            if snippet not in archive:
                report.error("preserve.text",
                             f"paragraph no longer matches the archive: {snippet[:60]}", entry.id)

def check_records(book: Book, report: Report) -> None:
    """The resource layer: one record per wonder, honest about its provenance.

    A missing record is a warning rather than an error, so that the book can
    still be built while the records are written.  A record that contradicts the
    schema, its entry or the bibliography is an error, because those are the
    faults a view would silently propagate.
    """
    from . import records as resource_layer
    for finding in resource_layer.audit(book):
        report.checks += 1
        if finding.level == "error":
            report.error(finding.rule, finding.message, finding.where)
        elif finding.level == "warning":
            report.warn(finding.rule, finding.message, finding.where)
        else:
            report.note(finding.rule, finding.message, finding.where)


def check_fonts(report: Report, run_tool) -> None:
    report.checks += 1
    try:
        listed = run_tool(["typst", "fonts"]).splitlines()
    except Exception as exc:  # tool missing
        report.warn("fonts", f"cannot list typst fonts: {exc}")
        return
    for font in REQUIRED_FONTS:
        if not any(font == name.strip() for name in listed):
            report.error("fonts.missing", f"required font not available: {font}")
    report.note("fonts", f"{len(listed)} fonts available")


def check_directories(report: Report, bases: tuple[Path, ...] | None = None,
                      limit: int = DIRECTORY_LIMIT) -> None:
    """No folder may hold so many entries that a listing cannot show them.

    The rule covers the sources and every generated artefact: anything that
    multiplies a per-wonder file by sizes or formats must put each file type in
    its own subfolder, as the posters now do.
    """
    report.checks += 1
    for base in bases or (ROOT,):
        if not base.exists():
            continue
        for current, dirs, files in os.walk(base):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            entries = len(files) + len(dirs)
            if entries <= limit:
                continue
            try:
                where = Path(current).relative_to(ROOT).as_posix()
            except ValueError:  # a test fixture outside the repository
                where = Path(current).as_posix()
            report.error("dir.limit",
                         f"{entries} entries in one folder (the listing limit is "
                         f"{limit}); group them into subfolders by file type", where)


def check_word_counts(book: Book, report: Report) -> None:
    """Recorded word_count must equal the canonical prose count.

    Words are words, maths is maths: the canonical method is
    ``loader.count_words`` (prose over ``plain_body``, mathematics
    excluded). Any edit that adds or removes prose must refresh the field;
    this check makes the drift visible instead of silent.
    """
    from .loader import count_words
    for entry in book.entries:
        recorded = entry.words
        actual = count_words(entry.body)
        report.checks += 1
        if recorded != actual:
            report.error("words.count",
                         f"word_count is {recorded}, prose count is {actual}",
                         entry.id)


def run_validation(verbose: bool = True) -> Report:
    book = load_book()
    report = Report()
    schema = json.loads(SCHEMA_FILE.read_text(encoding="utf-8"))
    check_catalogue(book, report, schema)
    check_expressions(book, report)
    check_accessibility(book, report)
    check_word_counts(book, report)
    check_references(book, report)
    check_bibliography_syntax(report)
    check_manuscript_hygiene(book, report)
    check_preservation(book, report)
    check_status(book, report)
    check_records(book, report)
    check_artefacts(book, report)
    check_directories(report)

    from .build import find_tool, run
    check_fonts(report, lambda cmd: run([find_tool(cmd[0])] + cmd[1:]))
    return report


def write_report(report: Report, book: Book) -> Path:
    REPORTS.mkdir(parents=True, exist_ok=True)
    counts = report.counts
    lines = [
        "# Validation report",
        "",
        f"Checks run: {report.checks} · "
        f"errors: {counts['error']} · warnings: {counts['warning']} · notes: {counts['note']}",
        "",
        f"Entries: {len(book.entries)} · words: {book.stats()['words']:,}",
        "",
    ]
    for level, heading in (("error", "Errors (block a release)"),
                           ("warning", "Warnings (need a decision)"),
                           ("note", "Notes (informational)")):
        items = [f for f in report.findings if f.level == level]
        lines += [f"## {heading}", ""]
        if not items:
            lines += ["None.", ""]
            continue
        grouped: dict[str, list[Finding]] = {}
        for finding in items:
            grouped.setdefault(finding.rule, []).append(finding)
        for rule, group in sorted(grouped.items()):
            where = ", ".join(sorted({f.where for f in group if f.where})[:14])
            suffix = f" — entries {where}" if where else ""
            if len(group) > 1:
                lines.append(f"- **{rule}** ({len(group)}): {group[0].message}{suffix}")
            else:
                lines.append(f"- **{rule}**: {group[0].message}{suffix}")
        lines.append("")
    target = REPORTS / "validation.md"
    target.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    (REPORTS / "validation.json").write_text(
        json.dumps({"checks": report.checks, "counts": counts,
                    "findings": [f.__dict__ for f in report.findings]},
                   indent=2, ensure_ascii=False),
        encoding="utf-8", newline="\n")
    return target


if __name__ == "__main__":
    import sys
    book = load_book()
    report = run_validation()
    path = write_report(report, book)
    counts = report.counts
    print(f"{report.checks} checks · {counts['error']} errors · "
          f"{counts['warning']} warnings · {counts['note']} notes")
    print(f"report: {path.relative_to(ROOT)}")
    sys.exit(0 if report.ok else 1)
