# Closing the two standing worklists

**Status:** proposal for author decision
**Prepared:** 25 November 2026
**Reads with:** `build/reports/editorial-audit.md` (the measurement) · `docs/04-editorial-status.md` (the register as it stood) · `docs/02-style-guide.md` (the accuracy rules) · `docs/brainstorm/plan.md` (the record layer)
**Supersedes nothing.** This sequences the closure of the two worklists the audit
ranked; every other document stays in force.

---

## 1. What the audit measured

| Fact | Number |
|:--|--:|
| Recorded gaps | 1,117 items, 615 distinct phrasings |
| Dates backed by a key in `research/references.bib` | 251 of 256 |
| Undated entries | 5 |
| Secondary dates (`also` items) without a source | 47, across 38 entries |
| Chronology display years that disagree with their basis key's year | 52 |
| Bibliography entries lacking a `year` field | 4 |
| Spoken descriptions present | 253 of 256; 0 reviewed |
| Spoken descriptions missing / length-flagged | 3 / 1 |

The 1,117 items collapse into two standing worklists — dating and attribution
unchecked against the sources (270 entries), spoken descriptions unreviewed
(254 entries) — plus 518 one-off, entry-specific gaps named in the audit's
§3b. This proposal closes the two standing worklists. The long tail is not
proposed here; it is the material of ordinary per-entry review.

A pass of a mechanical check is not editorial approval, and no check can
certify history or mathematics (AGENTS.md §4). Every step below therefore
says who does the certifying.

---

## 2. Worklist 1 — dating and attribution checked against the sources

**Closed means:** every chronology carries a basis that is a bibliography key;
every display date agrees with its source; the 5 undated entries carry a
decision; the standing gap text ("the sources behind the dating and
attribution … have not yet been checked against them") is replaced by a dated
register or removed.

### 2a · The mechanical pass (assistant, records and tooling only)

- **52 year disagreements** between a record's display date and its basis
  key's `year`. Most are composition-versus-publication (Newton wrote *De
  analysi* in 1669, published 1711; the record is right and deserves a
  one-line `notes`). Some look genuinely wrong and need a fix: 177
  Picard–Lindelöf (display 1820 on `picard1890`), 016 Pigeonhole (display
  1830 on `rittaud2014`, a 2014 history — the Dirichlet primary source is
  missing). Each of the 52 gets either a `notes` line, a corrected basis, or
  a corrected display, itemised in one reviewable diff.
