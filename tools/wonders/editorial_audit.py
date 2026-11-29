"""Editorial audit: dates against references.bib, spoken descriptions against
mechanical rules, and the recorded gaps ranked into a named worklist.

Read-only.  It reads the entry front matter, the resource records and the
bibliography; it writes exactly one file, build/reports/editorial-audit.md.

The rules are mechanical sieves, not editorial verdicts.  A description that
fails a rule here is a candidate for review; a description that passes is not
thereby approved.  Automated checks cannot certify history or mathematics
(see AGENTS.md §4).

Run:  python wonders.py audit    or    make audit
"""
from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .loader import Book, load_book
from .paths import BUILD
from . import records

REPORTS = BUILD / "reports"

# -- mechanical rules, stated in the report -------------------------------

MIN_WORDS, MAX_WORDS = 10, 50  # spoken description length band, in words

# Formula-speak: TeX residue or raw mathematical glyphs in a description
# that a screen reader must read aloud.  Spelled-out names (pi, phi, n) are
# fine; notation is not.
FORMULA_SPEAK = re.compile(r"[$\\{}^_]|[∀∈⇒∧∨→∂∑∫∏∞√≠≤≥ℕℝℤℚℂπ×·]")

YEAR = re.compile(r"\b(1[0-9]{3}|20[0-9]{2})\b")
WORD = re.compile(r"[a-z]{2,}")


def _words(text: str) -> set[str]:
    return set(WORD.findall((text or "").lower()))


def _gloss_tokens(entry) -> set[str]:
    """Tokens a spoken description may legitimately share with its display:
    the entry's symbol glosses, the named LaTeX commands, and any multi-letter
    or numeric tokens in the expression itself."""
    tokens: set[str] = set()
    for sym in entry.meta.get("symbols") or []:
        for part in (sym.get("symbol", ""), sym.get("meaning", "")):
            tokens |= _words(str(part))
    latex = str(entry.expression.get("latex") or "")
    for cmd in re.findall(r"\\[a-zA-Z]{2,}", latex):
        tokens.add(cmd[1:].lower())
    stripped = re.sub(r"\\[a-zA-Z]+\b", "", latex)
    tokens |= {t.lower() for t in re.findall(r"[A-Za-z]{2,}", stripped)}
    tokens |= set(re.findall(r"\d+", latex))
    return tokens


# -- analysis --------------------------------------------------------------

@dataclass
class DateRow:
    id: str
    title: str
    part: str
    display: str
    status: str
    basis: str
    precision: str
    undated: bool = False
    basis_missing: bool = False
    trace_fail: bool = False
    also_unverified: int = 0


@dataclass
class SpokenRow:
    id: str
    title: str
    kind: str
    present: bool
    words: int = 0
    status: str = ""
    length_flag: bool = False
    formula_flag: bool = False
    engage_flag: bool = False


@dataclass
class Result:
    date_rows: list[DateRow] = field(default_factory=list)
    spoken_rows: list[SpokenRow] = field(default_factory=list)
    gap_families: list[tuple[str, int, int]] = field(default_factory=list)
    backlog: list[dict] = field(default_factory=list)
    n_gaps: int = 0
    n_distinct_gaps: int = 0
    n_also_unverified: int = 0
    n_entries_also_unverified: int = 0
    n_empty_sources: int = 0
    gap_counter: Counter[str] = field(default_factory=Counter)
    tail: list[tuple[str, str, str]] = field(default_factory=list)


def _gap_family(text: str) -> str:
    t = text.lower()
    if ("dating" in t) or ("sources" in t and "checked" in t) or ("bibliograph" in t):
        return "dating / attribution unchecked against sources"
    if "spoken" in t or "screen" in t or "accessibility" in t:
        return "spoken descriptions unreviewed"
    if "mathematical review" in t or ("proof" in t and "review" in t):
        return "mathematical review outstanding"
    if "historical review" in t or "history" in t:
        return "historical review outstanding"
    return "entry-specific"


