"""The resource layer: one record per wonder, beside its entry.

The entry holds what a reader reads.  A *record* holds the facts a derivative
needs and the book does not print: when the result appeared, who is named, what
may be claimed about it, which facets it belongs to, where a reader can go next.

Design rules, all enforced by :func:`audit`:

* one record per wonder, at ``content/resources/NNN-slug.yaml``, named like its
  entry so that a change to both is one reviewable diff;
* the record never repeats a field the entry owns (title, expression, symbols,
  connections, sources) — it points at the entry;
* every fact carries a ``basis``: a bibliography key, a stable identifier, or
  the word ``unverified``;
* ``provenance`` says who is answerable: ``extracted`` is a machine draft and
  may never reach print, ``authored`` has been checked against the entry.

Nothing here writes prose.  A record is data, and the views in Programme B are
compiled from it.
"""
from __future__ import annotations

import functools
import re
from dataclasses import dataclass
from pathlib import Path

import jsonschema
import yaml

from .loader import Book, Entry
from .paths import RESEARCH, RESOURCES, SCHEMA, VOCAB

RESOURCE_SCHEMA = SCHEMA / "resource.schema.json"
VOCAB_FILE = VOCAB / "themes.yaml"
REFERENCES = RESEARCH / "references.bib"

# Fields the entry already owns.  A record carrying one is a second source of
# truth, whatever the intention.
FORBIDDEN = {
    "title", "expression", "symbols", "connections", "sources", "summary",
    "connection", "accessibility", "editorial", "status", "part", "discipline",
}


@dataclass
class Finding:
    level: str          # error | warning | note
    rule: str
    message: str
    where: str = ""


@dataclass
class Record:
    entry: Entry
    data: dict
    path: Path

    @property
    def id(self) -> str:
        return self.entry.id

    @property
    def slug(self) -> str:
        return self.entry.slug

    @property
    def tier(self) -> str:
        return self.data.get("tier", "generated")

    @property
    def provenance(self) -> str:
        return self.data.get("provenance", "extracted")

    @property
    def chronology(self) -> dict:
        return self.data.get("chronology") or {}

    @property
    def claims(self) -> list[dict]:
        return self.data.get("claims") or []

    @property
    def people(self) -> list[dict]:
        return self.data.get("people") or []

    @property
    def facets(self) -> dict:
        return self.data.get("facets") or {}

    @property
    def year(self) -> int | None:
        return self.chronology.get("first")

    @property
    def era(self) -> str:
        return era_of(self.year)

    @property
    def printable(self) -> bool:
        """Whether a public view may use this record without a caveat."""
        return self.provenance == "authored"


# -- vocabularies ------------------------------------------------------------

@functools.lru_cache(maxsize=1)
def load_vocab() -> dict:
    return yaml.safe_load(VOCAB_FILE.read_text(encoding="utf-8"))

def era_of(year: int | None) -> str:
    if year is None:
        return "unclassified"
    for era in load_vocab()["eras"]:
        start, stop = era.get("from"), era.get("until")
        if start is not None and year < start:
            continue
        if stop is not None and year > stop:
            continue
        if start is None and stop is not None and year > stop:
            continue
        return era["id"]
    return "unclassified"


def canonical_themes(values: list[str], vocab: dict | None = None) -> list[str]:
    """Map the author's theme words onto the controlled vocabulary."""
    vocab = vocab or load_vocab()
    aliases = vocab.get("aliases") or {}
    known = set(vocab["themes"])
    out: list[str] = []
    for value in values or []:
        theme = aliases.get(value, value)
        if theme in known and theme not in out:
            out.append(theme)
    return out


def bib_keys() -> set[str]:
    if not REFERENCES.exists():
        return set()
    text = REFERENCES.read_text(encoding="utf-8")
    return set(re.findall(r"@\w+\{([^,]+),", text))


def bib_year(key: str, text: str | None = None) -> int | None:
    """The year a bibliography entry records, or None when absent.

    Handles approximate years (``c. 1350``) and three-digit years (``628``).
    Callers auditing many records pass the pre-read file text; the reference
    file is read once per audit, not once per record.
    """
    if not REFERENCES.exists():
        return None
    if text is None:
        text = REFERENCES.read_text(encoding="utf-8")
    match = re.search(r"@\w+\s*\{" + re.escape(key) + r"\s*,", text)
    if not match:
        return None
    body = text[match.end():]
    end = body.find("\n@")
    body = body[:end if end > 0 else None]
    year = re.search(r"year\s*=\s*\{([^}]*)\}", body)
    digits = re.search(r"(\d{3,4})", year.group(1) if year else "")
    return int(digits.group(1)) if digits else None


