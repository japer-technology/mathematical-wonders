# 03 · Publishing readiness

What each output is, what has actually been verified, and what has not. The rule
governing this document: **no file is described as meeting a standard unless
something has checked it.**

## 1. Outputs and their real status

| Output | Path | Status |
|:--|:--|:--|
| Print PDF (156 × 234 mm) | `build/pdf/256-mathematical-wonders-print.pdf` | Built and inspected page by page. Not PDF/X. |
| Digital PDF (A5) | `build/pdf/256-mathematical-wonders-digital.pdf` | Built; hyperlinked, bookmarked, searchable text. |
| Archival PDF | `build/pdf/256-mathematical-wonders-digital-a-2b.pdf` | **PDF/A-2b, enforced by the typesetter at write time**; XMP declares `pdfaid:part = 2`. Not independently verified with veraPDF. |
| Word | `build/docx/256-mathematical-wonders.docx` | Real Word styles, native OMML equations (15,962 expressions, 776 of them display equations), and 272 drawings — 256 wonder marks and 16 part emblems — rasterised to PNG and placed under their formula or heading. |
| EPUB 3 | `build/epub/256-mathematical-wonders.epub` | Mimetype/OPF/NAV checked structurally; MathML present. EPUBCheck 5.2.1 reports 0 fatals, 0 errors, 0 warnings (see §4). |
| HTML site | `build/html/index.html` + `catalogue.html` | Script-free mathematics, 256 stable anchors, client-side search. |
| Plain text | `build/text/256-mathematical-wonders.txt` | Portable notation, no engine needed. |
| Posters | `build/posters/<fmt>/<size>/NNN-slug.<fmt>` | A4/A3/A2 PDF + SVG, square PDF/SVG, 300 ppi PNG, plus `tshirt` and `tshirt-white` chest prints (black or white ink on transparent ground), grouped by file type and then size so no folder holds more than one file per wonder. Every poster carries the wonder's expression, summary, symbol glossary, declared connections and hidden connection. |
| Covers | `build/epub/cover.png`, `build/pdf/cover-print.pdf` | Ebook artwork 1600 × 2560; print wrap computed from the real page count. |

## 2. PDF

**Produced:** PDF 1.7 for the working files; PDF/A-2b when `--pdf-standard a-2b`
is passed (the default for the archival copy). Typst validates conformance as it
writes, so a successful build *is* the check; the XMP metadata is also asserted by
the validator.

**Not produced: PDF/X-1a or PDF/X-4.** Typst has no PDF/X mode, and no crop-mark
or CMYK-output-intent workflow. If a printer requires PDF/X, the options in order
of preference are:

1. Ask whether PDF/A-2b with an embedded ICC output intent is acceptable. Many
   short-run printers accept a high-resolution RGB PDF and convert themselves.
2. Convert once with Ghostscript using the printer's ICC profile and their
   specified PDF/X preset, then validate with their preflight tool.
3. Add a LaTeX backend beside the Typst one (`pandoc --pdf-engine=lualatex` with
   a `pdfx`-aware template). The content does not change; only `design/` gains a
   second implementation.

**Never claimed:** bleed correctness for the interior (the interior has no
bleed — it is text on paper, and the margins are set for that), colour
conversion, or ink-limit compliance.

## 3. Word (DOCX)

- Headings, quotes, body text and tables are drawn from `templates/reference.docx`,
  so an editor can restyle the entire book from the Word style pane.
- Mathematics is converted by Pandoc into native Word equations (OMML), which are
  editable and reflow correctly. 15,962 OMML expressions are present in the built
  file, of which 776 are display equations, verified by reading
  `word/document.xml`.
- Every drawing is rasterised by resvg at 600 px (marks) and 900 px (emblems),
  cached in `build/docx/img/`, and inserted by python-docx: a wonder's plate
  under its equation with the authored caption beneath, a part's emblem under
  its heading. Word cannot take SVG through python-docx, so the PNGs are the
  deliverable rather than a fallback.
