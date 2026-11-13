"""The sitemap: every canonical URL the site publishes, and nothing else."""
from __future__ import annotations

from pathlib import Path

SPEC = {
    "id": "sitemap",
    "grain": "corpus",
    "form": ("xml",),
    "inputs": (),
    "outputs": ("html/sitemap.xml",),
    "cost": "generated",
    "gate": "one canonical URL per wonder; parts and indexes included",
}


def render(ctx) -> list[Path]:
    routes = [""] + ["catalogue.html"]
    routes += ["timeline/", "people/", "graph/", "paths/"]
    routes += [f"parts/{part['slug']}/" for part in ctx.book.parts]
    routes += [f"wonders/{e.id}-{e.slug}/" for e in ctx.book.entries]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for route in routes:
        lines.append(f"  <url><loc>{ctx.url(route)}</loc></url>")
    lines.append("</urlset>")
    target = ctx.site / "sitemap.xml"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return [target]
