# Design specification · version 1.4.0

The visual system for every publication. Content never depends on it: changing
this document's implementation restyles the book, the site, the posters and the
covers without touching a sentence of mathematics.

**Version history**

| Version | Change |
|:--|:--|
| 1.0.0 | Initial book theme: Libertinus Serif, oxblood accent, part openers, wonder headings |
| 1.1.0 | Poster system: paper and nocturne registers, four sizes, equation scale by formula length |
| 1.2.0 | Cover system; figure-wrapped equations with alt text; smarter heading text extraction |
| 1.3.0 | Wonder codes: a 20 mm mark in the heading block, 24 mm at the poster foot; the address is derived, never authored |
| 1.4.0 | T-shirt registers: black-on-transparent and white-on-transparent chest prints, 280 mm square, plate-first composition |
| 1.5.0 | Posters 1.5: equations measured and fitted to the sheet (one line spanning the width whenever it stays above 55 % of base size); shirt parts measured at natural width with a wrap-at-measure fallback and a height budget |
| 1.6.0 | Web from phone to 4K: fluid type, measure and canvas; a marginalia layout on wide screens; phone navigation and contents; a randomised highlight seeded at #AC43D9 and solved for AA contrast |
| 1.7.0 | Art editions below the gallery tier carry one whole-book code on the title page (16–20 mm) to the digital edition; level-1 headings no longer hyphenate |

## 1. Type

| Role | Family | Licence |
|:--|:--|:--|
| Book body, headings, display type | **Libertinus Serif** | SIL Open Font License 1.1 |
| Mathematics | **New Computer Modern Math** | SIL Open Font License 1.1 |
| Code, notation in the plain-text-adjacent contexts, web fallback | **DejaVu Sans Mono** | Bitstream Vera derivative, permissive |

Both serif faces are bundled with the typesetter, so a clean checkout builds
identically on any machine and in CI. No font is downloaded at build time.

**Sizes (print profile, 156 × 234 mm)**

| Element | Size | Setting |
|:--|--:|:--|
| Body | 10 pt | justified, leading 0.62 em, first-line indent 1.1 em |
| Wonder number (eyebrow) | 8 pt | small caps equivalent, 0.14 em tracking, oxblood |
| Wonder title | 15.5 pt | regular, −0.005 em tracking |
| Part label | 7.5 pt | 0.22 em tracking, oxblood |
| Part title | 26 pt | regular, −0.012 em tracking |
| Authored section label | 8 pt | caps, 0.2 em tracking, oxblood |
| Display equation | 1.06 em | centred, 1.15 em space above and below |
| Running head | 7.2 pt | 0.16 em tracking, muted |
| Folio | 8.2 pt | muted, outer edge |

Only one weight of serif is used. Hierarchy comes from size, spacing and one
accent colour, never from bold display type. Body bold (600) is used only for the
author's run-in labels — *What it says.* — and for emphasis he wrote himself.

**Measure**: one measure of 34 rem on the web. The root scales fluidly, 16 px on
a phone to 19.5 px at 4K (body 18 → 22 px), and the measure scales with it, so
the character count stays constant. In print the text block follows from the
margins, giving 62–68 characters at 10 pt.

## 2. Colour

| Token | Print / web light | Web dark | Use |
|:--|:--|:--|:--|
| ink | `#171512` | `#eae6dc` | body text |
| paper | `#ffffff` (print), `#fbf8f2` (screen) | `#14161a` | ground |
| accent (print) | `#7c1f24` oxblood | — | print rules, numerals, labels, links |
| highlight (web) | `#a636d6` (seed `#AC43D9`) | `#b75bde` | screen rules, numerals, labels, links; re-rolls on request |
| muted | `#6d665d` | `#98a0a8` | running heads, folios, colophon |
| hairline | `#cfc8bd` | `#2c333a` | rules, table borders |

Posters use a separate pair of registers: **paper** (`#f7f3ea` ground, `#171512`
ink, `#7c1f24` accent) for printing, and **nocturne** (`#101317` ground,
`#f0ece2` ink, `#d8ab57` accent) for screen artwork.

**Measured contrast** (WCAG 2.1, normal text needs 4.5:1; large text 3:1):

| Pair | Ratio |
|:--|--:|
| ink on paper | 18.22:1 |
| accent on paper | 10.10:1 |
| muted on paper | 5.66:1 |
| ink on cream | 16.45:1 |
| accent on cream (print) | 9.12:1 |
| highlight on cream (web light) | 4.81:1 |
| dark-theme ink on ground | 14.53:1 |
| highlight on dark ground | 4.80:1 |
| nocturne ink on ground | 15.79:1 |
| nocturne accent on ground | 8.76:1 |

