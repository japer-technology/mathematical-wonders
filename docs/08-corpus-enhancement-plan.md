# 08 · Corpus enhancement proposal

**Status:** superseded — the programme was carried out in November 2026; all 256
entries now stand at the proposed standard. Kept as the record of what was
proposed and why. Current work is sequenced in [`brainstorm/plan.md`](brainstorm/plan.md).
**Prepared:** 29 October 2026

This proposal turns the 253 imported summaries into finished editorial entries
at the standard demonstrated by 001 (*Peano axioms*), 067 (*Euler’s identity*)
and 256 (*AdS/CFT correspondence*). It is a writing and research programme, not
a mechanical expansion. Approval of this document is required before bulk
editing begins.

## 1. The outcome

Every wonder should give an intelligent non-specialist a defensible answer to
five questions: what is being claimed, why it is true or credible, where it came
from, what it made possible, and how it connects to the rest of the book.

“World class” will mean something testable here:

- the mathematics is precise without assuming specialist fluency;
- the prose is concrete, calm and recognisably written rather than templated;
- the demonstration shows the governing idea instead of restating the result;
- historical claims are traceable to sources that have actually been checked;
- the status of each claim is explicit: theorem, proof sketch, analogy,
  conjecture, empirical result or open problem;
- uncertainty is recorded rather than concealed;
- every entry earns its opening and its final sentence.

The ten-part architecture in `02-style-guide.md` remains the normal shape, with
700–1,300 words as a useful range rather than a quota. Sections may be combined
when the material becomes clearer, but none of their intellectual jobs may be
silently omitted.

## 2. Baseline and scope

The measured baseline is:

| Measure | Current state |
|:--|--:|
| Entries | 256 |
| Full exemplars | 3 |
| Draft summaries to develop | 253 |
| Recorded words | 15,499 |
| Mean draft length | 48.3 words |
| Recorded editorial gaps | 1,529 |
| Bibliography records | 15 |
| Verbal propositions | 72 |
| Medium-confidence notation conversions | 62 |
| Machine-drafted spoken descriptions | 256 |

The programme covers all 253 drafts. Every one still uses the same three-part
import skeleton and has empty `symbols`, `sources` and `connections` fields.
Their recorded lengths range from 36 to 63 words. The three exemplars will
receive a full claim-to-source and cross-corpus review. They establish the
architecture and voice, not an infallible factual baseline: each still records
unresolved review work, and a specific mathematical, historical or editorial
defect will be corrected rather than copied into the rest of the book.

At the exemplars’ mean length, completion would add roughly 266,000 words and
produce a manuscript of about 282,000 words. The bibliography will also grow
substantially. Neither scale can be handled responsibly as one undifferentiated
rewrite.

## 3. Decisions and safe defaults

Approval of this proposal accepts these defaults:

1. `expression.source` remains byte-for-byte unchanged. Any correction or
   modernisation belongs in `expression.latex` and is explained in
   `expression.notes`.
2. The 72 verbal propositions remain propositions. A formula will replace one
   only when it adds mathematical content and the author approves that specific
   change.
3. No entry will be advanced beyond `editorial-review`. `author-approved` and
   `publication-ready` remain decisions for the author.
4. Authored equation descriptions will replace mechanical wording, but
   `accessibility.status` will remain `auto` until a real accessibility review.
5. Length will follow the subject. A short entry may be excellent below 700
   words; a difficult entry may exceed 1,300 only when every extra paragraph is
   doing necessary work.
6. Diagrams will be added only where they carry an argument that prose cannot
   carry as well. Their sources will live under `design/figures/` and every
   reference will have useful alt text.

## 4. What will not change

- Nothing under `archive/original-import/` will be edited.
- Entry ids, order and numbering will not change.
- Generated files under `build/` and `catalogue/export/` will never become
  sources of truth.
- No history, date, attribution, quotation or bibliographic detail will be
  invented to make an entry feel complete.
- No formula will be duplicated in the body merely to make the entry look more
  mathematical.
- The ten headings will not become a fill-in-the-blanks template. Repeated
  rhythms, generic significance paragraphs and interchangeable reflections are
  failures even if the structure validates.