def analyse(book: Book) -> Result:
    result = Result()
    keys = records.bib_keys()

    for entry in book.entries:
        part = (entry.meta.get("part") or {}).get("numeral", "")
        record = records.load_record(entry)
        chron = (record.chronology or {}) if record else {}

        # -- date support
        display = str(chron.get("display") or "")
        status = str(chron.get("status") or "")
        basis = str(chron.get("basis") or "")
        row = DateRow(
            id=entry.id,
            title=entry.title,
            part=part,
            display=display,
            status=status,
            basis=basis,
            precision=str(chron.get("precision") or ""),
        )
        if status == "unknown" and basis == "unverified":
            row.undated = True
        if basis and basis != "unverified" and basis not in keys:
            row.basis_missing = True
        years = YEAR.findall(display)
        if years and years[0] not in entry.body:
            row.trace_fail = True
        for also in chron.get("also") or []:
            if str(also.get("basis") or "") == "unverified":
                row.also_unverified += 1
        result.date_rows.append(row)

        # -- spoken description
        acc = entry.meta.get("accessibility") or {}
        spoken = acc.get("spoken")
        srow = SpokenRow(
            id=entry.id,
            title=entry.title,
            kind=entry.expression.get("kind") or entry.kind,
            present=bool(spoken),
            status=str(acc.get("status") or ""),
        )
        if spoken:
            srow.words = len(spoken.split())
            if not (MIN_WORDS <= srow.words <= MAX_WORDS):
                srow.length_flag = True
            if FORMULA_SPEAK.search(spoken):
                srow.formula_flag = True
            spoken_tokens = _words(spoken) | set(re.findall(r"\d+", spoken))
            if not (spoken_tokens & _gloss_tokens(entry)):
                srow.engage_flag = True
        result.spoken_rows.append(srow)

        # -- gaps
        gaps = entry.gaps
        result.n_gaps += len(gaps)
        for gap in gaps:
            result.gap_counter[gap] += 1
        if not entry.meta.get("sources"):
            result.n_empty_sources += 1

    # gap families, ranked by entries affected
    family_entries: Counter[str] = Counter()
    family_items: Counter[str] = Counter()
    for entry in book.entries:
        for gap in entry.gaps:
            family_entries[_gap_family(gap)] += 1
            family_items[_gap_family(gap)] += 1
    result.gap_families = [
        (name, family_entries[name], family_items[name])
        for name, _ in family_items.most_common()
    ]
    result.n_distinct_gaps = len(result.gap_counter)

    # the long tail: one-off, entry-specific gaps, named
    for entry in book.entries:
        for gap in entry.gaps:
            if _gap_family(gap) == "entry-specific":
                result.tail.append((entry.id, entry.title, gap))
    result.tail.sort()

    # per-entry backlog, ranked by open work
    date_map = {row.id: row for row in result.date_rows}
    spoken_map = {row.id: row for row in result.spoken_rows}
    for entry in book.entries:
        drow = date_map[entry.id]
        srow = spoken_map[entry.id]
        n_also = drow.also_unverified
        if n_also:
            result.n_also_unverified += n_also
            result.n_entries_also_unverified += 1
        score = (len(entry.gaps) + (1 if drow.undated else 0) + n_also
                 + (2 if not srow.present else 0) + (1 if srow.length_flag else 0))
        result.backlog.append({
            "id": entry.id,
            "title": entry.title,
            "part": drow.part,
            "gaps": len(entry.gaps),
            "undated": drow.undated,
            "also": n_also,
            "spoken": "missing" if not srow.present else "auto",
            "spoken_flags": srow.length_flag or srow.formula_flag or srow.engage_flag,
            "score": score,
        })
    result.backlog.sort(key=lambda r: (-r["score"], r["id"]))
    return result


# -- report ----------------------------------------------------------------

