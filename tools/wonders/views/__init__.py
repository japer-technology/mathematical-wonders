"""Views: pure functions from records to artefacts.

A view reads the assembled manuscript and its records, and writes files.  It
never reads another view's output, never writes outside its own directory, and
never becomes the only place a fact lives.

The contract is small on purpose:

* ``SPEC`` declares the view's id, its grain, the record fields it needs, and
  what it produces.  An input path is dotted (``chronology.display``), descends
  into lists (``people.name``), may be prefixed ``entry.`` when the fact belongs
  to the entry rather than the record, and may end in ``?`` when absence is
  legitimate (a root wonder has no prerequisites);
* ``render(ctx)`` returns the paths it wrote;
* the same records must produce byte-identical files on every run.

``wonders.py views`` builds them; ``wonders.py views --check`` proves coverage,
determinism and that every internal link resolves.
"""
from __future__ import annotations

import hashlib
import tempfile
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse

from ..loader import Book
from ..paths import BUILD
from ..records import Record, load_records

DEFAULT_BASE = "https://ericmourant.xyz/mw"


@dataclass
class Context:
    """Everything a view may read, and the one place it may write."""

    book: Book
    records: dict[str, Record]
    out: Path
    base_url: str

    @property
    def site(self) -> Path:
        return self.out / "html"

    @property
    def prefix(self) -> str:
        """The path part of the base URL, without a trailing slash."""
        return urlparse(self.base_url).path.rstrip("/")

    def url(self, route: str) -> str:
        return f"{self.base_url.rstrip('/')}/{route.lstrip('/')}"

    def href(self, route: str) -> str:
        return f"{self.prefix}/{route.lstrip('/')}"

    def record(self, entry_id: str) -> Record | None:
        return self.records.get(entry_id)


def make_context(book: Book, out: Path | None = None) -> Context:
    return Context(
        book=book,
        records={r.id: r for r in load_records(book)},
        out=out or BUILD,
        base_url=str(book.config.get("base_url") or DEFAULT_BASE),
    )


def _modules():
    """Imported here to keep the registry explicit and the graph acyclic."""
    from . import (app, citation, dataset, entry_page, graph, offline,
                   part_page, paths, people_index, search_index, sitemap,
                   timeline)
    return [entry_page, part_page, sitemap, citation, search_index, dataset,
            timeline, people_index, graph, paths, offline, app]


def build(book: Book, out: Path | None = None, only: set[str] | None = None) -> list[Path]:
    ctx = make_context(book, out)
    _seed_static(ctx.out)
    written: list[Path] = []
    for module in _modules():
        if only and module.SPEC["id"] not in only:
            continue
        written.extend(module.render(ctx))
    relativise(ctx.site, ctx.prefix, [p for p in written if p.suffix == ".html"])
    return written


def relativise(site: Path, prefix: str, pages: list[Path]) -> int:
    """Turn the pages' root-absolute links into links relative to each page.

    The renderers write ``/mw/w/014/`` because the site is published under
    ``https://ericmourant.xyz/mw``. That is right on the server and wrong for
    the copy a reader opens from the filesystem: ``file:///C:/mw/w/014/`` is not
    there, so every part page, timeline row and catalogue entry leads to a
    dead end. One pass over the pages just written fixes that for all of them:
    a relative path resolves under any prefix and from disk, and directory
    routes are pointed at their ``index.html`` because a browser opening a file
    does not serve one for a bare directory.

    Canonical URLs, the sitemap and the printed QR codes keep the absolute
    form: those are addresses on the web, not navigation inside the book.
    """
    import os
    import re

    prefix = prefix.rstrip("/")
    if not prefix:
        return 0
    pattern = re.compile(r'(href|src)="' + re.escape(prefix) + r'/([^"]*)"')
    changed = 0

    for page in pages:
        def rewrite(match: re.Match, page: Path = page) -> str:
            attr, target = match.group(1), match.group(2)
            landing = site / target
            if not target or target.endswith("/"):
                landing = landing / "index.html"
            rel = os.path.relpath(landing, page.parent).replace(os.sep, "/")
            return f'{attr}="{rel}"'

        text = page.read_text(encoding="utf-8")
        updated = pattern.sub(rewrite, text)
        if updated != text:
            page.write_text(updated, encoding="utf-8", newline="\n")
            changed += 1
    return changed


def _seed_static(out: Path) -> None:
    """A build into a fresh directory needs the hand-built site around it.

    ``index.html``, ``catalogue.html`` and ``assets/`` come from ``make web``;
    copying them keeps every relative link resolvable in a temporary build,
    which is what the determinism and link checks run against.
    """
    import shutil
    source = BUILD / "html"
    target = out / "html"
    if source.resolve() == target.resolve() or not source.exists():
        return
    target.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "catalogue.html"):
        if (source / name).exists():
            shutil.copy2(source / name, target / name)
    if (source / "assets").exists():
        shutil.copytree(source / "assets", target / "assets", dirs_exist_ok=True)


