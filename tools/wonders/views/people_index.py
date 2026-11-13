"""The people index: everyone the book names, and where it names them.

Seven hundred appearances, four hundred and thirty-three people.  The index is
not a dictionary of biography — the records hold no life dates and inventing
them is exactly what this programme refuses.  What it holds is the trail: for
each person, the wonders in which the book names them and the role it gives
them, author, independent discoverer, populariser, critic, translator, editor.

Sorting is by surname, and the surname is the last word of the recorded name,
which is the convention the records follow.  Each person has a stable anchor, so
a link from elsewhere in the site lands on the person rather than the page.
"""
from __future__ import annotations

import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from . import _html

SPEC = {
    "id": "people-index",
    "grain": "person",
    "form": ("html",),
    "inputs": ("people.name?", "people.role?"),
    "outputs": ("html/people/index.html",),
    "cost": "generated",
    "gate": "every named person appears once, with every wonder that names them",
}

ROLE_ORDER = ("author", "independent", "populariser", "translator", "editor", "critic")


def _surname(name: str) -> str:
    parts = name.replace("–", " ").replace("-", " ").split()
    return parts[-1] if parts else name


def _key(name: str) -> str:
    text = unicodedata.normalize("NFKD", _surname(name))
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"[^a-z]", "", text.lower())


def _anchor(name: str) -> str:
    text = unicodedata.normalize("NFKD", name)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return "p-" + re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _identity(name: str) -> str:
    """A person's identity: letters and digits only, case and accents folded."""
    text = unicodedata.normalize("NFKD", name)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]", "", text.lower())


def _merge(target: dict, source: dict) -> None:
    for role, count in source["roles"].items():
        target["roles"][role] += count
    target["entries"].extend(source["entries"])


def _people(ctx):
    people: dict[str, dict] = {}
    for entry in ctx.book.entries:
        record = ctx.record(entry.id)
        if record is None:
            continue
        for person in record.people:
            name = str(person.get("name") or "").strip()
            if not name:
                continue
            row = people.setdefault(name, {"name": name, "roles": Counter(), "entries": []})
            row["roles"][str(person.get("role") or "author")] += 1
            row["entries"].append({
                "entry": entry,
                "role": str(person.get("role") or "author"),
                "work": str(person.get("work") or ""),
            })
    # Two spellings of one name — "De Moivre" and "de Moivre", "Al-Khwārizmī"
    # and "al-Khwarizmi" — are one person.  Fold them, keeping the spelling the
    # records use most (longest, then alphabetical, when the counts tie).
    by_identity: dict[str, list[str]] = defaultdict(list)
    for name in people:
        by_identity[_identity(name)].append(name)
    for group in by_identity.values():
        if len(group) == 1:
            continue
        group.sort(key=lambda n: (-len(people[n]["entries"]), -len(n), n))
        target = people[group[0]]
        for name in group[1:]:
            _merge(target, people.pop(name))
    # A record that names only the surname is naming the same person as the
    # record that gives the full name.  Merge only when the surname is
    # unambiguous; two different Gausses stay apart.
    by_surname: dict[str, list[str]] = defaultdict(list)
    for name in people:
        by_surname[_key(name)].append(name)
    for group in by_surname.values():
        full = [n for n in group if " " in n.strip()]
        bare = [n for n in group if " " not in n.strip()]
        if len(full) == 1 and bare:
            target = people[full[0]]
            for name in bare:
                _merge(target, people.pop(name))
    used: dict[str, int] = {}
    for row in people.values():
        seen: set[tuple[str, str]] = set()
        unique = []
        for appearance in row["entries"]:
            key = (appearance["entry"].id, appearance["role"])
            if key in seen:
                continue
            seen.add(key)
            unique.append(appearance)
        row["entries"] = sorted(unique, key=lambda r: r["entry"].id)
        row["roles"] = Counter(a["role"] for a in row["entries"])
        row["order"] = _key(row["name"])
        base = _anchor(row["name"])
        used[base] = used.get(base, 0) + 1
        row["anchor"] = base if used[base] == 1 else f"{base}-{used[base]}"
    return sorted(people.values(), key=lambda r: (r["order"], r["name"]))


