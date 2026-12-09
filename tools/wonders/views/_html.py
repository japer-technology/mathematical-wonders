"""Shared HTML for the view layer: escaping, pandoc, and the page shell."""
from __future__ import annotations

import html
import subprocess
from pathlib import Path

from ..build import find_tool

DESIGN = Path(__file__).resolve().parents[3] / "design"

PANDOC = ("--from", "markdown+tex_math_dollars+smart",
          "--to", "html5", "--mathml", "--wrap=none",
          "--metadata=lang:en-AU")

_pandoc_path: str | None = None


def _pandoc() -> str:
    global _pandoc_path
    if _pandoc_path is None:
        _pandoc_path = find_tool("pandoc")
    return _pandoc_path


def escape(text: str) -> str:
    return html.escape(str(text), quote=True)


def plain(text: str) -> str:
    """A summary without TeX delimiters, for meta tags and social cards."""
    import re
    def strip_math(match: re.Match) -> str:
        inner = re.sub(r"\\[a-zA-Z]+|[{}]", "", match.group(1))
        return inner
    out = re.sub(r"\$([^$]+)\$", strip_math, str(text))
    out = re.sub(r"\s+", " ", out).strip()
    return out


def markdown_to_html(text: str) -> str:
    """Render a fragment with the same reader settings as the book."""
    result = subprocess.run(
        [_pandoc(), *PANDOC],
        input=text, capture_output=True, text=True, encoding="utf-8",
    )
    if result.returncode != 0:
        raise RuntimeError(f"pandoc failed: {result.stderr[:400]}")
    return result.stdout.strip()


def display_math(latex: str) -> str:
    return markdown_to_html(f"$${latex}$$")


def inline_svg(path, label: str) -> str:
    """A drawing from design/, inlined, with the label as its accessible name.

    Thin wrapper over ``wonders.marks.clean`` so the view layer and the book
    builder share one sanitiser.
    """
    from .. import marks
    return marks.clean(Path(path), label)


def page(ctx, *, title: str, description: str, canonical: str, depth: int,
         body: str, extra_head: str = "", page_class: str = "") -> str:
    """The shell every generated page shares.

    ``depth`` is how many directories below the site root the page sits, so the
    asset and home links stay correct from ``/w/067/`` and ``/parts/V/`` alike.
    """
    up = "../" * depth
    home = f"{up}index.html"
    catalogue = f"{up}catalogue.html"
    timeline = f"{up}timeline/index.html"
    people = f"{up}people/index.html"
    graph = f"{up}graph/index.html"
    paths = f"{up}paths/index.html"
    app = f"{up}mw.html"
    body_attr = f' class="{page_class}"' if page_class else ""
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(plain(description))}">
<meta name="author" content="{escape(ctx.book.config.get('author', ''))}">
<link rel="canonical" href="{escape(canonical)}">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#fbf8f2">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#14161a">
<link rel="stylesheet" href="{up}assets/book.css">
<script src="{up}assets/site.js"></script>
{extra_head}</head>
<body{body_attr}>
<a class="skip" href="#main">Skip to content</a>
<header class="masthead">
  <div class="masthead-inner">
    <a class="wordmark" href="{home}">256 Mathematical Wonders</a>
    <nav class="site-nav" aria-label="Site">
      <a href="{home}">Read</a>
      <a href="{catalogue}">Catalogue</a>
      <a href="{timeline}">Timeline</a>
      <a href="{people}">People</a>
      <a href="{graph}">Graph</a>
      <a href="{paths}">Paths</a>
      <a href="{app}">App</a>
    </nav>
    <div class="site-tools">
      <button id="accent-toggle" type="button" aria-label="Shuffle highlight colour" title="Shuffle highlight colour">◉</button>
      <button id="theme-toggle" type="button" aria-label="Switch colour theme" title="Switch colour theme">◑</button>
    </div>
  </div>
</header>
<div class="view">
<main id="main" class="book">
{body}
</main>
</div>
<footer class="colophon">
  <p>{escape(ctx.book.title)} · {escape(str(ctx.book.config.get('edition', '')))}, {escape(str(ctx.book.config.get('year', '')))} · © {escape(str(ctx.book.config.get('year', '')))} {escape(str(ctx.book.config.get('author', '')))}</p>
  <p>Generated from the manuscript at <a href="{escape(ctx.base_url)}/">{escape(ctx.base_url)}</a>. Mathematics is MathML: no scripts are required to read it.
  Also available as <a href="{escape(ctx.base_url)}/offline/256-mathematical-wonders.html">a single offline file</a> — the whole book, nothing to fetch.</p>
</footer>
</body>
</html>
"""