def _dig(data: dict, dotted: str):
    """Resolve a dotted path, descending into lists of objects.

    ``people.name`` means "a name on at least one person", which is what a
    person-grain view actually needs; a list with nothing in it resolves to
    ``None`` and is therefore reported as missing.
    """
    node = data
    for part in dotted.split("."):
        if isinstance(node, list):
            values = [_dig(item, part) for item in node if isinstance(item, dict)]
            values = [value for value in values if value not in (None, "", [], {})]
            node = values[0] if values else None
            continue
        if not isinstance(node, dict) or part not in node:
            return None
        node = node[part]
    return node


def _input_value(entry, record, path: str):
    """``entry.connections`` reads the entry; a trailing ``?`` means optional."""
    optional = path.endswith("?")
    if optional:
        path = path[:-1]
    if path.startswith("entry."):
        value = _dig(entry.meta, path[len("entry."):])
    else:
        value = _dig(record.data, path)
    if optional and value in (None, "", [], {}):
        return "present"          # absent is valid: no prerequisites, no people
    return value


def coverage(book: Book) -> list[str]:
    """Which records lack a field a view declares it needs."""
    ctx = make_context(book)
    missing: list[str] = []
    for module in _modules():
        for entry in book.entries:
            record = ctx.records.get(entry.id)
            if record is None:
                missing.append(f"{module.SPEC['id']}: {entry.id} has no record")
                continue
            for path in module.SPEC["inputs"]:
                value = _input_value(entry, record, path)
                if value in (None, "", [], {}):
                    missing.append(f"{module.SPEC['id']}: {entry.id} lacks {path}")
    return missing


def _hash_tree(root: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            rel = path.relative_to(root).as_posix()
            out[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return out


def check(book: Book) -> list[str]:
    """Determinism, coverage, declared outputs and internal links."""
    problems = coverage(book)
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        build(book, Path(a))
        build(book, Path(b))
        first, second = _hash_tree(Path(a)), _hash_tree(Path(b))
        if first != second:
            changed = sorted(set(first) ^ set(second))[:5]
            differing = sorted(k for k in first.keys() & second.keys()
                               if first[k] != second[k])[:5]
            problems.append(f"non-deterministic output: {changed + differing}")
        ctx = make_context(book, Path(a))
        problems.extend(_missing_outputs(ctx))
        problems.extend(_broken_links(ctx))
        problems.extend(_app_anchor_check(ctx))
    return problems


def _app_anchor_check(ctx: Context) -> list[str]:
    """The single-file application must not embed in-page wonder anchors.

    Entry bodies are rendered one at a time, so a leftover ``href="#wNNN"``
    inside the embedded content is a dead link (OPF of the app route set is
    ``?w=NNN``; the carve step rewrites them). Check the built file directly,
    including the JSON-escaped form.
    """
    problems: list[str] = []
    for app in ctx.site.glob("mw.html"):
        text = app.read_text(encoding="utf-8")
        if 'href=\\"#w' in text or 'href="#w' in text:
            problems.append("mw.html embeds in-page wonder anchors; "
                            "connection links must be ?w=NNN routes")
    return problems


def _missing_outputs(ctx: Context) -> list[str]:
    problems: list[str] = []
    for module in _modules():
        for pattern in module.SPEC["outputs"]:
            if not list(ctx.out.glob(pattern)):
                problems.append(f"{module.SPEC['id']}: nothing written at {pattern}")
    return problems


def _broken_links(ctx: Context) -> list[str]:
    """Every internal href must land on a generated file.

    Two kinds are checked: root-absolute links under our own prefix, and
    relative links (the masthead, the cite files) resolved from the page.
    """
    import re
    prefix = ctx.prefix
    problems: list[str] = []
    site = ctx.site
    for page in site.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        for href in sorted(set(re.findall(r'href="([^"]+)"', text))):
            if href.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            if any(ch in href for ch in " '\"+"):
                continue          # a script template, not a link
            clean = href.split("?")[0].split("#")[0]
            if not clean:
                continue
            if prefix and clean.startswith(prefix + "/"):
                target = site / clean[len(prefix) + 1:]
            elif clean.startswith(prefix + "/"):
                target = site / clean[len(prefix) + 1:]
            elif clean.startswith("/"):
                continue          # another site root: not ours to check
            else:
                target = (page.parent / clean)
            if str(clean).endswith("/") or target.is_dir():
                target = target / "index.html"
            if not target.exists():
                problems.append(f"{page.relative_to(site).as_posix()} → {href}")
    return sorted(set(problems))
