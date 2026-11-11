# Print form: the changes the book actually needs

**Status:** print specification for decision  
**Prepared:** 11 November 2026  
**Measured:** QR sizes and typographic geometry, 11 November 2026  
**Related:** [`00-overview.md`](00-overview.md) · [`qr/02-print-engineering.md`](qr/02-print-engineering.md)

## 1. The principle

The book’s form changes for one reason: **to show a code and explain it.** Every
other change on this page is optional, priced separately, and can be declined
without affecting the QR programme.

That distinction was buried in the track documents. It is the point of this one.

| Change | Status | Page cost |
|:--|:--|--:|
| QR block at the foot of the entry | **Required** | ~1.5 lines per entry |
| "How to read this book" note on codes | **Required** | 1 page |
| Colophon and errata note | **Required** | a few lines |
| Plate per entry | Optional | 33–80 pages (estimate) |
| Chronology appendix | Optional | 4–6 pages |
| Lineage strip or date line | Optional | 0–16 pages |

The current print profile, from `book.yaml`: 156 × 234 mm trim, margins 22 mm
inside, 18 mm outside, 20 mm top, 22 mm bottom, 10 pt Libertinus Serif, leading
0.62 em. The text block is about 116 × 192 mm.

## 2. Required: the QR block

### Geometry

| Property | Value | Why |
|:--|:--|:--|
| Box | 20 mm square including quiet zone | 0.54 mm per module for a 29-module code |
| Quiet zone | 4 modules on every side | ISO/IEC 1804; the block’s padding guarantees it |
| Position | Foot of the entry’s final page, aligned to the outer edge | Inside the text block; away from the gutter |
| Clearance | 10 mm from trim; never in the margin or the gutter | A code in the margin cannot hold its quiet zone |
| Ink | Black on paper only | Contrast is the cheapest reliability win |
| Vector | SVG placed by Typst | No raster, no DPI question |

```
   ┌────────────────────────────────────────────┐
   │  … entry text …                            │
   │                                            │
   │  ─────────────────────────────── hairline  │
   │  TRY IT                    ▛▀▀▜           │
   │  ericmourant.xyz/mw/w/067  ▙▄▄▟  20 mm    │
   └────────────────────────────────────────────┘
        label 7.5 pt          URL 8 pt
```

### Type and copy

| Element | Spec | Copy |
|:--|:--|:--|
| Label | 7.5 pt small caps, tracking 0.22 em, accent colour | `TRY IT` or `GO DEEPER` |
| URL | 8 pt, same colour as body, no underline | `ericmourant.xyz/mw/w/067` |
| Rule | 0.4 pt hairline above, existing token | No box, no tint, no background |
| Alt text | In the source, not the layout | `QR code: the entry at ericmourant.xyz/mw/w/067` |

The label names the action, not the destination. "Try it" survives a change of
destination; "Wolfram Alpha" does not.

### The three coverage variants

| Variant | Codes | Page cost | When |
|:--|--:|--:|:--|
| Per entry | 256 | ~1.5 lines each | The full programme |
| Per part | 16 | ~1.5 lines × 16 | If per-entry codes prove too noisy |
| Front matter only | 1 | a few lines | The smallest safe version |

The block is the same component at all three coverages. The pilot decides which.

### Format matrix

| Format | Code | Link | URL in type |
|:--|:--:|:--:|:--:|
| Print PDF | ● | ○ | ● |
| Digital PDF | ● | ● | ● |
| EPUB | ○ | ● | ● |
| HTML | ○ | ● | ● |
| Word | ○ | ● | ● |
| Plain text | ○ | ○ | ● |
| Posters | ● | ○ | ● |

One source block in the entry’s front matter produces all three. The generator and
validator rules are in [`qr/03-production-pipeline.md`](qr/03-production-pipeline.md).

## 3. Required: "How to read this book" note

One page, in the front matter, before the first entry. It answers four questions
in about 200 words:

1. **What is the code?** A link to a page about this wonder, at
   `ericmourant.xyz/mw`.
2. **What is there?** A computed value, a reference, an interactive figure, a
   source, and the entry’s date and lineage.
3. **What if it does not scan?** Type the URL printed beside it. The book does not
   require the code.
4. **What happens to me when I scan?** Nothing is tracked; the site sets no
   cookies; following an external link leaves the site.

A fifth point is optional and should be decided: whether the note names
Wolfram|Alpha and the other destinations, or only describes them generically.

## 4. Required: colophon and errata note

Two or three lines at the back:

- the edition and year (already in the colophon);
- the address for corrections: `ericmourant.xyz/mw/about/errata`;
- a sentence inviting a report when a code fails, with the wonder number.

