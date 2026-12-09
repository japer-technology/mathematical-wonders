"""The publishing engine: one manuscript in, every format out.

Pipeline
--------
``content/entries/*.md``  ->  ``build/machine/book.md``  ->  {PDF, DOCX, EPUB,
HTML, plain text, posters}

The intermediate markdown is the single assembly point.  Every renderer consumes
it or the catalogue derived from it, so a fact edited once appears everywhere and
no format can drift from another.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import textwrap
import unicodedata
import time
from pathlib import Path

from . import docx_marks, marks, notation
from .loader import (Book, EPILOGUE, HOW_TO_READ, PREFACE,
                     load_book, load_fragment, plain_body, write_catalogue)
from .poster_text import parts as text_parts, to_math
from .paths import DESIGN, OUT, RESEARCH, ROOT, TEMPLATES
from .qr import write_codes


class BuildError(RuntimeError):
    pass


# ---------------------------------------------------------------------------
# Tool discovery
# ---------------------------------------------------------------------------

def _candidates(name: str) -> list[Path]:
    home = Path.home()
    local = Path(os.environ.get("LOCALAPPDATA", home / "AppData/Local"))
    out: list[Path] = []
    if name == "typst":
        out += list(local.glob("Microsoft/WinGet/Packages/Typst.Typst*/**/typst.exe"))
        out += [local / "Microsoft/WinGet/Links/typst.exe"]
    if name == "pandoc":
        out += [local / "Pandoc/pandoc.exe",
                Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Pandoc/pandoc.exe"]
    return out


def find_tool(name: str) -> str:
    found = shutil.which(name)
    if found:
        return found
    for path in _candidates(name):
        if path.exists():
            return str(path)
    raise BuildError(
        f"{name} is not installed or not on PATH. "
        f"Run: winget install {'Typst.Typst' if name == 'typst' else 'JohnMacFarlane.Pandoc'}")


def run_pandoc(cmd: list[str]) -> str:
    """Run pandoc, and refuse to continue if it could not convert the maths.

    Pandoc exits zero on a TeX command it cannot map and prints the command
    literally, so a lone ``\\bmod`` reached the printed page as "$\\bmod$".
    That is a silent defect in a book, so it is promoted to a build failure.
    """
    proc = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise BuildError(f"pandoc failed ({proc.returncode}):\n{(proc.stderr or '')[-2000:]}")
    bad = [line for line in (proc.stderr or "").splitlines()
           if "Could not convert TeX math" in line]
    if bad:
        raise BuildError(
            "pandoc could not convert TeX; it would print literally:\n  "
            + "\n  ".join(bad[:12]))
    return proc.stdout


def run(cmd: list[str], cwd: Path | None = None) -> str:
    started = time.time()
    proc = subprocess.run(cmd, cwd=str(cwd or ROOT), capture_output=True,
                          text=True, encoding="utf-8", errors="replace")
    elapsed = time.time() - started
    if proc.returncode != 0:
        tail = (proc.stderr or proc.stdout or "")[-4000:]
        raise BuildError(f"command failed ({proc.returncode}): {' '.join(cmd[:4])}…\n{tail}")
    if elapsed > 20:
        print(f"    ({' '.join(Path(cmd[0]).parts[-1:])} took {elapsed:.0f}s)")
    return proc.stdout


# ---------------------------------------------------------------------------
# Assembly of the intermediate manuscript
# ---------------------------------------------------------------------------

def _front_matter(book: Book) -> dict:
    c = book.config
    return {
        "title": c["title"],
        "subtitle": c["subtitle"],
        "short_title": c["short_title"],
        "author": c["author"],
        "edition": c["edition"],
        "edition_number": c["edition_number"],
        "year": c["year"],
        "lang": c["language"],
        "publisher": c.get("publisher", ""),
        "rights": c.get("rights", ""),
        "status_note": c.get("status_note", ""),
        "isbn": c.get("isbn", ""),
        "keywords": c.get("keywords", []),
        "description": c.get("description", "").strip(),
        "subject": c.get("subject", ""),
        "toc-title": "Contents",
    }


def display_block(entry) -> str:
    if entry.kind in ("math", "mixed") and entry.latex:
        return f"$$\n{entry.latex.strip()}\n$$"
    if entry.kind == "statement" and entry.source_form:
        return f"> *{entry.source_form.strip()}*"
    return ""


# Glyphs produced by a converter rule rather than a symbol table, so a reverse
# lookup cannot find them.
GLYPH_ALIASES = {
    r"\sqrt": "√", r"\bmod": "mod", r"\oint": "∮",
    r"\int": "∫", r"\partial": "∂", r"\nabla": "∇",
    r"\infty": "∞", r"\ell": "ℓ", r"\hbar": "ℏ",
    r"\dots": "…", r"\cdots": "⋯", r"\le": "≤",
    r"\ge": "≥", r"\ne": "≠", r"\approx": "≈",
    r"\equiv": "≡", r"\in": "∈", r"\to": "→",
    r"\Rightarrow": "⇒", r"\iff": "⇔",
    r"\leftrightarrow": "↔", r"\pm": "±", r"\cdot": "·",
    r"\times": "×", r"\sum": "Σ", r"\prod": "∏",
    r"\langle": "⟨", r"\rangle": "⟩",
}

CLARIFY = {
    r"\operatorname{lcm}": "lcm", r"\operatorname{rank}": "rank",
    r"\operatorname{nullity}": "nullity", r"\operatorname{tr}": "tr",
    r"\operatorname{Var}": "Var", r"\operatorname{Cov}": "Cov",
    r"\operatorname{Res}": "Res", r"\operatorname{Orb}": "Orb",
    r"\operatorname{Stab}": "Stab", r"\operatorname{Fix}": "Fix",
    r"\operatorname{Re}": "Re", r"\operatorname{Im}": "Im",
}

COMMAND_RE = re.compile(r"\\(?:operatorname\{[A-Za-z]+\}|[A-Za-z]+)")


def glossary_table(book: Book) -> str:
    """A symbol glossary derived from what the manuscript actually uses."""
    reverse: dict[str, str] = dict(GLYPH_ALIASES)
    for table in (notation.GREEK, notation.RELATIONS, notation.BIG_OPERATORS):
        for glyph, command in table.items():
            reverse.setdefault(command.strip(), glyph)
    counts: dict[str, int] = {}
    for entry in book.entries:
        if not entry.latex:
            continue
        for command in COMMAND_RE.findall(entry.latex):
            counts[command] = counts.get(command, 0) + 1
    rows = []
    for command, count in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        name = notation.SPOKEN.get(command)
        if not name:
            continue
        shown = reverse.get(command) or CLARIFY.get(command) or command.lstrip("\\")
        rows.append(f"| {shown} | {name} | {count} |")
    head = ("| Symbol | Read as | Uses |\n"
            "|:------:|:--------|-----:|\n")
    return head + "\n".join(rows) + "\n"


# TeX accent and symbol escapes that appear in BibTeX fields. Without this the
# bibliography prints G{\"o}del instead of Gödel.
_TEX_ACCENTS = {
    '"': "\u0308", "'": "\u0301", "`": "\u0300", "^": "\u0302", "~": "\u0303",
    "=": "\u0304", ".": "\u0307", "v": "\u030c", "u": "\u0306", "H": "\u030b",
    "c": "\u0327",
}
_TEX_SYMBOLS = {
    r"\ss": "ß", r"\aa": "å", r"\AA": "Å", r"\o": "ø", r"\O": "Ø",
    r"\l": "ł", r"\L": "Ł", r"\ae": "æ", r"\AE": "Æ", r"\oe": "œ",
    r"\i": "ı", r"\j": "ȷ",
}


_MATH_SPAN = re.compile(r"(\$[^$]+\$)")


def tex_to_unicode(text: str) -> str:
    r"""Turn BibTeX escapes into printable Unicode: {\"o} -> ö, {\ss} -> ß.

    Maths spans ($...$) are kept verbatim so that titles such as
    `...die Reihe $1 + \frac{m}{1}x + \cdots$` pass through to the
    assembled manuscript intact and are typeset like entry mathematics
    instead of being flattened to `fracm1x`.
    """
    parts = _MATH_SPAN.split(text)
    out: list[str] = []
    for i, part in enumerate(parts):
        if i % 2:
            out.append(part)
            continue
        part = re.sub(r"\{\\([\"'`^~=.vucH])([A-Za-z])\}",
                      lambda m: m.group(2) + _TEX_ACCENTS[m.group(1)], part)
        part = re.sub(r"\{\\c\{([A-Za-z])\}\}", lambda m: m.group(1) + "\u0327", part)
        part = re.sub(r"\{\\([A-Za-z]+)\}",
                      lambda m: _TEX_SYMBOLS.get(m.group(0)[1:-1], m.group(0)[1:-1]), part)
        part = part.replace("{", "").replace("}", "").replace("\\", "")
        out.append(part)
    return unicodedata.normalize("NFC", "".join(out))


def bibliography(book: Book) -> str:
    """Render research/references.bib as a Markdown list, one source per line."""
    path = RESEARCH / "references.bib"
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return ("No sources are recorded yet. Every entry carries a research gap "
                "note until its history and citations are verified.\n")

    entries: list[tuple[str, str]] = []
    for block in re.split(r"\n@", "\n" + path.read_text(encoding="utf-8")):
        chunk = block.strip()
        if not chunk:
            continue
        key = re.search(r"\{\s*([^,]+),", chunk)
        if not key:
            continue
        title = re.search(r"title\s*=\s*[{\"](.+?)[}\"],?\s*\n", chunk, re.S)
        author = re.search(r"author\s*=\s*\{(.+?)\},?\s*\n", chunk)
        year = re.search(r"year\s*=\s*[{\"]?(\d{4})", chunk)
        parts: list[str] = []
        if author:
            parts.append(tex_to_unicode(author.group(1)).replace(" and ", "; "))
        else:
            parts.append(key.group(1).strip())
        if title:
            parts.append("*" + tex_to_unicode(title.group(1)).strip() + "*")
        if year:
            parts.append(year.group(1))
        line = "- " + ", ".join(parts) + "."
        sort_key = (author.group(1) if author else key.group(1)).lower()
        entries.append((tex_to_unicode(sort_key), line))
    return "\n".join(line for _, line in sorted(entries)) + "\n"


def assemble(book: Book, include_glossary: bool = True) -> Path:
    """Write build/machine/book.md: the canonical assembled manuscript."""
    lines: list[str] = ["---"]
    for key, value in _front_matter(book).items():
        if isinstance(value, list):
            lines.append(f"{key}:")
            lines += [f"  - {item}" for item in value]
        else:
            escaped = str(value).replace('"', '\\"')
            lines.append(f'{key}: "{escaped}"')
    lines += ["---", ""]

    preface = load_fragment(PREFACE)
    if preface:
        lines += ["# Preface", "", preface["body"], ""]
    how_to = load_fragment(HOW_TO_READ)
    if how_to:
        lines += ["# How to read this book", "", how_to["body"], ""]

    for part in book.parts:
        lines += [f"# {part['numeral']}. {part['title']} {{#part-{part['numeral'].lower()}}}", ""]
        if part.get("intro"):
            lines += [part["intro"], ""]
        for entry in book.entries_in(part["numeral"]):
            # Explicit anchors keep cross-references stable in every format:
            # #w067 is the same destination in PDF, HTML, EPUB and Word.
            lines += [f"## {entry.id}. {entry.title} {{#w{entry.id}}}", ""]
            block = display_block(entry)
            if block:
                lines += [block, ""]
            lines += [entry.body.strip(), ""]

    epilogue = load_fragment(EPILOGUE)
    if epilogue:
        lines += ["# Epilogue: The recurring pattern", "", epilogue["body"], ""]

    if include_glossary:
        lines += ["# Glossary of mathematical symbols", "",
                  "The notation below is collected from the manuscript itself: each "
                  "symbol, how it is read aloud, and the number of wonders that use it.",
                  "", glossary_table(book), ""]

    lines += ["# Sources", "", bibliography(book), ""]

    target = OUT["machine"] / "book.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return target


# ---------------------------------------------------------------------------
# Plain text edition
# ---------------------------------------------------------------------------

def _plain(text: str) -> str:
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", text)
    text = re.sub(r"`(.+?)`", r"\1", text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)", r"\1 (\2)", text)
    text = re.sub(r"^#{1,6}\s*", "", text, flags=re.M)
    # Blockquotes are typography, not words: the plain-text edition keeps the
    # quoted sentences and drops the Markdown marker and its space.
    text = re.sub(r"^>\s?", "", text, flags=re.M)
    return text


def build_text(book: Book) -> Path:
    width = 76
    out: list[str] = []
    c = book.config
    out.append(c["title"].upper())
    out.append("=" * width)
    out.append(textwrap.fill(c["subtitle"], width))
    out.append("")
    out.append(f"{c['author']} — {c['edition']}, {c['year']}")
    out.append("")
    out.append("This plain-text edition preserves every word of the manuscript. "
               "Mathematical notation is rendered in its portable linear form "
               "(the author's ASCII/Unicode notation), because rich typesetting "
               "is unavailable in plain text. LaTeX sources live in the entry files.")
    out.append("")

    def heading(text: str, char: str = "=") -> None:
        out.append("")
        out.append(text.upper())
        out.append(char * min(width, max(8, len(text))))
        out.append("")

    preface = load_fragment(PREFACE)
    if preface:
        heading("Preface")
        out.append(textwrap.fill(_plain(preface["body"]), width))
    how_to = load_fragment(HOW_TO_READ)
    if how_to:
        heading("How to read this book")
        out.append(textwrap.fill(_plain(how_to["body"]), width))

    for part in book.parts:
        heading(f"Part {part['numeral']}. {part['title']}")
        if part.get("intro"):
            out.append(textwrap.fill(_plain(part["intro"]), width))
        for entry in book.entries_in(part["numeral"]):
            out.append("")
            out.append(f"{entry.id}. {entry.title}")
            out.append("-" * min(width, len(entry.id) + len(entry.title) + 2))
            form = entry.source_form
            if form:
                out.append("")
                out.append(textwrap.fill(form, width, initial_indent="    ",
                                         subsequent_indent="    "))
            out.append("")
            for para in entry.body.strip().split("\n\n"):
                if para.strip():
                    out.append(textwrap.fill(_plain(para.strip()), width))
                    out.append("")

    epilogue = load_fragment(EPILOGUE)
    if epilogue:
        heading("Epilogue: The recurring pattern")
        for para in epilogue["body"].strip().split("\n\n"):
            if para.strip():
                out.append(textwrap.fill(_plain(para.strip()), width))
                out.append("")

    heading("Glossary of mathematical symbols")
    out.append(textwrap.fill(
        "Symbols are listed with their spoken form and the number of wonders "
        "that use them. See the HTML and PDF editions for set notation.", width))
    out.append("")
    for line in glossary_table(book).splitlines()[2:]:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) == 3:
            out.append(f"  {cells[1]:42s} {cells[0]:>6s}  ×{cells[2]}")

    heading("Sources")
    for line in bibliography(book).splitlines():
        entry = _plain(line).strip()
        if not entry:
            continue
        out.append(textwrap.fill(entry, width, subsequent_indent="    "))
        out.append("")

    target = OUT["text"] / "256-mathematical-wonders.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    return target


# ---------------------------------------------------------------------------
# Pandoc-driven formats
# ---------------------------------------------------------------------------

def build_docx(book: Book, source: Path) -> Path:
    pandoc = find_tool("pandoc")
    target = OUT["docx"] / "256-mathematical-wonders.docx"
    target.parent.mkdir(parents=True, exist_ok=True)
    reference = TEMPLATES / "reference.docx"
    cmd = [pandoc, str(source), "-o", str(target), "--toc", "--toc-depth=2",
           "--from", "markdown+tex_math_dollars+smart"]
    if reference.exists():
        cmd += ["--reference-doc", str(reference)]
    run(cmd)
    # Word gets rasterised drawings: python-docx cannot carry SVG.
    added = docx_marks.add_marks(target, book, OUT["docx"] / "img")
    print(f"   {added} marks drawn into the Word edition")
    _stabilise_docx(target, int(book.config.get("year", 2026)))
    return target


def _stabilise_docx(target: Path, year: int) -> None:
    """Fixed zip timestamps and core-property dates: two builds must hash equal.

    Pandoc and python-docx both stamp the current time into the archive (zip
    entry timestamps, ``dcterms:created`` and ``dcterms:modified``).  The
    published document is the edition, not the build run, so the dates are the
    edition year and the entries carry the fixed SOX timestamp.
    """
    import zipfile

    edition_date = f"{year}-01-01T00:00:00Z"
    staging = target.parent / (target.name + ".tmp")
    with zipfile.ZipFile(target) as source:
        names = [item.filename for item in source.infolist()]
        files = {item.filename: source.read(item.filename) for item in source.infolist()}
    core = "docProps/core.xml"
    if core in files:
        xml = files[core].decode("utf-8")
        xml = re.sub(r"<dcterms:created[^>]*>[^<]*</dcterms:created>",
                     f'<dcterms:created xsi:type="dcterms:W3CDTF">{edition_date}'
                     f"</dcterms:created>", xml)
        xml = re.sub(r"<dcterms:modified[^>]*>[^<]*</dcterms:modified>",
                     f'<dcterms:modified xsi:type="dcterms:W3CDTF">{edition_date}'
                     f"</dcterms:modified>", xml)
        files[core] = xml.encode("utf-8")
    with zipfile.ZipFile(staging, "w") as out:
        for name in names:
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            out.writestr(info, files[name])
    staging.replace(target)


def build_epub(book: Book, source: Path, cover: Path | None) -> Path:
    pandoc = find_tool("pandoc")
    target = OUT["epub"] / "256-mathematical-wonders.epub"
    target.parent.mkdir(parents=True, exist_ok=True)
    css = TEMPLATES / "epub.css"
    cmd = [pandoc, str(source), "-o", str(target), "--toc", "--toc-depth=2",
           "--from", "markdown+tex_math_dollars+smart",
           "--math-method=mathml",
           "--metadata=epub-title-page:true",
           "--split-level=1"]
    if css.exists():
        cmd += ["--css", str(css)]
    if cover and cover.exists():
        cmd += ["--epub-cover-image", str(cover)]
    run(cmd)
    _decorate_epub(book, target)
    return target


def _decorate_epub(book: Book, target: Path) -> None:
    """Inline every wonder's mark and every part's emblem into the EPUB.

    The drawings are inline SVG inside the existing XHTML documents, so nothing
    is added to the archive and the manifest needs no new entries. Pandoc has
    already wrapped each entry in ``<section id="wNNN">``; the marks go in
    after the heading, before the formula, exactly as in the printed page order.

    Any XHTML document that gains SVG must have the ``svg`` property declared
    on its spine itemref, or epubcheck reports OPF-014; the OPF is patched here
    so the archive stays valid.
    """
    import zipfile

    part_map = {str(p["numeral"]).lower(): str(p["numeral"]) for p in book.parts}
    staging = target.parent / (target.name + ".tmp")
    with zipfile.ZipFile(target) as source:
        files = {item.filename: source.read(item.filename) for item in source.infolist()}
    svg_files: set[str] = set()
    for name, data in files.items():
        if name.endswith((".xhtml", ".html")):
            text = data.decode("utf-8")
            decorated = marks.decorate_sections(text, part_map)
            if "<svg" in decorated:
                svg_files.add(name)
            files[name] = decorated.encode("utf-8")
    opf_name = next(n for n in files if n.endswith(".opf"))
    opf = _declare_svg_property(files[opf_name].decode("utf-8"), svg_files)
    # Deterministic package: the publication date is the edition year, never the
    # build time, every zip entry carries the fixed SOX timestamp, and the
    # package identifier is a UUID5 over title and edition — pandoc mints a new
    # random UUID on every run, which would make two builds of one edition
    # differ.
    import uuid

    edition_date = f"{int(book.config.get('year', 2026))}-01-01T00:00:00Z"
    ident = str(uuid.uuid5(uuid.NAMESPACE_DNS,
                           f"{book.config.get('title', 'book')}."
                           f"{book.config.get('edition_number', 1)}"))
    opf = re.sub(r"(<dc:date[^>]*>)[^<]*(</dc:date>)",
                 rf"\g<1>{edition_date}\g<2>", opf)
    opf = re.sub(r"(<meta property=\"dcterms:modified\">)[^<]*(</meta>)",
                 rf"\g<1>{edition_date}\g<2>", opf)
    opf = re.sub(r"(<dc:identifier[^>]*>)urn:uuid:[0-9a-fA-F-]*(</dc:identifier>)",
                 rf"\g<1>urn:uuid:{ident}\g<2>", opf)
    files[opf_name] = opf.encode("utf-8")
    for name, data in files.items():
        if name.endswith(".ncx"):
            ncx = data.decode("utf-8")
            ncx = re.sub(r'(<meta name="dtb:uid" content=")urn:uuid:[0-9a-fA-F-]*(")',
                         rf"\g<1>urn:uuid:{ident}\g<2>", ncx)
            files[name] = ncx.encode("utf-8")
    with zipfile.ZipFile(staging, "w") as out:
        for name, data in files.items():
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = (zipfile.ZIP_STORED if name == "mimetype"
                                  else zipfile.ZIP_DEFLATED)
            out.writestr(info, data)
    staging.replace(target)


def _declare_svg_property(opf: str, svg_files: set[str]) -> str:
    """Make the package valid with inline SVG content.

    - In the EPUB 3.0 package the ``svg`` property is declared on the
      manifest ``item`` (OPF-014 fires when it is absent); putting it on
      the spine ``itemref`` instead is an undefined-property error
      (OPF-027), so only the manifest items are touched.
    - ``book.yaml`` keeps ``publisher`` empty until a publisher is chosen;
      an empty ``dc:publisher`` is invalid (RSC-005), and the element is not
      required, so it is removed rather than filled with a fiction.
    """
    opf = re.sub(r"<dc:publisher>\s*</dc:publisher>\s*", "", opf)

    def patch_item(m: re.Match) -> str:
        tag = m.group(0)
        hrefm = re.search(r'\bhref="([^"]+)"', tag)
        if not hrefm or not any(f.endswith(hrefm.group(1)) for f in svg_files):
            return tag
        if "properties=" in tag:
            return re.sub(r'properties="([^"]*)"',
                          lambda pm: 'properties="svg ' + pm.group(1) + '"',
                          tag, count=1)
        if tag.endswith("/>"):
            return tag[:-2] + ' properties="svg" />'
        return tag[:-1] + ' properties="svg">'

    return re.sub(r"<item\b[^>]*>", patch_item, opf)



def strip_phone_toc_ids(html: str) -> str:
    """Drop the TOC anchor ids from the phone copy of the contents list.

    Pandoc gives every table-of-contents link an ``id="toc-…"``; the phone
    block is a second rendering of the same list, so repeating those ids would
    make the document invalid.
    """
    start = html.find('<details class="toc-phone">')
    if start == -1:
        return html
    end = html.find('</details>', start)
    if end == -1:
        return html
    block = re.sub(r' id="toc-[^"]*"', '', html[start:end])
    return html[:start] + block + html[end:]


def build_html(book: Book, source: Path) -> Path:
    pandoc = find_tool("pandoc")
    site = OUT["html"]
    site.mkdir(parents=True, exist_ok=True)
    (site / "assets").mkdir(exist_ok=True)
    for asset in (TEMPLATES / "book.css", TEMPLATES / "catalogue.js",
                  TEMPLATES / "site.js"):
        if asset.exists():
            shutil.copy2(asset, site / "assets" / asset.name)
    target = site / "index.html"
    run([pandoc, str(source), "-o", str(target), "--standalone",
         "--from", "markdown+tex_math_dollars+smart",
         "--math-method=mathml", "--toc", "--toc-depth=2",
         "--template", str(TEMPLATES / "html.html"),
         "--css", "assets/book.css",
         "--metadata=cover-page:false"])
    # Stable per-wonder anchors: #w067, usable from the catalogue and posters.
    html = target.read_text(encoding="utf-8")
    html = strip_phone_toc_ids(html)
    html = re.sub(r'<h2 id="[^"]*">(\d{3})\.',
                  lambda m: f'<h2 id="w{m.group(1)}">{m.group(1)}.', html)
    # Every wonder's mark and every part's emblem, inline: this page is the book.
    html = marks.decorate(html, {str(p["numeral"]).lower(): str(p["numeral"])
                                 for p in book.parts})
    target.write_text(html, encoding="utf-8", newline="\n")
    write_catalogue_html(book, site)
    return target


def write_catalogue_html(book: Book, site: Path) -> Path:
    rows = []
    for entry in book.entries:
        rows.append({
            "id": entry.id,
            "title": entry.title,
            "part": entry.part["numeral"],
            "partTitle": entry.part["title"],
            "discipline": entry.meta.get("discipline", ""),
            "summary": entry.summary,
            "connection": entry.connection or "",
            "payoff": entry.payoff or "",
            "kind": entry.kind,
            "status": entry.status,
            "text": plain_body(entry.body),
            "url": f"index.html#w{entry.id}",
            "svg": marks.mark(entry.id, small=True),
        })
    data = json.dumps(rows, ensure_ascii=False)
    target = site / "catalogue.html"
    template = TEMPLATES / "catalogue.html"
    html = template.read_text(encoding="utf-8")
    html = html.replace("__CATALOGUE_JSON__", data)
    html = html.replace("__COUNT__", str(len(rows)))
    target.write_text(html, encoding="utf-8", newline="\n")
    return target


def _matching_paren(text: str, open_index: int) -> int:
    """Index of the ')' closing the '(' at open_index, or len(text)-1."""
    depth = 0
    for k in range(open_index, len(text)):
        if text[k] == "(":
            depth += 1
        elif text[k] == ")":
            depth -= 1
            if depth == 0:
                return k
    return len(text) - 1


def unwrap_table_figures(source: str) -> str:
    """Strip the #figure() wrapper pandoc puts around captionless tables.

    A Typst figure is atomic, so a table inside one cannot break across pages and
    a long glossary runs off the bottom margin. A bare table breaks on its own and
    repeats its header. Figures that carry a caption are left untouched.
    """
    out: list[str] = []
    cursor = 0
    while True:
        start = source.find("#figure(", cursor)
        if start == -1:
            out.append(source[cursor:])
            break
        close = _matching_paren(source, start + len("#figure"))
        span = source[start:close + 1]
        table_at = span.find("#table(")
        if table_at == -1 or "caption" in span[:200]:
            out.append(source[cursor:close + 1])
            cursor = close + 1
            continue
        table_close = _matching_paren(span, table_at + len("#table"))
        out.append(source[cursor:start])
        out.append(span[table_at:table_close + 1])
        cursor = close + 1
    return "".join(out)


def add_equation_alt(typst_source: str, book: Book) -> tuple[str, list[str]]:
    """Give every display equation alt text, so a tagged PDF can be produced.

    Typst refuses PDF/UA-1 when an equation has no alternative text. Each entry
    carries a spoken description of its canonical expression (and, where a body
    contains further displays, one entry per extra equation), so the catalogue is
    already the source of the descriptions. Equations are matched to their entry
    by the heading anchors that pandoc emits (<w067> and so on).
    """
    alts: dict[str, list[str]] = {}
    for entry in book.entries:
        access = entry.meta.get("accessibility") or {}
        collected: list[str] = []
        if access.get("spoken"):
            collected.append(str(access["spoken"]))
        for extra in access.get("equations") or []:
            collected.append(str(extra.get("alt", "")))
        alts[entry.id] = collected

    out: list[str] = []
    current: str | None = None
    used: dict[str, int] = {}
    missing: list[str] = []
    for line in typst_source.split("\n"):
        match = re.search(r"<w(\d{3})>", line)
        if match:
            current = match.group(1)
            used[current] = 0
        stripped = line.strip()
        if current and stripped.startswith("$ ") and stripped.endswith(" $"):
            index = used.get(current, 0)
            available = alts.get(current, [])
            used[current] = index + 1
            if index < len(available) and available[index].strip():
                escaped = available[index].replace('"', '\\"')
                out.append(f'#figure({stripped}, alt: "{escaped}", supplement: none)')
                continue
            missing.append(current)
        out.append(line)
    return "\n".join(out), sorted(set(missing))


def flatten_internal_links(typst_source: str) -> str:
    """Replace ``#link(<w067>)[067]`` with ``067``.

    A proof contains one wonder, so references to other wonders have no label to
    point at; Typst refuses to compile a dangling label. The proof is for reading
    the page design, so the link becomes plain text.
    """
    return re.sub(r"#link\(<[^>]+>\)\[([^\]]*)\]", r"\1", typst_source)


def proof_source(book: Book, entry) -> str:
    """One wonder, set exactly as it appears in the book, for fast proofing.

    This is the editing loop's core: change an entry, run `make proof ID=067`,
    and see that wonder alone in the real page design in a couple of seconds
    instead of rebuilding 256 entries.
    """
    lines: list[str] = ["---"]
    for key, value in _front_matter(book).items():
        if isinstance(value, list):
            lines.append(f"{key}:")
            lines += [f"  - {item}" for item in value]
        else:
            lines.append(f'{key}: "{str(value).replace(chr(34), chr(92) + chr(34))}"')
    lines += ["---", ""]

    part = book.part_of(entry)
    lines += [f"# {part['numeral']}. {part['title']} {{#part-{part['numeral'].lower()}}}", ""]
    if part.get("intro"):
        lines += [part["intro"], ""]
    lines += [f"## {entry.id}. {entry.title} {{#w{entry.id}}}", ""]
    block = display_block(entry)
    if block:
        lines += [block, ""]
    lines += [entry.body.strip(), ""]
    return "\n".join(lines)


def build_proof(book: Book, entry_id: str,
                formats: tuple[str, ...] = ("pdf", "html")) -> dict[str, Path]:
    """Render one wonder to the given formats under build/proof/."""
    if entry_id not in book.by_id:
        raise BuildError(f"no wonder with id {entry_id}")
    entry = book.by_id[entry_id]
    folder = OUT["proof"]
    folder.mkdir(parents=True, exist_ok=True)
    write_codes(book, OUT["qr"], [entry.id])

    stem = f"{entry.id}-{entry.slug}"
    source = folder / f"{stem}.md"
    source.write_text(proof_source(book, entry), encoding="utf-8", newline="\n")

    pandoc = find_tool("pandoc")
    typst = find_tool("typst")
    profile = book.config["profiles"]["print"]
    produced: dict[str, Path] = {"markdown": source}

    if "pdf" in formats:
        typ_file = folder / f"{stem}.typ"
        cmd = [pandoc, str(source), "-o", str(typ_file), "-t", "typst",
               "--template", str(DESIGN / "book.typ.tpl"),
               "--from", "markdown+tex_math_dollars+smart", "--wrap=none"]
        for var in (f"page_width={profile['page_width']}",
                    f"page_height={profile['page_height']}",
                    f"margin_inside={profile['margin_inside']}",
                    f"margin_outside={profile['margin_outside']}",
                    f"margin_top={profile['margin_top']}",
                    f"margin_bottom={profile['margin_bottom']}",
                    f"font_size={profile['base_font_size']}",
                    f"leading={profile['leading']}"):
            cmd += ["-V", var]
        run_pandoc(cmd)
        cleaned = unwrap_table_figures(typ_file.read_text(encoding="utf-8"))
        cleaned = flatten_internal_links(cleaned)
        cleaned, _ = add_equation_alt(cleaned, book)
        typ_file.write_text(cleaned, encoding="utf-8", newline="\n")
        target = folder / f"{stem}.pdf"
        run([typst, "compile", str(typ_file), str(target), "--root", str(ROOT)])
        produced["pdf"] = target

    if "html" in formats:
        target = folder / f"{stem}.html"
        (folder / "assets").mkdir(exist_ok=True)
        for asset in (TEMPLATES / "book.css", TEMPLATES / "site.js"):
            if asset.exists():
                shutil.copy2(asset, folder / "assets" / asset.name)
        run([pandoc, str(source), "-o", str(target), "--standalone",
             "--from", "markdown+tex_math_dollars+smart",
             "--math-method=mathml",
             "--template", str(TEMPLATES / "html.html"),
             "--css", "assets/book.css"])
        produced["html"] = target

    if "docx" in formats:
        target = folder / f"{stem}.docx"
        reference = TEMPLATES / "reference.docx"
        cmd = [pandoc, str(source), "-o", str(target),
               "--from", "markdown+tex_math_dollars+smart"]
        if reference.exists():
            cmd += ["--reference-doc", str(reference)]
        run(cmd)
        produced["docx"] = target

    return produced


def build_pdf(book: Book, source: Path, profile: str = "print",
              pdf_standard: str | None = None) -> Path:
    pandoc = find_tool("pandoc")
    typst = find_tool("typst")
    cfg = book.config["profiles"][profile]
    suffix = f"-{pdf_standard}" if pdf_standard else ""
    stem = f"256-mathematical-wonders-{profile}{suffix}"
    typ_file = OUT["typst"] / f"{stem}.typ"
    typ_file.parent.mkdir(parents=True, exist_ok=True)
    target = OUT["pdf"] / f"{stem}.pdf"
    target.parent.mkdir(parents=True, exist_ok=True)

    # The codes are derived from book.yaml and committed: every build rewrites
    # them, so the tracked SVGs always match the address in book.yaml.
    write_codes(book, OUT["qr"])

    variables = [
        f"page_width={cfg['page_width']}",
        f"page_height={cfg['page_height']}",
        f"margin_inside={cfg['margin_inside']}",
        f"margin_outside={cfg['margin_outside']}",
        f"margin_top={cfg['margin_top']}",
        f"margin_bottom={cfg['margin_bottom']}",
        f"font_size={cfg['base_font_size']}",
        f"leading={cfg['leading']}",
    ]
    cmd = [pandoc, str(source), "-o", str(typ_file), "-t", "typst",
           "--template", str(DESIGN / "book.typ.tpl"),
           "--from", "markdown+tex_math_dollars+smart", "--wrap=none"]
    for var in variables:
        cmd += ["-V", var]
    run_pandoc(cmd)
    typst_source = typ_file.read_text(encoding="utf-8")
    cleaned, missing_alt = unwrap_table_figures(typst_source), []
    cleaned, missing_alt = add_equation_alt(cleaned, book)
    if missing_alt:
        print(f"    no alt text for {len(missing_alt)} equation(s) in "
              f"{', '.join(missing_alt[:6])}; tagged PDF may be refused")
    if cleaned != typst_source:
        typ_file.write_text(cleaned, encoding="utf-8", newline="\n")

    compile_cmd = [typst, "compile", str(typ_file), str(target), "--root", str(ROOT)]
    if pdf_standard:
        compile_cmd[3:3] = ["--pdf-standard", pdf_standard]
    try:
        run(compile_cmd)
    except BuildError as exc:
        if pdf_standard:
            # Never leave a file whose name claims a standard it does not meet.
            target.unlink(missing_ok=True)
            reason = str(exc).splitlines()[1] if len(str(exc).splitlines()) > 1 else str(exc)
            raise BuildError(
                f"the {pdf_standard} profile could not be produced, so no file was "
                f"written for it: {reason.strip()}") from exc
        raise
    return target


# ---------------------------------------------------------------------------
# Posters
# ---------------------------------------------------------------------------

# Sizing commands make Pandoc wrap the result in a #scale(...) construct, whose
# own $ delimiters break naive extraction. Posters scale type by page size, so the
# commands carry no information and are removed before conversion.
_SIZING = re.compile(
    r"\\(?:left|right|bigl|bigr|Bigl|Bigr|biggl|biggr|Biggl|Biggr|big|Big)\b")


def latex_for_typst(latex: str) -> str:
    """Strip sizing and spacing commands that only complicate the conversion."""
    text = _SIZING.sub("", latex)
    for thin in ("\\,", "\\;", "\\:", "\\!"):
        text = text.replace(thin, " ")
    return re.sub(r"\s+", " ", text).strip()


def _balanced(text: str) -> bool:
    for opener, closer in (("(", ")"), ("{", "}"), ("[", "]")):
        if text.count(opener) != text.count(closer):
            return False
    return True


def split_math_chunks(math: str) -> list[str] | None:
    """Split flat Typst maths at top-level ``=``/``+``/``-`` boundaries.

    The head chunk keeps the first top-level ``=``; every following chunk
    starts with its own sign, so each piece still parses as valid maths and
    the poster can pack the pieces into separate display lines with a real
    gap between them.  The scan tracks the three delimiter families and
    skips quoted strings and backslash-escaped characters, so constructs
    like ``upright("(Yukawa)")`` or ``\\(phi.alt\\)`` cannot fool it.
    Returns None when there is nothing to split (no top-level operators, or
    the delimiters do not balance).
    """
    if not math:
        return None
    chunks: list[str] = []
    start = 0
    depth = 0
    in_string = False
    escaped = False
    eq_done = False
    i = 0
    n = len(math)
    while i < n:
        ch = math[i]
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            i += 1
            continue
        if ch == '"':
            in_string = True
        elif ch == "\\":
            # An escaped delimiter (\( or \) from the LaTeX gloss) is the
            # delimiter itself; anything else is a unit to skip, e.g. \|.
            nxt = math[i + 1] if i + 1 < n else ""
            if nxt in "([{":
                depth += 1
            elif nxt in ")]}":
                depth -= 1
            i += 2
            continue
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        elif depth == 0 and ch in "+-":
            chunks.append(math[start:i])
            start = i
        elif depth == 0 and ch == "=" and not eq_done:
            chunks.append(math[start : i + 1])
            start = i + 1
            eq_done = True
        i += 1
    chunks.append(math[start:])
    chunks = [c.strip() for c in chunks if c.strip()]
    if len(chunks) < 2 or depth != 0:
        return None
    return chunks


def typst_math_map(book: Book) -> dict[str, str]:
    """Convert every LaTeX formula to Typst math, cached on disk.

    An entry that cannot be converted is stored as an empty string; the poster
    then falls back to the author's verbatim notation, so no poster can fail to
    build because of a conversion problem.
    """
    cache_path = OUT["machine"] / "typst-math.json"
    cache: dict[str, str] = {}
    if cache_path.exists():
        try:
            cache = json.loads(cache_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cache = {}
    pandoc = find_tool("pandoc")
    dirty = False
    failed: list[str] = []
    for entry in book.entries:
        if entry.kind not in ("math", "mixed") or not entry.latex:
            continue
        latex = latex_for_typst(entry.latex)
        key = f"{entry.id}:{latex}"
        if key in cache:
            continue
        probe = OUT["machine"] / "_probe.md"
        probe.write_text(f"$$\n{latex}\n$$\n", encoding="utf-8")
        rendered = run_pandoc([pandoc, str(probe), "-t", "typst"])
        flat = re.sub(r"\s+", " ", rendered).strip()
        parts = flat.split("$")
        math = "$".join(parts[1:-1]).strip() if len(parts) >= 3 else ""
        if not math or not _balanced(math):
            failed.append(entry.id)
            math = ""
        cache[key] = math
        dirty = True
    if dirty:
        cache_path.write_text(json.dumps(cache, indent=1, ensure_ascii=False),
                              encoding="utf-8", newline="\n")
    if failed:
        print(f"    formula conversion failed for {len(failed)} entry(s): "
              f"{', '.join(failed[:8])}{'…' if len(failed) > 8 else ''} "
              f"(posters fall back to the verbatim notation)")
    result: dict[str, str] = {}
    for entry in book.entries:
        if not entry.latex:
            continue
        result[entry.id] = cache.get(f"{entry.id}:{latex_for_typst(entry.latex)}", "")
    return result


def poster_data(book: Book, entry, math: str) -> dict:
    # Long formulae need smaller type so a poster cannot overflow its margin.
    length = len(entry.source_form or math or "")
    eq_scale = 1.0 if length <= 26 else (0.78 if length <= 44 else 0.6)
    connections = []
    for other in entry.meta.get("connections") or []:
        target = book.by_id.get(str(other))
        if target is not None and target.id != entry.id:
            connections.append({"id": target.id, "title": target.title})
    symbols = []
    for item in entry.meta.get("symbols") or []:
        raw = str(item.get("symbol", "")).strip()
        if not raw:
            continue
        symbols.append({"s": raw, "m": to_math(raw) or "",
                        "d": str(item.get("meaning", "")).strip()})
    return {
        "id": entry.id,
        "year": int(book.config.get("year", 2026)),
        "title": entry.title,
        "part": entry.part["numeral"],
        "partTitle": entry.part["title"],
        "kind": entry.kind,
        "display": entry.source_form or "",
        "math": math,
        "math_chunks": split_math_chunks(math) or [],
        "eq_scale": eq_scale,
        "summary": entry.summary,
        "summaryParts": text_parts(entry.summary or ""),
        "connection": entry.connection or "",
        "connectionParts": text_parts(entry.connection or ""),
        "connections": connections,
        "symbols": symbols,
        "discipline": entry.meta.get("discipline", ""),
        "book": "256 Mathematical Wonders",
    }


def _compilable(strings: list[str]) -> list[bool]:
    """Which of these Typst maths strings does Typst accept?

    Typst refuses an unknown symbol name (`hbar` before it was mapped) or a run
    of letters it reads as one identifier (`dt`), and one bad gloss would stop
    a whole poster.  All the strings are compiled in a single probe document;
    when it fails, the failing line is dropped and the rest are recompiled, so
    the loop runs once per bad gloss rather than once per string.
    """
    typst = find_tool("typst")
    verdict = [False] * len(strings)
    live = [i for i, text in enumerate(strings) if text]
    with tempfile.TemporaryDirectory() as tmp:
        probe = Path(tmp) / "_math_probe.typ"
        target = Path(tmp) / "_math_probe.pdf"
        while live:
            probe.write_text(
                "\n".join(f'#eval("$" + {json.dumps(strings[i], ensure_ascii=False)} + "$", mode: "markup")'
                          for i in live),
                encoding="utf-8", newline="\n")
            proc = subprocess.run([typst, "compile", str(probe), str(target)],
                                  cwd=str(ROOT), capture_output=True, text=True,
                                  encoding="utf-8", errors="replace")
            if proc.returncode == 0:
                for i in live:
                    verdict[i] = True
                break
            match = re.search(r"_math_probe\.typ:(\d+):", proc.stderr or "")
            if not match:
                break
            line = int(match.group(1)) - 1
            if not 0 <= line < len(live):
                break
            live.pop(line)
    return verdict


POSTER_SUFFIXES = {".pdf", ".svg", ".png"}


def poster_variant(size: str) -> str:
    """The register a poster size is drawn in.

    The square poster is nocturne, the t-shirt colourways are their own
    transparent-ground registers, and everything else is the paper register.
    """
    return {
        "square": "nocturne",
        "tshirt": "tshirt",
        "tshirt-white": "tshirt-white",
    }.get(size, "paper")


def poster_target(entry_id: str, slug: str, size: str, fmt: str) -> Path:
    """Where one poster file lives.

    Files are grouped by file type and then by size, so a folder holds at most
    one file per wonder: GitHub will not render a directory listing with more
    than a thousand entries, and a flat set of 256 posters in four variants
    would cross that limit.  The readable slug travels with the number so a
    release zip can be browsed by name.
    """
    return OUT["posters"] / fmt / size / f"{entry_id}-{slug}.{fmt}"


def build_posters(book: Book, ids: list[str], sizes: list[str],
                  formats: list[str]) -> list[Path]:
    typst = find_tool("typst")
    write_codes(book, OUT["qr"], ids or None)
    math_map = typst_math_map(book)
    data_dir = OUT["posters"] / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    # The measurement probe (design/poster_probe.typ) reads this id list.
    (OUT["posters"] / "probe-ids.json").write_text(
        json.dumps([e.id for e in book.entries]), encoding="utf-8")

    # The nocturne register needs each plate in light ink. The drawing is the
    # same file with its colour flipped, derived here rather than drawn twice.
    light_dir = OUT["posters"] / "plates-light"
    light_dir.mkdir(parents=True, exist_ok=True)
    for plate in (DESIGN / "plates").glob("*.svg"):
        if plate.stem.endswith("-small"):
            continue
        light_dir.joinpath(plate.name).write_text(
            plate.read_text(encoding="utf-8").replace("#111", "#f0ece2"),
            encoding="utf-8", newline="\n")

    figures = []
    for entry in book.entries:
        if ids and entry.id not in ids:
            continue
        figures.append(poster_data(book, entry, math_map.get(entry.id, "")))

    # A wonder rebuilt into the nested layout must not keep its flat copies
    # from the old layout beside the new folders, so sweep the files this run
    # replaces — and nothing else: a partial build never touches posters it
    # was not asked for.
    for figure in figures:
        for stale in OUT["posters"].glob(f"{figure['id']}-*"):
            if stale.is_file() and stale.suffix in POSTER_SUFFIXES:
                stale.unlink()

    # Every converted maths string is checked against Typst before any poster
    # is written; a string it will not accept falls back to the author's own
    # notation, so a poster can never fail to build because of a gloss.
    refs: list[tuple[dict, str, int, str]] = []
    for figure in figures:
        for index, symbol in enumerate(figure["symbols"]):
            if symbol.get("m"):
                refs.append((figure, "symbols", index, symbol["m"]))
        for key in ("summaryParts", "connectionParts"):
            for index, part in enumerate(figure[key]):
                if part.get("m"):
                    refs.append((figure, key, index, part["m"]))
    if refs:
        for (figure, key, index, _), good in zip(refs, _compilable([r[3] for r in refs]), strict=True):
            if good:
                continue
            if key == "symbols":
                figure["symbols"][index]["m"] = ""
            else:
                figure[key][index] = {"t": figure[key][index].get("raw", "")}

    produced: list[Path] = []
    for figure in figures:
        entry_id = figure["id"]
        slug = book.by_id[entry_id].slug
        (data_dir / f"{entry_id}.json").write_text(
            json.dumps(figure, ensure_ascii=False, indent=1), encoding="utf-8",
            newline="\n")
        for size in sizes:
            variant = poster_variant(size)
            wrapper = OUT["posters"] / f"_{entry_id}-{size}.typ"
            wrapper.write_text(
                '#import "/design/poster.typ": poster\n'
                f'#poster(json("/build/posters/data/{entry_id}.json"), '
                f'size: "{size}", variant: "{variant}")\n',
                encoding="utf-8", newline="\n")
            for fmt in formats:
                target = poster_target(entry_id, slug, size, fmt)
                target.parent.mkdir(parents=True, exist_ok=True)
                cmd = [typst, "compile", str(wrapper), str(target), "--root", str(ROOT)]
                if fmt == "png":
                    cmd += ["--ppi", "300"]
                run(cmd)
                produced.append(target)
            wrapper.unlink(missing_ok=True)
    return produced


# ---------------------------------------------------------------------------
# Orchestration
# ---------------------------------------------------------------------------

def cover_data(book: Book) -> dict:
    config = book.config
    return {
        "title": config["title"],
        "subtitle": config["subtitle"],
        "author": config["author"],
        "year": int(config.get("year", 2026)),
        "edition": config["edition"],
        "book": config["title"],
        "description": re.sub(r"\s+", " ", config.get("description", "")).strip(),
    }


def _write_cover_json(book: Book) -> Path:
    target = OUT["machine"] / "cover.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(cover_data(book), ensure_ascii=False, indent=1),
                      encoding="utf-8", newline="\n")
    return target


def build_cover_ebook(book: Book) -> Path:
    """The single-image cover an EPUB package requires (1600 x 2560 px)."""
    typst = find_tool("typst")
    _write_cover_json(book)
    wrapper = OUT["machine"] / "_cover_ebook.typ"
    wrapper.write_text(
        '#import "/design/cover.typ": cover\n'
        '#cover(json("/build/machine/cover.json"), mode: "ebook")\n',
        encoding="utf-8", newline="\n")
    target = OUT["epub"] / "cover.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    run([typst, "compile", str(wrapper), str(target), "--root", str(ROOT),
         "--ppi", "72"])
    return target


def count_pages(pdf: Path) -> int:
    from pypdf import PdfReader
    return len(PdfReader(str(pdf)).pages)


def build_cover_print(book: Book, pages: int) -> Path:
    """Full print wrap. Spine width derives from the real page count.

    0.0572 mm per page is the sheet thickness of 60# white offset stock, the
    assumption behind Amazon KDP's calculator. Cream stock is thicker; change
    the constant if the printer specifies otherwise. Verify against the
    printer's own template before submitting a print file.
    """
    typst = find_tool("typst")
    _write_cover_json(book)
    spine_mm = 0.0572 * pages
    wrapper = OUT["machine"] / "_cover_print.typ"
    wrapper.write_text(
        '#import "/design/cover.typ": cover\n'
        f'#cover(json("/build/machine/cover.json"), mode: "print", '
        f'spine: {spine_mm:.3f}mm)\n',
        encoding="utf-8", newline="\n")
    target = OUT["pdf"] / "cover-print.pdf"
    target.parent.mkdir(parents=True, exist_ok=True)
    run([typst, "compile", str(wrapper), str(target), "--root", str(ROOT)])
    (OUT["pdf"] / "cover-print.txt").write_text(
        f"Interior pages: {pages}\n"
        f"Assumed sheet thickness: 0.0572 mm/page (60# white offset)\n"
        f"Computed spine width: {spine_mm:.2f} mm\n"
        f"Trim: 156 x 234 mm, bleed 3 mm\n"
        "Not validated against any printer's template. Check before submission.\n",
        encoding="utf-8", newline="\n")
    return target


def build_all() -> dict[str, Path]:
    book = load_book()
    write_catalogue(book)
    source = assemble(book)
    results: dict[str, Path] = {"markdown": source}
    results["text"] = build_text(book)
    results["docx"] = build_docx(book, source)
    results["cover"] = build_cover_ebook(book)
    results["epub"] = build_epub(book, source, results["cover"])
    results["html"] = build_html(book, source)
    results["pdf"] = build_pdf(book, source, "print")
    results["pdf_digital"] = build_pdf(book, source, "digital")
    results["cover_print"] = build_cover_print(book, count_pages(results["pdf"]))
    return results


if __name__ == "__main__":
    for name, path in build_all().items():
        print(f"{name:14s} {path.relative_to(ROOT)}")