## 5. The exemplar rubric

Each entry will be judged against the intellectual work done by the exemplars:

| Section | Required work |
|:--|:--|
| The wonder | Begin with the tension, compression or consequence that makes the result worth attention; do not begin with a definition. |
| The expression | State what kind of object or claim the expression is and relate every part of it to the result. |
| The meaning | Give the reader a durable mental model rather than a paraphrase of the symbols. |
| The symbols | Define every symbol, including identities, indices, domains and conventions that specialists take for granted. |
| The discovery | Distinguish origin, priority, notation and later influence; support every historical claim. |
| The insight | Isolate the mechanism that makes the result work. |
| The demonstration | Supply a calculation, example, derivation, proof or labelled proof sketch that genuinely tests the claim. |
| The significance | Explain a causal consequence: what became possible, simpler or newly visible. |
| The connections | Name real entry ids and state the mathematical relationship in prose. |
| The reflection | End with a precise consequence of the argument, not a slogan about beauty or profundity. |

The prose pass will also check British spelling, typographic punctuation,
sentence rhythm, unexplained jargon, empty superlatives, repeated metaphors and
paragraphs that could be moved unchanged to another entry.

## 6. Research before prose

Each entry begins with a compact research pack, completed before drafting:

1. Establish the exact mathematical statement and its epistemic status.
2. Check the displayed expression against the prose and the imported source.
3. List every symbol and convention the entry will need.
4. Identify a demonstration appropriate to the reader and verify every step.
5. Identify the historical claims worth making, then find defensible sources.
6. Propose connections to real entries and state why each connection exists.
7. Record unresolved questions in `editorial.gaps`.

Primary sources are preferred for origin and priority. Authoritative secondary
sources may establish context or explain a technical result. A source will not
be cited as read unless it has been inspected. Unchecked publication details
will stay marked in the BibTeX `note` field. When evidence is incomplete, the
prose will say so.

## 7. Pilot: ten deliberately different entries

The first batch is a stress test, not a collection of easy favourites:

| ID | Entry | What it tests |
|:--|:--|:--|
| 002 | Mathematical induction | continuity with 001; a compact proof technique with well-documented history |
| 032 | Four-colour theorem | a verbal proposition, computer-assisted proof and disputed historical narratives |
| 045 | Pick’s theorem | a geometric demonstration and the case for a diagram |
| 093 | Riemann hypothesis | strict separation of theorem, evidence and open conjecture |
| 108 | Singular value decomposition | medium-confidence sigma notation, linear algebra and practical significance |
| 128 | Yoneda lemma | a highly abstract verbal claim explained without false simplification |
| 146 | Bayes’ theorem | elementary algebra whose interpretation requires care |
| 171 | Church–Turing thesis | a thesis rather than a theorem; historical and philosophical precision |
| 202 | Noether’s theorem | a bridge from symmetry to conservation with necessary physical assumptions |
| 237 | Bell’s theorem | mathematics, experiment and the limits of popular shorthand |

These entries will be researched, written, independently reviewed and rendered
before the programme scales. The author will review the pilot for voice, depth
and tolerance for technical detail. Corrections to the rubric will be applied
to the pilot before the remaining 243 drafts are touched.

## 8. The per-entry workflow

1. **Research.** Build the research pack and add checked bibliography records.
2. **Draft.** Write the body and update `symbols`, `connections`, accessibility
   descriptions, `editorial.word_count`, `editorial.sections` and honest gaps.
   Set `editorial.imported: false` only when the entry has genuinely become
   authored work.
3. **Mathematical review.** Check formula–prose agreement, domains, assumptions,
   symbol definitions, demonstration steps and the strength of every claim.
4. **History review.** Check names, dates, priority, quotations and the relevance
   of every source against the cited material.
5. **Editorial review.** Check structure, voice, clarity, duplication,
   accessibility, connections and the opening and close.
6. **Proof.** Inspect PDF and HTML in the real page design; add DOCX for complex
   notation or layout. Fix overflow, stranded headings and unreadable displays.