def _roles(row) -> str:
    bits = [f"{role} of {count}" for role, count in
            sorted(row["roles"].items(), key=lambda kv: (ROLE_ORDER.index(kv[0])
                                                         if kv[0] in ROLE_ORDER else 9, kv[0]))]
    return "; ".join(bits)


def _person(row, href) -> str:
    items = []
    for appearance in row["entries"]:
        entry = appearance["entry"]
        work = f' — <span class="pp-work">{_html.escape(appearance["work"])}</span>' if appearance["work"] else ""
        items.append(f'<li><span class="pp-role">{appearance["role"]}</span> '
                     f'<a href="{_html.escape(href(entry))}">{entry.id} · {_html.escape(entry.title)}</a>{work}</li>')
    return (f'<div class="pp-person" id="{row["anchor"]}">'
            f'<h3>{_html.escape(row["name"])}</h3>'
            f'<p class="pp-summary">{_roles(row)}</p>'
            f'<ul>{"".join(items)}</ul></div>')


def render(ctx) -> list[Path]:
    people = _people(ctx)
    href = lambda entry: ctx.href(f"w/{entry.id}/")
    total = sum(len(r["entries"]) for r in people)

    groups: dict[str, list[dict]] = defaultdict(list)
    for row in people:
        letter = row["order"][:1].upper()
        groups[letter if "A" <= letter <= "Z" else "Other"].append(row)

    strip = " ".join(
        f'<a href="#letter-{letter}">{letter}</a>' for letter in sorted(groups)
    )
    sections = []
    for letter in sorted(groups):
        rows = groups[letter]
        sections.append(
            f'<section class="pp-group" id="letter-{letter}"><h2>{letter}</h2>'
            + "".join(_person(row, href) for row in rows) + "</section>"
        )

    top = sorted(people, key=lambda r: (-len(r["entries"]), r["order"]))[:14]
    top_rows = "".join(
        f'<tr><td><a href="#{row["anchor"]}">{_html.escape(row["name"])}</a></td>'
        f'<td class="pp-count">{len(row["entries"])}</td>'
        f'<td>{_html.escape(_roles(row))}</td></tr>' for row in top
    )

    role_totals = Counter()
    for row in people:
        for role, count in row["roles"].items():
            role_totals[role] += count
    roles_text = ", ".join(f"{role_totals[role]} {role}" for role in ROLE_ORDER if role_totals[role])

    body = f"""<article class="people">
  <p class="entry-number">Ordering view · people</p>
  <h1>The people index</h1>
  <p class="lead">{total} appearances of {len(people)} people, across {len(ctx.book.entries)} wonders:
  {roles_text}. The index records who the book names and in what role, not life dates;
  where a work is recorded against a person it is given, and nothing further is implied.</p>
  <nav class="pp-strip" aria-label="Jump to a letter">{strip}</nav>

  <section class="pp-top">
    <h2>Most named</h2>
    <table><thead><tr><th>Person</th><th class="pp-count">Wonders</th><th>Roles</th></tr></thead>
    <tbody>{top_rows}</tbody></table>
  </section>

  {''.join(sections)}

  <nav class="entry-nav" aria-label="Ordering views">
    <a href="{ctx.href('timeline/')}">Timeline</a>
    <a href="{ctx.href('graph/')}">Connection graph</a>
    <a href="{ctx.href('paths/')}">Reading paths</a>
  </nav>
</article>"""

    html_text = _html.page(
        ctx,
        title=f"The people index — {ctx.book.title}",
        description=f"Every person named in the book: {len(people)} people across {total} appearances.",
        canonical=ctx.url("people/"), depth=1, body=body, page_class="wide",
    )
    target = ctx.site / "people" / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html_text, encoding="utf-8", newline="\n")
    return [target]