This is the cheapest reliability feature in the programme. It costs no pages and
gives a reader somewhere to go when the ink, the phone or the network fails.

## 5. Optional: the wonder image (plate)

A plate is one square picture per wonder, in the same format on every entry. The
term is borrowed from illustrated reference books, where a plate is a
standard-format page of pictures rather than a diagram set in the text. For 067 it
might be the complex exponential's spiral; for 037, a triangle with its incircle;
for 187, the bifurcation tree.

The full case is in [`destinations/05-plates.md`](destinations/05-plates.md). For
the print decision, only three numbers matter:

| Size | Share of a page | Pages added across 256 | Verdict |
|--:|--:|--:|:--|
| 25 mm | 13% | ~33 | A mark beside the title |
| 35 mm | 18% | ~47 | A vignette at the entry opening |
| 45 mm | 23% | ~60 | A portrait-sized plate |
| 100 mm | 52% | ~133 | A different book |

A plate is one ink, square, captioned, and generated by a rule belonging to the
mathematics. It is not required by the QR programme, and the book is coherent
without it.

## 6. Optional: the chronology appendix

Four to six pages, sorted by date, one row per entry:

```
1748  067  Euler's identity            Euler, Berlin              A
1714   —   (independent: Cotes)        Cotes, Cambridge           A
```

Columns: date, ID, title, person and place, status letter (A attested, C
attributed, T traditional, D disputed, U unknown). The format and the dating
rules are in [`history/01-chronology.md`](history/01-chronology.md).

The appendix depends on the date audit, not on the site. It can ship in an edition
with no codes at all.

## 7. Optional: lineage strips and date lines

| Form | Cost | What it gives |
|:--|--:|:--|
| Date line under each title (`1748 · Berlin`) | 0 pages | The date on every page, 256 times |
| Part-opener lineage strip (16 × half page) | ~8 pages | The people of a part, in order |
| Per-entry before/after panel | ~64 pages | The full argument, at a cost that changes the book |

Recommendation: the date line only if the audit is complete; the part-opener
strips as the printed form; the panels online only.

## 8. Page-cost summary

| Change | Pages added | Depends on | Can be declined? |
|:--|--:|:--|:--|
| QR block (per entry) | ~12–16 (estimate) | Base and pages | No, if codes ship |
| How-to-read note | 1 | Nothing | No, if codes ship |
| Colophon note | 0 | Nothing | No |
| Plate, 35 mm | ~47 | Visual system | Yes |
| Chronology appendix | 4–6 | Date audit | Yes |
| Date line | 0 | Date audit | Yes |
| Lineage strips | ~8 | Lineage audit | Yes |
| Full lineage panels | ~64 | Lineage audit | Yes |

The "pages added" figures for the QR block and plates are estimates, not
measurements; only a typeset proof settles them.

## 9. Design tokens the change needs

| Token | Where it is used | New or existing |
|:--|:--|:--|
| Small-caps label | QR label, part labels | Existing (`smallcaps-label`) |
| Hairline | Rule above the block | Existing (`hairline`) |
| Caption colour | Label and URL | Existing palette accent |
| Figure caption style | Plate captions | May need a variant |
| 20 mm block grid | QR placement | New |
| Alt-text convention | Code and plate | Existing accessibility rules |

The design work is small but not zero: one component, two type sizes, one rule,
and a caption variant. `design/DESIGN.md` should record them before the first
proof.

## 10. Pre-press checklist

1. The code decodes from the 300 dpi proof to the exact URL.
2. The quiet zone is clear of type and rules on all four sides.
3. The block is at least 10 mm from trim and not in the gutter.
4. The URL is printed and legible at 8 pt.
5. The label is consistent across all entries.
6. Black only; no tint, no reverse, no logo.
7. Alt text exists in the source for HTML and EPUB.
8. A scan test on paper passes at 95% first attempt (see `qr/02` §6).
9. The colophon address is live.
10. The "How to read this book" note matches the scheme actually printed.

## 11. What does not change

- The entry body, its ten sections and its voice.
- The canonical expression and its display.
- The sixteen parts and their order.
- The typographic system, the page size and the margins.
- The bibliography, the glossary and the existing front matter.

The QR programme adds a block and a note. It does not redesign the book.

## 12. Decisions

1. Does the block read `TRY IT` or `GO DEEPER`?
2. Per entry, per part, or front matter only?
3. Does the digital PDF carry the code as well as the link? (Recommendation: yes.)
4. Which optional changes are in the first edition: plate, appendix, date line,
   lineage strips?
5. Who signs off the component in `design/`, and when does it enter the proof?