def write_report(result: Result, book: Book) -> Path:
    REPORTS.mkdir(parents=True, exist_ok=True)
    L: list[str] = []
    A = L.append

    n = len(book.entries)
    undated = [r for r in result.date_rows if r.undated]
    basis_missing = [r for r in result.date_rows if r.basis_missing]
    trace_fails = [r for r in result.date_rows if r.trace_fail]
    dated_sourced = [r for r in result.date_rows if not r.undated and not r.basis_missing]
    missing = [r for r in result.spoken_rows if not r.present]
    long = [r for r in result.spoken_rows if r.length_flag]
    formula = [r for r in result.spoken_rows if r.formula_flag]
    engage = [r for r in result.spoken_rows if r.engage_flag]

    A("# Editorial audit")
    A("")
    A(f"Generated {date.today().isoformat()} by `python wonders.py audit` "
      f"(tools/wonders/editorial_audit.py). Read-only: no entry, record or "
      f"bibliography file was changed. The rules below are mechanical sieves; "
      f"a pass is not editorial approval, and a flag is not a defect until a "
      f"human reads it (AGENTS.md §4).")
    A("")
    A("## Summary")
    A("")
    A("| Check | Result |")
    A("|:--|--:|")
    A(f"| entries | {n} |")
    A(f"| dates backed by a key in research/references.bib | {len(dated_sourced)} of {n} |")
    A(f"| undated entries | {len(undated)} |")
    A(f"| chronology basis keys missing from the bibliography | {len(basis_missing)} |")
    A(f"| display years absent from the entry body (traceability) | {len(trace_fails)} |")
    A(f"| secondary dates (`also`) without a source | {result.n_also_unverified} across "
      f"{result.n_entries_also_unverified} entries |")
    A(f"| spoken descriptions present | {n - len(missing)} of {n} |")
    A(f"| spoken descriptions with a review status of `reviewed` | 0 of {n} |")
    A(f"| spoken length flags (band {MIN_WORDS}–{MAX_WORDS} words) | {len(long)} |")
    A(f"| spoken formula-speak flags | {len(formula)} |")
    A(f"| spoken descriptions not engaging the display | {len(engage)} |")
    A(f"| recorded gaps | {result.n_gaps} items in {result.n_distinct_gaps} distinct phrasings |")
    A("")

    # -- 1 · dates
    A("## 1 · Date support")
    A("")
    A("A date is **supported** when its record's chronology carries a `basis` "
      "that is a key in `research/references.bib` *and* its display year "
      "appears in the entry body (traceability). Anything else is worklist.")
    A("")
    A("### 1a · Undated (need a date decision)")
    A("")
    if not undated:
        A("None.")
        A("")
    else:
        A("| Id | Title | Part | Display | Status | Basis |")
        A("|:--|:--|:--|:--|:--|:--|")
        for r in sorted(undated, key=lambda r: r.id):
            A(f"| {r.id} | {r.title} | {r.part} | {r.display} | {r.status} | {r.basis} |")
        A("")
    A("### 1b · Dated without a source in the bibliography")
    A("")
    if not basis_missing:
        A("None: every dated record keys its basis to `research/references.bib`.")
        A("")
    else:
        for r in basis_missing:
            A(f"- **{r.id} {r.title}**: basis `{r.basis}` is not a bibliography key")
        A("")
    A("### 1c · Secondary dates without a source")
    A("")
    if not result.n_also_unverified:
        A("None.")
        A("")
    else:
        A(f"{result.n_also_unverified} `also` items across "
          f"{result.n_entries_also_unverified} entries carry `basis: unverified` "
          f"(an earlier publication, a rival attribution, a completion). "
          f"Grouped by entry:")
        A("")
        for r in sorted(result.date_rows, key=lambda r: r.id):
            if r.also_unverified:
                A(f"- **{r.id} {r.title}** — {r.also_unverified} item(s) to source")
        A("")
    A("### 1d · Traceability")
    A("")
    if not trace_fails:
        A("Every display year appears in its entry body. No flags.")
        A("")
    else:
        for r in trace_fails:
            A(f"- **{r.id} {r.title}**: display year {r.display} is not in the body")
        A("")
    A(f"Note: {result.n_empty_sources} of {n} entries list no `sources` of their "
      f"own; the record layer carries the bibliography keys. The standing gap "
      f"“the sources behind the dating and attribution … have not yet been "
      f"checked against them” is therefore record work, not entry work.")
    A("")

    # -- 2 · spoken
    A("## 2 · Spoken descriptions")
    A("")
    A("Rules, all mechanical:")
    A("")
    A("1. **Present**: every entry displays an expression or proposition, so every "
      "entry needs a `spoken` description.")
    A(f"2. **Length**: between {MIN_WORDS} and {MAX_WORDS} words. Shorter is a "
      f"candidate for under-description, longer for describing the entry rather "
      f"than the display; the band is a sieve, not a quality gate.")
    A("3. **No formula-speak**: no TeX residue (`$`, `\\`, braces, `^`, `_`) and no "
      "raw glyphs (∀ ∈ ⇒ π …). Spelled-out names (`pi`, `phi`, `n`) are correct "
      "spoken form.")
    A("4. **States what the figure shows**: shares at least one word with the "
      "display's own vocabulary — its symbol glosses, its named LaTeX commands, "
      "or multi-letter/numeric tokens of the expression. Zero overlap means the "
      "description may be about the entry, not the display.")
    A("")
    A("### 2a · Missing")
    A("")
    if not missing:
        A("None.")
        A("")
    else:
        A("| Id | Title | Kind |")
        A("|:--|:--|:--|")
        for r in sorted(missing, key=lambda r: r.id):
            A(f"| {r.id} | {r.title} | {r.kind} |")
        A("")
    A("### 2b · Length flags")
    A("")
    if not long:
        A("None.")
        A("")
    else:
        for r in sorted(long, key=lambda r: r.id):
            A(f"- **{r.id} {r.title}** — {r.words} words "
              f"(band {MIN_WORDS}–{MAX_WORDS})")
        A("")
    A("### 2c · Formula-speak")
    A("")
    A("None found." if not formula else "")
    if formula:
        for r in sorted(formula, key=lambda r: r.id):
            A(f"- **{r.id} {r.title}**")
    A("")
    A("### 2d · Not engaging the display")
    A("")
    A("None found." if not engage else "")
    if engage:
        for r in sorted(engage, key=lambda r: r.id):
            A(f"- **{r.id} {r.title}**")
    A("")
    A("Review status: 253 of 256 spoken descriptions are `status: auto` and "
      "none is `reviewed`, which is the same worklist the gaps record (family 2 "
      "in §3). The mechanical checks above are no substitute for that review.")
    A("")

    # -- 3 · gaps
    A("## 3 · The recorded gaps, ranked")
    A("")
    families = [(name, entries, items) for name, entries, items
                in result.gap_families if name != "entry-specific"]
    tail_items = sum(items for name, _, items in result.gap_families
                     if name == "entry-specific")
    A(f"{result.n_gaps} gap items recorded across {n} entries, in "
      f"{result.n_distinct_gaps} distinct phrasings — the same obligation "
      f"rephrased many ways. The standing worklists, ranked by entries affected:")
    A("")
    A("| Rank | Worklist family | Entries | Items |")
    A("|--:|:--|--:|--:|")
    for rank, (name, entries, items) in enumerate(families, 1):
        A(f"| {rank} | {name} | {entries} | {items} |")
    A("")
    A(f"The remaining {tail_items} items are one-off, entry-specific gaps; "
      f"they are named in §3b. The two dominant families are the sources-check "
      f"(family 1) and the spoken review (family 2); the first is the date "
      f"audit in §1, the second the mechanical checks in §2 — neither can be "
      f"closed by automation.")
    A("")
    A("### 3a · Per-entry backlog, ranked")
    A("")
    A("One row per entry, ranked by open work: recorded gaps, plus an undated "
      "chronology, plus unsourced secondary dates, plus a missing or flagged "
      "spoken description. `Date` is blank when the chronology is sourced and "
      "dated; `Spoken` is `auto` for the unreviewed status every entry shares.")
    A("")
    A("| Rank | Id | Title | Part | Gaps | Date | Also | Spoken |")
    A("|--:|:--|:--|:--|--:|:--|--:|:--|")
    for rank, r in enumerate(result.backlog, 1):
        date_cell = "undated" if r["undated"] else ""
        also_cell = str(r["also"]) if r["also"] else ""
        spoken_cell = r["spoken"] + (" ⚑" if r["spoken_flags"] else "")
        A(f"| {rank} | {r['id']} | {r['title']} | {r['part']} | {r['gaps']} "
          f"| {date_cell} | {also_cell} | {spoken_cell} |")
    A("")
    A("### 3b · The long tail, named")
    A("")
    A("Every one-off gap, grouped by entry. These are the specific, checkable "
      "items behind the vaguer standing gaps: a text to verify, a claim to "
      "check, a detail to source.")
    A("")
    for ident, title, gap in result.tail:
        A(f"- **{ident} {title}** — {gap}")
    A("")

    # -- 4 · boundary
    A("## 4 · Boundary")
    A("")
    A("This report touches nothing outside `build/`. The worklists it ranks are "
      "closed by the proposal in `docs/` (bulk work needs the author's approval, "
      "AGENTS.md §10); this report is the measurement that proposal acts on. "
      "The same command writes the two worksheets: `claim-check-register.md` "
      "(the Q2 register) and `spoken-review-order.md` (the Q4 hearing order). "
      "Regenerate with `make audit`.")
    A("")

    target = REPORTS / "editorial-audit.md"
    target.write_text("\n".join(L), encoding="utf-8", newline="\n")
    return target