# -- loading -----------------------------------------------------------------

def resource_path(entry: Entry) -> Path:
    return RESOURCES / f"{entry.id}-{entry.slug}.yaml"


def load_record(entry: Entry) -> Record | None:
    path = resource_path(entry)
    if not path.exists():
        return None
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return Record(entry=entry, data=data, path=path)


def load_records(book: Book) -> list[Record]:
    out = []
    for entry in book.entries:
        record = load_record(entry)
        if record is not None:
            out.append(record)
    return out


# -- audit -------------------------------------------------------------------

def _words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]{4,}", text.lower())}


def _surname(name: str) -> str:
    tail = name.replace("–", " ").replace("-", " ").split()
    return tail[-1].lower() if tail else ""


def audit(book: Book, only: set[str] | None = None) -> list[Finding]:
    """Validate every record and cross-check it against its entry."""
    findings: list[Finding] = []
    schema = __import__("json").loads(RESOURCE_SCHEMA.read_text(encoding="utf-8"))
    vocab = load_vocab()
    known_themes = set(vocab["themes"])
    keys = bib_keys()
    bib_text = REFERENCES.read_text(encoding="utf-8") if REFERENCES.exists() else ""

    def add(level: str, rule: str, message: str, where: str) -> None:
        findings.append(Finding(level, rule, message, where))

    for entry in book.entries:
        if only and entry.id not in only:
            continue
        record = load_record(entry)
        if record is None:
            add("error", "record.missing",
                f"no record at content/resources/{entry.id}-{entry.slug}.yaml", entry.id)
            continue
        data = record.data
        where = entry.id

        if record.path.name != f"{entry.id}-{entry.slug}.yaml":
            add("error", "record.filename",
                f"{record.path.name} does not match {entry.id}-{entry.slug}.yaml", where)

        try:
            jsonschema.validate(data, schema)
        except jsonschema.ValidationError as exc:
            add("error", "record.schema",
                f"{exc.message} at {list(exc.absolute_path)}", where)
            continue

        for field in sorted(FORBIDDEN & set(data)):
            add("error", "record.duplicate",
                f"'{field}' belongs to the entry, not the record", where)

        if data.get("id") != entry.id or data.get("slug") != entry.slug:
            add("error", "record.identity",
                f"id/slug {data.get('id')}/{data.get('slug')} do not match the entry", where)

        # -- provenance
        if data.get("provenance") == "authored" and not data.get("reviewed"):
            add("warning", "record.reviewed",
                "provenance is authored but no reviewed date is recorded", where)

        # -- chronology
        chron = record.chronology
        if chron.get("status") != "unknown" and chron.get("first") is None:
            add("error", "chronology.first",
                "a dated record needs a first year, or status unknown", where)
        if chron.get("first") is not None and chron.get("last") is not None:
            if chron["last"] < chron["first"]:
                add("error", "chronology.order", "last is before first", where)
        if chron.get("precision") == "unknown" and chron.get("status") != "unknown":
            add("warning", "chronology.precision",
                "precision is unknown while status claims a date", where)
        basis = str(chron.get("basis") or "")
        if basis and basis != "unverified" and basis not in keys:
            add("error", "chronology.basis",
                f"basis '{basis}' is not in research/references.bib", where)
        if chron.get("status") == "attested" and basis == "unverified":
            add("note", "chronology.bibliography",
                "date is documented but no bibliography record exists yet", where)
        display = str(chron.get("display") or "")
        years = re.findall(r"\b(1[0-9]{3}|20[0-9]{2})\b", display)
        if years and years[0] not in entry.body:
            add("warning", "chronology.traceable",
                f"display year {years[0]} does not appear in the entry", where)
        basis_year = bib_year(basis, bib_text) if basis and basis != "unverified" else None
        if (chron.get("precision") == "year" and len(years) == 1 and basis_year
                and years[0] != str(basis_year) and not chron.get("note")):
            add("error", "chronology.year",
                f"display year {years[0]} differs from the year recorded in "
                f"'{basis}' ({basis_year}); add a chronology note explaining "
                f"the difference", where)

        # -- people
        if not record.people:
            add("note", "people.empty", "no person is named in the entry", where)
        for person in record.people:
            name = str(person.get("name") or "")
            surname = _surname(name)
            if surname and surname not in entry.body.lower():
                add("warning", "people.traceable",
                    f"{name} is not named in the entry", where)
            basis = str(person.get("basis") or "")
            if basis and basis != "unverified" and basis not in keys:
                add("error", "people.basis",
                    f"{name}: basis '{basis}' is not in research/references.bib", where)

        # -- claims
        if not record.claims:
            add("error", "claims.empty",
                "a record needs at least one claim", where)
        seen: set[str] = set()
        body_words = _words(entry.body)
        for claim in record.claims:
            cid = str(claim.get("id"))
            if cid in seen:
                add("error", "claims.duplicate", f"claim id {cid} repeats", where)
            seen.add(cid)
            basis = str(claim.get("basis") or "")
            if basis and basis != "unverified" and basis not in keys:
                add("error", "claims.basis",
                    f"claim {cid}: basis '{basis}' is not in research/references.bib", where)
            claim_words = _words(str(claim.get("text") or ""))
            if claim_words:
                overlap = len(claim_words & body_words) / len(claim_words)
                if overlap < 0.35:
                    add("warning", "claims.traceable",
                        f"claim {cid} shares little vocabulary with the entry "
                        f"({overlap:.0%})", where)

        # -- facets
        for theme in record.facets.get("themes") or []:
            if theme not in known_themes:
                add("error", "facets.theme",
                    f"theme '{theme}' is not in content/vocab/themes.yaml", where)
        for prereq in record.facets.get("prerequisites") or []:
            if prereq == entry.id:
                add("error", "facets.prerequisite", "an entry cannot require itself", where)
            elif prereq not in book.by_id:
                add("error", "facets.prerequisite",
                    f"prerequisite {prereq} is not an entry", where)

        # -- tier promises
        if record.tier == "flagship" and not (data.get("exits") or {}).get("primary"):
            add("warning", "tier.primary-exit",
                "a flagship record should name a primary exit", where)

    return findings


