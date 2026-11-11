All # What others built, and what to take

**Status:** survey  
**Prepared:** 11 November 2026  
**Related:** [`README.md`](README.md) · [`02-custom-applications.md`](02-custom-applications.md) ·
[`05-plates.md`](05-plates.md)

## 1. The precedents

| Work | What it is | Take | Avoid |
|:--|:--|:--|:--|
| **Immersive Linear Algebra** (Ström, Åström, Akenine-Möller) | A linear algebra book with fully interactive figures, published online with an ISBN | Figures that are arguments, not decoration | Web-only: no accessible fallback, no print edition of the interaction |
| **Interactive Linear Algebra** (Margalit & Rabinoff, Georgia Tech) | A free online textbook with interactive demos, also a PDF | One source, two outputs; free access | Demos that assume a mouse |
| **Seeing Theory** (Daniel Kunin, Brown) | A visual introduction to probability and statistics | Icon arrays and simulations for intuition — the model for the Bayes app | A whole site of demos with no narrative thread |
| **Explorable Explanations** (Bret Victor; Nicky Case and others) | Essays that are played rather than read | The discipline: "use interactivity only when interactivity works best" | Interactivity as a house style |
| **Mathigon** | Interactive courses and Polypad manipulatives | Built-in audio narration; accessibility as a feature | The breadth: a platform, not a companion |
| **PreTeXt** | A semantic authoring system for textbooks, output to HTML, PDF, EPUB, Braille | Structure generates accessible output and permalinks | Its markup cost, if the corpus already has a pipeline |
| **Runestone Academy** | Interactive textbooks with runnable code | Embedding executable examples where they teach | Platform lock-in |
| **Pickover, *The Math Book*** | 250 milestones, one page and one image each, in date order | The closest format: one image per wonder; chronology as an axis | Dates asserted without visible support; chronology as the only order |
| **Needham, *Visual Complex Analysis*** | A complex analysis textbook whose figures carry proofs | A figure can be the argument | Figures that need the book’s typography to work |
| **OEIS plots** | Sequence visualisations generated from the data | Data-driven plates; a stable identifier behind each | Plots with no caption or scale |
| **Manim / 3Blue1Brown** | Programmatic mathematical animation | Stills from animations make good plates; motion only where motion explains | Animation as the default |
| **Stroud, *Engineering Mathematics* and its online companion** | A classic textbook with a companion site | The authority of a long-lived text | The link rot: users report the companion’s links failing, which is the cautionary tale for any companion |
| **Mipro 2018 QR textbook study** (Hebrang Grgić et al.) | A printed textbook enriched with QR codes, a quiz app and social accounts | QR plus a curated app, tested with students before print | The assumption that a code is the feature; the app and the curation are |
| **OpenStax** | Free, peer-reviewed textbooks, web and PDF | Consistent free access; clean separation of book and site | Nothing immediately; it is a model of restraint |

## 2. Eight lessons

1. **A figure can be an argument.** Needham’s best figures are the proof. A plate
   that only illustrates is a decoration; a plate that shows *why* is the target.
2. **One source, many outputs.** PreTeXt and Interactive Linear Algebra both prove
   that the same content can be HTML, PDF and print without duplication. This
   repository already has that structure; the digital tracks must not break it.
3. **Interactivity must earn itself.** The explorable-explanations movement is
   explicit about this. If a static image carries the idea, build the image.
4. **Companions rot.** The Stroud companion is the warning: links fail, platforms
   change, and the book cannot be reprinted to fix them. Own the hub; keep the
   destinations thin and replaceable.
5. **Accessibility from the start.** PreTeXt generates Braille and accessible HTML
   because its source is structured. Retrofitting accessibility to 256 apps is not
   a plan.
6. **One image per entry is a design problem, not an art problem.** Pickover’s book
   works because the images share a format. 250 beautiful unrelated images would
   not.
7. **A code is not the feature.** The Mipro study found students ready for QR
   enrichment; the value came from the curated app behind it. A code that opens a
   thin page teaches the reader to stop scanning.
8. **Stills beat animations for print.** Manim renders can become plates; a video
   cannot become a page.

## 3. What the exemplars suggest for this book

| This book’s asset | The precedent | The move |
|:--|:--|:--|
| 256 entries, each with a formula | Pickover, one image per milestone | A plate per wonder, in a single visual system |
| A generated site from one catalogue | PreTeXt, Interactive Linear Algebra | Generate the pages; never hand-edit them |
| A printer’s PDF with real typography | Needham, Immersive Math | The print stays primary; the screen is the companion |
| Computable expressions | Seeing Theory, Mathigon | A small set of apps, not one per entry |
| A history of ideas | Pickover’s chronology, MacTutor | A dated appendix and lineage panels |
| Professionally curious readers | Stroud, OpenStax | Lenses written for the reader’s own field, reviewed by a practitioner |

## 4. The anti-patterns

- **The link farm.** Twelve links at the end of an entry, none chosen.
- **The orphan demo.** A beautiful app that no entry links to and no one maintains.
- **The web-only book.** Interaction with no print fallback; the book stops being
  a book.
- **The platform.** A login, a course, a community — a different product.
- **The portrait gallery.** Faces without sources, dates without basis.
- **The animation.** Motion that illustrates nothing a still would not.
- **The AI answer.** A chat transcript standing in for a source.

## 5. What to copy first

If only three things are copied from the exemplars:

1. **Pickover’s format** — one plate, one page, one idea — applied with a stricter
   date discipline than the original.
2. **PreTeXt’s principle** — structured source, accessible outputs, permalinks.
   The repository already has the structure; the site should inherit it.
3. **Seeing Theory’s icon array** — the single most useful explanation of a
   counter-intuitive probability result, and the model for the Bayes app.

## 6. Decisions

1. Which precedent is the primary model for the site: Pickover (one image per
   entry) or Immersive Math (interaction in the text)?
2. Does the book adopt a plate for every entry, or only for the parts where a
   visual argument exists?
3. Is a video ever a first-class output, or always a secondary one?
4. Do we imitate PreTeXt’s accessibility discipline without adopting its markup?
5. Which single app is built first as a proof of the whole approach?