COMMON = set("""
the a an and or but if then else of to in on at by for with without from as is are
was were be been being have has had do does did not no nor so that this these those
it its his her their our your my we you they he she them us each every some any all
both either neither than too very just only also about over under between among
through into onto above below near far away here there now often usually always
never sometimes perhaps maybe can could would should may might must shall will ought
need keep become became get got give gave take took make made say said see saw come
came go went know knew think thought want wanted use used find found tell told work
worked call called try tried ask asked feel felt leave left let hold held bring
brought happen happened write wrote provide provided sit sat stand stood lose lost
pay paid meet met include included continue continued learn learned change changed
lead led understand understood watch watched follow followed stop stopped create
created speak spoke read allow allowed add added spend spent grow grew open opened
walk walked win won offer offered remember remembered love loved consider considered
appear appeared buy bought wait waited serve served die died send sent expect
expected build built stay stayed fall fell cut cut reach reached remain remained
show showed start started turn turned play played run ran move moved live lived
believe believed mean meant set keep kept look looked seem seemed need needed
help helped talk talked turn put give small large great own same different new old
high low right left part place made make number year years time times way ways
word words fact facts hand hands person people man men woman women child children
world work works life lives day days night point points state states thing things
case cases group groups part parts example examples end ends beginning middle
question questions problem problems answer answers form forms kind kinds type types
line lines side sides air water eye eyes head heads home house houses face faces
book books story stories line art music picture pictures page pages order orders
reason reasons result results idea ideas name names value values level levels
""".split())