@dataclass
class Coverage:
    total: int
    present: int
    missing: list[str]
    by_tier: dict[str, int]
    by_provenance: dict[str, int]
    by_status: dict[str, int]
    by_era: dict[str, int]
    people: int
    claims: int
    with_primary_exit: int
    with_plate: int
    with_basis: int


def coverage(book: Book) -> Coverage:
    records = {r.id: r for r in load_records(book)}
    missing = [e.id for e in book.entries if e.id not in records]
    by_tier: dict[str, int] = {}
    by_prov: dict[str, int] = {}
    by_status: dict[str, int] = {}
    by_era: dict[str, int] = {}
    people = claims = exits = plates = based = 0
    for record in records.values():
        by_tier[record.tier] = by_tier.get(record.tier, 0) + 1
        by_prov[record.provenance] = by_prov.get(record.provenance, 0) + 1
        status = record.chronology.get("status", "unknown")
        by_status[status] = by_status.get(status, 0) + 1
        by_era[record.era] = by_era.get(record.era, 0) + 1
        people += len(record.people)
        claims += len(record.claims)
        if (record.data.get("exits") or {}).get("primary"):
            exits += 1
        if record.data.get("plate"):
            plates += 1
        if str(record.chronology.get("basis")) not in ("", "None", "unverified"):
            based += 1
    return Coverage(
        total=len(book.entries), present=len(records), missing=missing,
        by_tier=by_tier, by_provenance=by_prov, by_status=by_status, by_era=by_era,
        people=people, claims=claims, with_primary_exit=exits, with_plate=plates,
        with_basis=based,
    )


# -- drafting ----------------------------------------------------------------

def skeleton(entry: Entry, vocab: dict | None = None) -> str:
    """A starting record for an entry, ready to be researched and signed."""
    vocab = vocab or load_vocab()
    themes = canonical_themes(entry.meta.get("themes") or [], vocab) or ["foundations"]
    data = {
        "schema_version": 1,
        "id": entry.id,
        "slug": entry.slug,
        "tier": "generated",
        "provenance": "extracted",
        "chronology": {
            "first": None, "last": None, "precision": "unknown",
            "display": "unknown", "status": "unknown",
            "basis": "unverified", "region": None, "also": [],
        },
        "people": [],
        "places": [],
        "claims": [],
        "facets": {
            "themes": themes,
            "difficulty": 3,
            "prerequisites": [],
            "open_problem": entry.kind == "statement" and "conjectur" in (entry.summary or "").lower(),
        },
        "licence": "text-default",
    }
    return yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=88)


def write_skeleton(entry: Entry) -> Path:
    path = resource_path(entry)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(skeleton(entry), encoding="utf-8", newline="\n")
    return path
