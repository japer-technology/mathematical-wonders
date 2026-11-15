"""The offline edition: the whole book in one file, with nothing to fetch.

This is the answer to a scanner with no signal, a laptop on a train, a library
machine with no network, and an archive fifty years from now: one HTML file that
carries the text, the mathematics, the stylesheet and the cover inside itself.

It is not the same artefact as the site.  There is no navigation chrome, no
catalogue, no scripts, no external stylesheet, no font download and no image
fetch — every request a browser would otherwise make has been removed or inlined.
Mathematics is MathML, as in every other format the book produces.

The file is regenerated from the manuscript on every build, so it cannot drift
from the printed book: the same entries, the same order, the same formulae.
"""
from __future__ import annotations

import base64
import subprocess
import tempfile
from pathlib import Path

from .. import build as build_mod
from ..build import find_tool
from ..paths import BUILD, TEMPLATES

SPEC = {
    "id": "offline-edition",
    "grain": "corpus",
    "form": ("html",),
    "inputs": (),
    "outputs": ("html/offline/*.html",),
    "cost": "generated",
    "gate": "one file; no external requests; opens from file://",
}

OFFLINE_CSS = """
/* ---------- offline edition: one column, no site chrome ---------- */
body.offline { background: var(--paper); }
body.offline .book {
  max-width: 40rem;
  margin: 0 auto;
  padding: 2.2rem 1.25rem 5rem;
}
.offline-title {
  text-align: center;
  margin: 2.6rem 0 3.6rem;
  padding-bottom: 2.2rem;
  border-bottom: 1px solid var(--hairline);
}
.offline-eyebrow {
  font-size: .74rem; letter-spacing: .22em; text-transform: uppercase;
  color: var(--muted); margin: 0 0 1.4rem;
}
.offline-book-title {
  font-size: 2.15rem; letter-spacing: -0.01em; margin: 0 0 .9rem;
  padding: 0; border: 0;
}
.offline-subtitle {
  font-style: italic; color: var(--muted); font-size: 1.02rem;
  max-width: 30rem; margin: 0 auto 1.8rem;
}
.offline-cover {
  display: block; width: min(58%, 15rem); height: auto;
  margin: 0 auto 1.6rem; border: 1px solid var(--hairline);
}
.offline-author { font-size: 1.02rem; letter-spacing: .05em; margin: 0 0 .4rem; }
.offline-note {
  font-size: .8rem; color: var(--muted); max-width: 26rem; margin: 1.2rem auto 0;
}
.offline-toc { margin: 0 0 3rem; }
.offline-toc details { border-top: 1px solid var(--hairline); border-bottom: 1px solid var(--hairline); padding: .8rem 0; }
.offline-toc summary {
  cursor: pointer; font-size: .76rem; letter-spacing: .18em;
  text-transform: uppercase; color: var(--muted);
}
.offline-toc nav#TOC { margin-top: .8rem; }
.offline-toc nav#TOC > ul { list-style: none; margin: 0; padding: 0; }
.offline-toc nav#TOC ul ul { list-style: none; margin: .2rem 0 .6rem 1rem; padding: 0; }
.offline-toc li { margin: .18rem 0; font-size: .92rem; }
.offline-toc a { text-decoration: none; }
.offline-toc a:hover { text-decoration: underline; }
.offline-body > h1 { margin-top: 3.2rem; }
.offline-colophon {
  margin-top: 4rem; padding-top: 1.2rem;
  border-top: 1px solid var(--hairline);
  color: var(--muted); font-size: .82rem;
}
@media print {
  body.offline .book { max-width: none; padding: 0; }
  .offline-toc details { display: none; }
}
"""


def _cover_html() -> str:
    """The cover, embedded, or nothing at all.

    Read from the real build root rather than the temporary one a check uses,
    so the file that ships and the file that is checked are byte-identical.
    """
    for candidate in (BUILD / "epub" / "cover.png", BUILD / "covers" / "cover.png"):
        if candidate.exists():
            data = base64.b64encode(candidate.read_bytes()).decode("ascii")
            return (f'<img class="offline-cover" alt="Front cover of the book" '
                    f'src="data:image/png;base64,{data}">')
    return ""


def render(ctx) -> list[Path]:
    source = build_mod.assemble(ctx.book)
    pandoc = find_tool("pandoc")
    out_dir = ctx.site / "offline"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "256-mathematical-wonders.html"

    with tempfile.TemporaryDirectory() as tmp:
        raw = Path(tmp) / "offline.html"
        subprocess.run(
            [pandoc, str(source), "-o", str(raw), "--standalone",
             "--from", "markdown+tex_math_dollars+smart",
             "--math-method=mathml", "--toc", "--toc-depth=2",
             "--template", str(TEMPLATES / "offline.html")],
            check=True, capture_output=True, text=True, encoding="utf-8",
        )
        html = raw.read_text(encoding="utf-8")

    css = (TEMPLATES / "book.css").read_text(encoding="utf-8")
    html = html.replace("<!--OFFLINE-CSS-->", f"<style>\n{css}\n{OFFLINE_CSS}\n</style>")
    html = html.replace("<!--OFFLINE-COVER-->", _cover_html())

    # Nothing may be left that a browser would fetch or execute.
    html = html.replace(' src="http', ' data-external-src="http')
    target.write_text(html, encoding="utf-8", newline="\n")
    return [target]