- **What does not round-trip faithfully:** equation *spacing* (Word's layout
  engine differs from Typst's), display-equation centring inside narrow columns,
  and the accent-ruled proposition block, which becomes an indented italic quote.
  Typography is approximate; text and mathematics are exact.
- Page size and margins in the reference document match the print profile, so
  Word page breaks are close to, but not identical with, the PDF.

## 4. EPUB 3

- One XHTML document per part (`--split-level=1`), navigation document, cover
  image, `templates/epub.css`.
- Mathematics is MathML, with the LaTeX source preserved in
  `<annotation encoding="application/x-tex">`. This is what makes the ebook
  accessible to a screen reader whose math support is MathML-based, and it keeps
  the mathematics machine-readable for later conversion.
- Structural checks in `make validate`: mimetype is the first entry and stored
  uncompressed with the correct value; an OPF package document exists; a NAV
  document exists; more than 100 MathML expressions survive.
- **EPUBCheck: run and passing.** EPUBCheck 5.2.1 (Temurin JRE 17) reports
  0 fatals, 0 errors, 0 warnings on the built EPUB. The check surfaced and
  closed three defects in the builder: the `svg` property is now declared on
  the manifest items of every XHTML document that carries inline marks or
  emblems (OPF-014), the empty `dc:publisher` element is omitted until a
  publisher is chosen (RSC-005), and the package version stays 3.0 (the `svg`
  property is an item property there, not a spine property). To re-run:

  ```bash
  # any machine with Java
  java -jar epubcheck-5.2.1/epubcheck.jar build/epub/256-mathematical-wonders.epub
  ```

  The builder (`tools/wonders/build.py`, `_decorate_epub`) applies the OPF
  corrections itself, so a fresh `make epub` produces a passing file.

## 5. Accessibility

**What is in place**

- Every equation has a spoken description in `accessibility.spoken`, drafted
  mechanically at import and hand-written for the exemplars.
- HTML and EPUB carry real MathML with TeX annotations and semantic headings;
  the web edition has a theme toggle, a skip link and 44 px focus targets.
- Tables have header cells; links say where they go.
- The digital PDF has bookmarks, a linked table of contents and selectable,
  searchable text.

**What is not in place, and why**

- **PDF/UA-1 is not achieved.** Typst refuses to tag the document until *every*
  equation — including inline $x$ and $n$ — has alternative text. Generating
  alt text for single symbols would produce noise, not accessibility, so the
  attempt is documented rather than faked. The command that demonstrates this:

  ```bash
  typst compile --root . --pdf-standard ua-1 build/typst/*-digital.typ /tmp/ua.pdf
  # error: PDF/UA-1 error: missing alt text at + $0$ is a natural number.
  ```

- **No screen-reader testing has been done.** `accessibility.status: auto` means
  a machine wrote the description; nobody has listened to it yet.
- The plain-text edition is the fallback that is unambiguously accessible.

## 6. Print-on-demand profiles

Two profiles in `book.yaml`:

| Profile | Trim | Margins (in/out/top/bottom) |
|:--|:--|:--|
| `print` | 156 × 234 mm (6.14" × 9.21") | 22 / 18 / 20 / 22 mm |
| `digital` | A5 (148 × 210 mm) | 18 / 18 / 18 / 20 mm |

156 × 234 mm is a standard trade size accepted by both Amazon KDP and
IngramSpark, and the inside margin exceeds the minimum those services publish for
books of this length. Verify against the current templates before uploading; the
numbers move.

**Cover wrap** (`build/pdf/cover-print.pdf`): back + spine + front, 3 mm bleed,
spine width computed as

```
spine_mm ≈ pages × 0.0572    (60# white offset stock)
```

For the current 871-page interior that gives 49.82 mm. Cream stock is thicker
(≈ 0.0635 mm/page); if the book prints on cream, change the constant. The
calculation is written to `build/pdf/cover-print.txt` beside the file, and the
barcode area is left clear as printers require. **Not validated against any
printer's template.**

## 7. ISBN, copyright, licensing

- **No ISBN is assigned or invented.** `book.yaml` has `isbn: ""`; the colophon
  omits the line entirely when it is empty. When an ISBN exists, put it there and
  it will appear in the colophon, the EPUB package and the print cover.
- **Copyright line** reads "© 2026 Eric Mourant +AI. CC BY-NC-ND 4.0." — an
  assertion of authorship, not a registration. Change it in `book.yaml` if a
  publisher or a licence takes precedence.
- **Licences, decided.** The publishing system (`tools/`, `tests/`, `wonders.py`,
  `Makefile`, `pyproject.toml`, `.github/`, `catalogue/schema/`) is MIT. The
  book — `content/`, `design/`, `templates/`, `research/`, `archive/`, `docs/`,
  `book.yaml` and everything under `build/` — is CC BY-NC-ND 4.0: share it with
  attribution, do not use it commercially, do not adapt it (no translations
  without permission). The full texts are `LICENSE` and
  `LICENSE-CC-BY-NC-ND-4.0.txt`. A `status_note` in `book.yaml` marks this
  edition a review draft in the colophon.
- **Fonts**: Libertinus Serif (SIL Open Font License 1.1), New Computer Modern
  Math (GUST Font License), DejaVu Sans Mono (Bitstream Vera derivative,
  permissive). All
  permit embedding; the PDFs subset and embed them. Any replacement font must
  carry a licence that permits embedding.
- **Images**: no third-party images. Every mark and emblem is generated from the
  vector sources in `design/`, so the repository carries no image whose licence
  needs clearing. Any future figure must record its licence beside it.

## 8. Metadata

`book.yaml` is the single source for title, subtitle, short title, author,
edition, year, language (`en-AU`), publisher (deliberately empty), rights,
keywords, subject and description. It feeds:

- the PDF document title/author/lang (via `set document`),
- DOCX core properties (via Pandoc),
- the EPUB package document,
- HTML `<title>`, `<meta name="description">` and `<meta name="keywords">`,
- both covers.

## 9. Translation readiness

The content model supports translation; the tooling does not translate.

- Entries are UTF-8 Markdown with structured front matter, so a translated body
  can sit beside the original without touching metadata.
- `language` in `book.yaml` drives hyphenation and the PDF language tag.
- Interface strings in `templates/html.html` and `templates/catalogue.html` are
  English literals and would need extracting into a locale file before a
  translated *site* is published. The book itself has no such strings.

## 10. Preservation

- Original files: `archive/original-import/`, byte-identical, with SHA-256 in
  `catalogue/export/migration-report.json`.
- Source of record: `content/entries/*.md`, plain text, in Git.
- Machine-readable: `catalogue/export/catalogue.json` (metadata) and
  `build/machine/catalogue-full.json` (with bodies).
- Human-readable fallback: the plain-text edition, which needs no software to
  read and no engine to produce.

## 11. Distribution checklist

Before submitting anywhere:

1. `make all` — rebuild everything from source.
2. `make validate` — zero errors.
3. Run `epubcheck` on a machine with Java (currently passing clean — §4).
4. Run veraPDF on the PDF/A file if archival deposit matters.
5. Open the DOCX in Word and confirm the equations are editable and the headings
   appear in the navigation pane.
6. Proof the print PDF at 100% on paper, checking running heads, folios and
   equation spacing.
7. Fill in ISBN, publisher and licence in `book.yaml`; confirm `base_url` and
   `app_url` resolve; rebuild and regenerate the QR codes after any address
   change.
8. Recompute the cover against the printer's current template.

## 12. Hosting and addresses

- **Where the book lives:** `https://ericmourant.xyz/mw` — the base address
  for canonical URLs and sitemap entries, chosen for ten-year ownership
  (`docs/brainstorm/plan.md`). The single-file edition is `mw.html` under the
  same prefix; every printed QR code addresses
  `https://ericmourant.xyz/mw/mw.html?w=NNN`.
- **Decision recorded 2026-12-04:** `book.yaml` had been pointed at
  `https://japer.tools` by a December commit; that domain is unregistered (an
  RDAP query returned no record), so the documented address was restored. If
  a dedicated domain is wanted later, register it and change `base_url` and
  `app_url` in `book.yaml` — one field each — then rebuild the web site, the
  QR codes and the citation export.
- **Decision recorded 2026-12-04 (later the same day):** the author
  registered `japer.tools` and deployed the site at `www.japer.tools` (the
  apex has no usable record and does not resolve; the single-file edition
  serves at `https://www.japer.tools/mw.html`). `app_url` therefore carries
  the `www` form, and every printed QR code addresses
  `https://www.japer.tools/mw.html?w=NNN`. `base_url` stays
  `https://ericmourant.xyz/mw` until a decision moves the canonical address.
- **Deployment is pending.** The domain resolves and is owned; the built site
  (`build/html/`, including `mw.html`) is uploaded as a release step on the
  author's own infrastructure, not as part of `make all`.
- **Decision recorded 2026-12-04 (evening):** the Cloudflare Pages deploy
  workflow (`.github/workflows/deploy.yml`) was deleted. Deployment is a
  manual upload of `build/html/` to the author's infrastructure; the
  workflow's wrangler steps described a Cloudflare project that is not the
  deployment path. Nothing in `make all` depended on it.