Every pair clears AA; the ink pairs clear AAA. The web highlight solver keeps
every randomised hue at or above 4.6:1 in both themes (measured minimum 4.71:1
across all 360 hues). Colour is never the sole carrier of meaning: a link is also
underlined on hover and focus, and a proposition is marked by a rule as well as by
colour.

## 3. Page and grid

| Profile | Trim | Margins (inside / outside / top / bottom) |
|:--|:--|:--|
| print | 156 × 234 mm | 22 / 18 / 20 / 22 mm |
| digital | A5, 148 × 210 mm | 18 / 18 / 18 / 20 mm |

Two-sided printing: margins alternate automatically, folios sit on the outer
edge, and running heads alternate — book title on verso, part title on recto.
Neither appears on the title page, colophon or contents.

**Spacing scale** — 0.22 / 0.45 / 0.7 / 1.1 / 1.4 / 1.9 em. Nothing in the system
uses a spacing value outside this scale.

## 4. Page furniture

- **Part opener**: 30 mm of air, `PART V` in tracked small caps, the part title at
  26 pt, a 26 mm oxblood rule, then the part's introductory paragraph. The first
  wonder follows on the same page — the book has 256 of them, and 16 near-empty
  pages would be a waste of paper.
- **Wonder heading**: the id in tracked oxblood small caps, the title at 15.5 pt,
  a full-measure hairline beneath. Beside the words, on the outer edge of the
  text block, sits the wonder's code at 20 mm — 33 modules at 0.49 mm each. The
  heading is a two-column grid, so a long title wraps in its own column instead
  of colliding with the mark; on a verso page the code comes first and the words
  follow, keeping the mark on the outside of the spread. Nothing is set in type
  beside the code: the mark is the whole element. The heading is kept with the
  equation that follows it and is never split across pages.
- **Equation**: centred, one-sixth larger than body type, with generous space
  above and below, kept with the paragraph that follows.
- **Proposition** (verbal statements): italic, indented, marked with a 1.4 pt
  oxblood rule on the left. Statements are not dressed as equations.
- **Running heads and folios**: suppressed on the first three pages, then
  alternating as above.

## 5. Mathematics

- Display equations are centred and set in New Computer Modern Math at 1.06 em.
- Inline mathematics inherits the body size; no inline equation is enlarged.
- Fractions set inline stay slashed; display fractions use `\tfrac` only where
  the author's text used a vulgar fraction (½, ⅓).
- Every display carries alternative text in the catalogue; the tagged-PDF build
  wraps each display in a figure with `alt:` (see `03-publishing.md` §5).
- Notation is not restyled per entry. The canonical form lives in
  `expression.latex`, and the display is generated from it.

## 6. Web

- Fluid from 320 px to 4K: the root scales 16 → 19.5 px, the body 18 → 22 px,
  and the measure, gutters and furniture scale with it. The canvas is 96 rem.
- Above 94 rem the reading column sits on the page's centre line and the contents
  hang in the left margin; from 62 to 94 rem they form a left rail; below 62 rem
  the rail becomes a collapsible Contents block above the book.
- Phone masthead: wordmark and the two toggles on the first row, the section links
  in one horizontally scrolling row beneath. Very narrow phones shrink the
  wordmark so nothing wraps or overflows.
- Theme follows the operating system until the reader chooses otherwise; the theme
  and the highlight hue persist in `localStorage`. Both are applied in `<head>`,
  before first paint, so a dark-theme reader never sees a flash of cream.
- The highlight starts at `#AC43D9` and re-rolls when the reader presses ◉.
  `templates/site.js` solves the shade for the chosen hue against each ground, so
  every result clears AA. The stylesheet ships the seed's no-JS pair
  (`#a636d6` light, `#b75bde` dark).
- Long inline MathML becomes a horizontally scrollable chip; display equations
  centre with `fit-content` and scroll if wider than the measure. Diagrams keep
  their native scale on phones and scroll, rather than shrink into illegibility.
- Sticky masthead: read, catalogue, timeline, people, graph, paths, app, and the
  ◉ / ◑ toggles.
- Mathematics is MathML. No JavaScript is required to read the book; the scripts
  only add the theme, the highlight and the catalogue's search filter.
- Anchor convention: every wonder is `#wNNN` in every format.

## 7. Posters