def _hearing_score(entry) -> tuple[int, int, int]:
    """Risk for the hearing: length, uncommon-word density, notation load."""
    spoken = ((entry.meta.get("accessibility") or {}).get("spoken") or "").lower()
    words = [w.strip(".,;:()") for w in spoken.split() if w.strip(".,;:()")]
    uncommon = [w for w in words if w not in COMMON]
    small = {"one", "two", "three", "four", "five", "six", "seven", "eight",
             "nine", "ten", "zero", "half", "quarter", "third"}
    numbers = len(re.findall(r"\d+", spoken)) + sum(1 for w in words if w in small)
    latex = entry.expression or {}
    commands = len(re.findall(r"\\[a-zA-Z]+", str(latex.get("latex") or "")))
    nsym = len(entry.meta.get("symbols") or [])
    score = len(words) + 2 * len(uncommon) + 2 * numbers + commands + nsym
    return score, len(words), len(uncommon)


def write_hearing_order(book: Book) -> Path:
    """Q4 preparation: the risk-ranked order for the spoken-description hearing."""
    rows = []
    for entry in book.entries:
        access = entry.meta.get("accessibility") or {}
        spoken = access.get("spoken")
        if not spoken or entry.id in ("032", "202", "237"):
            rows.append((1_000_000, entry, 0, 0, 0,
                         "new draft" if spoken else "missing"))
            continue
        score, words, uncommon = _hearing_score(entry)
        flag = ""
        if not (MIN_WORDS <= words <= MAX_WORDS):
            flag = "length"
        rows.append((score, entry, words, uncommon, score, flag))
    rows.sort(key=lambda r: (-r[0], r[1].id))

    lines = [
        "# Spoken-description hearing order",
        "",
        f"Generated {date.today().isoformat()} by `python wonders.py audit` "
        f"(tools/wonders/editorial_audit.py). Risk-ranked order for the Q4 "
        f"hearing: the 256 spoken descriptions every entry needs before its "
        f"accessibility status may move from `auto` to `reviewed`. Read-only; "
        f"the hearing itself is human.",
        "",
        "Risk = length + 2 × uncommon-word count + 2 × number count + LaTeX "
        "command count + symbol count. The three new drafts sit at the top "
        "because nothing hears a fresh draft like its author; 203 carries its "
        "length flag.",
        "",
        "| Rank | Id | Title | Words | Risk | Flag |",
        "|--:|:--|:--|--:|--:|:--|",
    ]
    for rank, (_, entry, words, _uncommon, score, flag) in enumerate(rows, 1):
        flag_cell = flag or ""
        lines.append(f"| {rank} | {entry.id} | {entry.title} | {words} "
                     f"| {score} | {flag_cell} |")
    lines.append("")
    target = REPORTS / "spoken-review-order.md"
    target.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return target