- **4 bibliography entries lack a `year` field** (`oresme1350`, `alkaraji1010`,
  `brahmagupta628`, `ninechapters100` — the year is in the key's name). Add
  the field; these are ancient texts with century precision, nothing is
  reinterpreted.
- **A validator rule** so a display year that contradicts its basis key's
  year fails the build from then on. Without the rule the drift returns.

Touches: `content/resources/*.yaml`, `research/references.bib`,
`tools/wonders/validate.py`. No entry prose.

### 2b · The 5 undated entries

008 Arithmetic progressions · 077 Argument principle · 116 Orbit–stabiliser
theorem · 147 Law of total probability · 198 Conservation of angular
momentum.

The record layer refuses to guess, correctly. The assistant researches each
against the bibliography and standard histories, then brings a candidate
date with a basis and the honest status (`attested` or `attributed`); the
author approves or edits. One decision below (Q1).

### 2c · The 47 unsourced secondary dates

Earlier publications, rival attributions, completions — each either gets a
bibliography key or is folded into the main chronology. The assistant
prepares a candidate basis per item; the author approves. Records only.

### 2d · The claim-check register (270 entries — the human part)

The register the standing gap describes cannot be closed by a machine. At
the plan's own estimate of 30–45 minutes per entry it is 135–200 hours of
scholarship. The assistant's contribution is preparation: a per-entry
register of claims, keys and editions, pre-sorted so the author's pass is
ticking, not digging. The mode is a decision (Q2).

---

## 3. Worklist 2 — spoken descriptions reviewed

**Closed means:** every entry has a spoken description with status
`reviewed`; the standing gap text is replaced accordingly.

### 3a · The 3 missing (032 Four-colour, 202 Noether, 237 Bell)

The assistant drafts each from the display and the symbol glosses; the
author approves. Front matter only — the entry body is untouched.

### 3b · The 1 length flag (203 Maxwell, 71 words)

Four equations in one description. Split into one description per equation,
or keep as one. A decision (Q3).

### 3c · The 253 `auto` descriptions — the review itself is human

Mechanical checks pass 253 of 253 present (no formula-speak, all engage
their display). What remains is a hearing: a screen-reader user's judgement.
The assistant provides a risk-ranked review order (jargon-dense and long
descriptions first); who does the hearing is a decision (Q4).

### 3d · The status flips

`auto → reviewed` across the entries that pass the chosen review. A bulk
front-matter edit, authorised by Q4's completion, not before.

---

## 4. Costs and sequence

| Step | What happens | Touches | Effort | Who |
|:--|:--|:--|:--|:--|
| 2a | year-consistency pass + validator rule | records, bib, validate.py | ~1 session | assistant, then author reads the diff |
| 2b | 5 date decisions | records | research + 5 decisions | assistant prepares, author decides |
| 2c | 47 also-item sources | records | research + approval | assistant prepares, author approves |
| 2d | claim-check register | entries' discovery sections | 135–200 h | author (or a named reviewer) |
| 3a | 3 drafts | entry front matter | small | assistant drafts, author approves |
| 3b | 203's split | entry front matter | trivial | author's letter |
| 3c | the hearing | none | 4–8 h for all 253 | per Q4 |
| 3d | status flips | entry front matter | mechanical | assistant, after 3c |

Sequence: 2a → 2b → 2c (records settle first, they are the data every check
runs against), then 3a → 3b → 3d, with 3c and 2d proceeding in parallel with
everything else, because they are author hours, not tool hours.

---

## 5. Decisions

Each is answerable with one letter. The recommendation is first.

**Q1 — The 5 undated entries.** How do their dates get decided?
- **A.** Assistant researches each and brings a candidate date, basis and status; the author approves or edits. (Recommended — the author's time goes on judgement, not digging.)
- **B.** The author researches from primary sources directly; the assistant records the result.
- **C.** Leave them undated; the timeline views skip them, and the gap text stays.

**Q2 — The 270-entry claim-check.** Who does the checking?
- **A.** The assistant builds the register (claims, keys, editions, sorted by risk); the author works through it in batches. (Recommended — honest division: certification is the author's, preparation is mechanical.)
- **B.** The author checks without a prepared register.
- **C.** The standing gap text is removed now and the check is recorded per entry only when actually done (the register becomes a living note, not a promise).

**Q3 — Entry 203's 71-word description.** One description of four equations.
- **A.** Split into four descriptions, one per equation. (Recommended — a screen reader can revisit each equation separately.)
- **B.** Keep one description of the whole set.
- **C.** Split, and also trim each to the band in the audit.

**Q4 — The hearing for the 253 `auto` descriptions.** Who reviews them?
- **A.** The author, in risk-ranked batches prepared by the assistant, then the assistant flips the statuses in one diff. (Recommended — 4–8 hours, no new people.)
- **B.** An external screen-reader user reviews all 253; the assistant prepares the brief.
- **C.** The author reviews a sample (say 25 risk-ranked entries); the rest stay `auto` and the gap text stays until a full hearing is scheduled.

---

## 6. What approval authorises

Exactly these files change, and nothing else:

| File | Change |
|:--|:--|
| `content/resources/*.yaml` | the 2a/2b/2c corrections and decisions |
| `research/references.bib` | 4 missing `year` fields; any key the author's decisions require |
| `content/entries/*.md` front matter | `accessibility.spoken`, `accessibility.status`, `editorial.gaps` — never the body |
| `tools/wonders/validate.py` | the year-consistency rule |
| `build/reports/*` | regenerated |

No entry body prose is rewritten, no status ladder is moved beyond
`editorial-review`, and `archive/original-import/` is untouched. The audit
report is the scoreboard: after the work, `make audit` must show 256 sourced
dates, 256 reviewed spoken descriptions, and the two standing families gone
from the register.