One layout, four sizes (A4, A3, A2, 1080 pt square), two registers (paper,
nocturne). Composition, top to bottom: book title and part; a ghost numeral at
58 mm; the wonder title at 26 pt with an oxblood rule; the expression at 46 pt
scaled down for long formulae (×0.78 above 26 characters, ×0.6 above 44); the
summary; the symbol glossary; the declared connections, named; the hidden
connection in an accent-ruled block; a code in the foot's outer corner — 34 mm at
A4, growing with the square root of the page and capped at 60 mm, so a 380 mm
square carries a 46 mm mark rather than a quarter-page one. In the nocturne
register it sits on a white field. The wonder's plate is laid over the ghost
numeral at the top right, below the part label, at 36 mm × √k — the number reads
as the field the mark is drawn on. There is no footer: the mark is the last
element on the page, and the hidden connection keeps clear of it.

The expression is **measured and fitted to the sheet** (1.5.0): when a formula's
natural one-line width exceeds the content width it is scaled down to a single
line spanning the full width — but never below 55 % of its base size, below
which a multi-line display at full size reads better than a line of small type.
A formula that already fits at full size is scaled up to fill the width,
capped at 1.8 × the base. A formula that cannot fit one line above that floor
keeps its base size and wraps, as before — unless the build pre-split it at
its top-level $=$/$+$/$-$ operators, in which case the pieces are packed into
measured lines (greedy fill of the content width) and the lines are stacked
with a real gap of $0.12 \\times$ the base size: the engine's own wrap inside
one equation spaces its rows by the maths' internal row gap, which at 92 pt
lets them touch, so the split is what gives the five long formulae separated
lines. The split is depth-aware (delimiters, quoted strings and escaped
characters are respected) and each piece is laid out at its own fitted size,
never below its legible minimum. The measurements come from
`design/poster_probe.typ` (`typst query` on the same data the posters render),
and the base-size ladder above stays as the floor for the fitted size.

The symbol gloss is set in two columns at 6.4 pt, dropping to 5.8 pt above seven
symbols and 5.3 pt above ten, so a fourteen-symbol entry still fits its page.
Notation written linearly (`d_{k}`, `S^{n-1}`) is converted to real mathematics
by `tools/wonders/poster_text.py`; anything that converter is not certain of is
printed exactly as the author wrote it, never guessed. Every converted string is
compiled once against Typst before any poster is written, and a string Typst
rejects falls back to the literal form.

Everything scales from a single factor `k = page width / 210 mm`, so an A2 poster
is not a stretched A4 — it is the same design at twice the size.

**T-shirt registers** (1.4.0). Two transparent-ground chest prints, 280 mm
square. Pure art, one ink: the plate, the name, the mathematics and the hidden
connection — no numeral, no labels, no rules, no code, no accent colour. Every
part is set to one measure, the plate's 210 mm: a short name or formula is set
larger until its ink spans the measure, a long one smaller until it stays
inside it, so no part can ever run off the image. Each plate fits the same
210 × 130 mm field (a landscape mark fills the width, a square one the height).
The spaces between the parts absorb whatever the contents leave, so the block
always fills the square with 4 mm of padding. `tshirt` draws black (`#171512`)
for light fabric; `tshirt-white` draws the identical composition in white
(`#f0ece2`) with the plate's drawing inverted, for dark fabric. The ground is
transparent — the shirt is the paper. Build with
`make posters ID=NNN SIZES=tshirt,tshirt-white FORMATS=png,svg` (PNG at 300 ppi
for DTG, SVG for screen separations).

Shirt parts are **measured at their natural one-line width** (1.5.0), not at
the measure: a part that fits one line at or above 40 % of its base size is
scaled to it (up to the part's cap), and one that would be smaller wraps at
the measure instead. The maths carries a 76 mm height budget — what the plate,
title and connection leave of the canvas — so a nested fraction can never push
the connection off the print, and the bottom inset carries 3 mm of reserve
because the last part's ink overhangs its measured box by about a millimetre.

## 8. Covers

- **Ebook**: 1600 × 2560 px, nocturne ground, title at 112 pt, brass rule,
  italic subtitle, author and edition at the foot.
- **Print wrap**: back + spine + front at trim size + 3 mm bleed. The spine is
  computed from the real page count, not guessed. The barcode area is left clear.

## 9. Changing the design

| To change | Edit | Rebuild |
|:--|:--|:--|
| Book typography, spacing, page furniture | `design/theme.typ` | `make book` |
| Poster look | `design/poster.typ` | `make posters` |
| Covers | `design/cover.typ` | `make all` |
| Word styles | `templates/reference.docx` (via `tools/make_reference_docx.py`) | `make word` |
| Website look and behaviour | `templates/book.css`, `templates/html.html`, `templates/site.js` | `make web` |
| Ebook look | `templates/epub.css` | `make epub` |

No design change requires editing a file under `content/`. That is the invariant
this specification exists to protect.