7. **Status.** Advance through the status ladder only after the corresponding
   pass is complete, stopping at `editorial-review`.

The person or agent performing a review pass should not be the sole author of
the prose being reviewed. Automated validation is a guardrail, not a substitute
for any of the three reviews.

## 9. Scaling after the pilot

The remaining 243 entries will be handled in 30 batches of eight and one final
batch of three. Batches will follow mathematical neighbourhoods rather than
blind numeric slices so that notation and cross-references can be checked in
context. No two concurrent editors will modify the same entry or bibliography
record.

Every batch must:

- keep its diff limited to the intended entries, their sources and necessary
  figures or guardrail code;
- proof every entry in PDF and HTML;
- proof complex notation in DOCX and sample at least one DOCX per batch;
- run the complete validator and resolve every error and warning;
- receive separate mathematical, historical and editorial review;
- leave specific gaps for anything that could not be established.

At the end of each part, the sixteen entries will be read consecutively. This
part-level pass will catch repeated openings, inconsistent terminology,
duplicated explanations and weak transitions that entry-level review cannot.

## 10. Guardrails to add before scaling

The current validator checks structure, reference keys, notation hygiene and
artefact presence, but it cannot certify the editorial standard. Before work
moves beyond the pilot, small deterministic checks should be added for:

- exact preservation of every imported `expression.source` value;
- agreement between actual and recorded word counts;
- agreement between body headings and `editorial.sections`;
- missing image files and missing or empty image alt text;
- duplicate substantial paragraphs across entries;
- current artefacts being rebuilt after their source entries.

These checks will still not certify mathematical truth, historical accuracy,
source relevance, symbol completeness or prose quality. Those remain review
tasks.

## 11. Acceptance gates

### Per entry

- The id, order and original `expression.source` are unchanged.
- The expression, explanation and demonstration describe the same object.
- Every symbol and convention is defined in prose and front matter.
- Assumptions and claim status are explicit.
- Historical claims are supported by relevant, checked bibliography records.
- The demonstration demonstrates rather than restates.
- Connections resolve and their relationships are explained.
- Spoken wording and extra display-equation alternatives are authored.
- Word count, section list and gaps describe the file that actually exists.
- The rendered PDF and HTML are clean.
- An independent reviewer has completed each required pass.
- Status does not exceed `editorial-review`.

### Per batch

- Only intended source files changed.
- Validation reports zero errors; every warning has a recorded disposition.
- All proofs were inspected, not merely generated.
- Bibliographic metadata and source relevance were checked manually.
- No new generic prose, repeated paragraph or unearned superlative entered the
  corpus.

### Whole corpus

- All 253 drafts have full treatments or a specific, defensible reason for a
  different length or structure.
- The six generic imported gap classes have been closed or replaced by genuine,
  entry-specific gaps.
- All 62 medium-confidence notation cases have been resolved or retained with a
  precise reason.
- The three exemplars and every part have passed a cross-corpus consistency
  read.
- Every publication format has been rebuilt from the edited sources.
- Cross-references work in the assembled book and validation has zero errors.
- Accessibility descriptions are authored, while human review remains honestly
  outstanding where it has not occurred.
- No entry is marked `author-approved` or `publication-ready` by an agent.

## 12. Build and verification rhythm

On this Windows checkout the direct commands are the reliable equivalents of
the Make targets:

```powershell
.venv\Scripts\python.exe wonders.py proof 002 --formats pdf,html,docx
.venv\Scripts\python.exe wonders.py validate
.venv\Scripts\python.exe wonders.py build all
.venv\Scripts\python.exe wonders.py status
```

Proofs run while an entry is being written. Validation runs after every entry
and batch. A full build runs after the pilot, after each completed part, and
before the final corpus review. Final validation runs only after the full build,
so it inspects current artefacts rather than stale ones.

## 13. Approval gates

There are two author decisions:

1. **Approve this proposal.** That authorises the guardrail work and the
   ten-entry pilot.
2. **Approve the corrected pilot standard.** That authorises the remaining 243
   entries in the batch programme above.

Approval does not certify any entry as mathematically or historically correct.
It approves the method by which that work will be done.