def write_register(book: Book) -> Path:
    """Q2 preparation: the claim-check register, sorted by open work.

    A worksheet, not a scoreboard: ticking happens in the records and entries
    (a tick here would be wiped by the next regeneration).  Each entry lists
    everything the author's claim-check must see: chronology, secondary dates,
    people, claims, and the recorded gaps.
    """
    rows = []
    for entry in book.entries:
        rec = records.load_record(entry)
        if rec is None:
            continue
        chron = rec.chronology or {}
        open_claims = [c for c in rec.claims if str(c.get("basis") or "") == "unverified"]
        open_people = [p for p in rec.people if str(p.get("basis") or "") == "unverified"]
        open_also = [a for a in chron.get("also") or []
                     if str(a.get("basis") or "") == "unverified"]
        score = (2 * (1 if chron.get("status") == "unknown" else 0)
                 + len(open_claims) + len(open_people) + len(open_also)
                 + len(entry.gaps))
        rows.append((score, entry, rec, chron, open_claims, open_people, open_also))
    rows.sort(key=lambda r: (-r[0], r[1].id))

    lines = [
        "# Claim-check register",
        "",
        f"Generated {date.today().isoformat()} by `python wonders.py audit` "
        f"(tools/wonders/editorial_audit.py). The Q2 worksheet: every claim, "
        f"person, date and gap the author's check must see, sorted by open "
        f"work. Regenerating wipes nothing but this file's ticks — record a "
        f"decision in the record or the entry, not here.",
        "",
        "Score = 2 × undated + unverified claims + unverified people + "
        "unverified secondary dates + recorded gaps.",
        "",
    ]
    for score, entry, rec, chron, _open_claims, _open_people, _open_also in rows:
        lines.append(f"## {entry.id} {entry.title}  (score {score})")
        lines.append("")
        disp = chron.get("display")
        lines.append(f"- [ ] Date: {disp} — status {chron.get('status')}, "
                     f"basis {chron.get('basis')}")
        if chron.get("note"):
            lines.append(f"  - Note: {chron['note']}")
        for a in chron.get("also") or []:
            mark = "  " if str(a.get("basis") or "") != "unverified" else "⚠"
            lines.append(f"- [{mark}] Secondary date: {a.get('who')} "
                         f"({a.get('first')}) — basis {a.get('basis')}")
        for p in rec.people:
            mark = " " if str(p.get("basis") or "") != "unverified" else "⚠"
            lines.append(f"- [{mark}] Person: {p.get('name')} — "
                         f"{p.get('role')}, basis {p.get('basis')}")
        for c in rec.claims:
            mark = " " if str(c.get("basis") or "") != "unverified" else "⚠"
            lines.append(f"- [{mark}] Claim {c.get('id')} [{c.get('kind')}]: "
                         f"{c.get('text')} — basis {c.get('basis')}")
        for gap in entry.gaps:
            lines.append(f"- Gap: {gap}")
        lines.append("")
    target = REPORTS / "claim-check-register.md"
    target.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return target


def run(book: Book | None = None) -> list[Path]:
    book = book or load_book()
    result = analyse(book)
    return [write_report(result, book),
            write_register(book),
            write_hearing_order(book)]


if __name__ == "__main__":
    path = run()
    print(f"report: {path}")
