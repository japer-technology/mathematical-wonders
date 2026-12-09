// Design system for the printed and digital book.
//
// Contents are intellectual; presentation lives here. Changing this file
// restyles every page of the book without touching a single sentence of
// mathematics. Version: 1.0.0 (see design/DESIGN.md for the specification).

#let version = "1.0.0"

#import "qr.typ": qr-code

// ---------------------------------------------------------------------------
// Palette: warm ink on paper, one accent, no gradients.
// ---------------------------------------------------------------------------
#let palette = (
  ink: rgb("#171512"),
  paper: rgb("#ffffff"),
  accent: rgb("#7c1f24"),   // oxblood
  muted: rgb("#6d665d"),
  hairline: rgb("#cfc8bd"),
  tint: rgb("#f6f3ee"),
)

#let fonts = (
  serif: "Libertinus Serif",
  mono: "DejaVu Sans Mono",
)

// ---------------------------------------------------------------------------
// Typographic primitives
// ---------------------------------------------------------------------------
#let smallcaps-label(body, size: 7.5pt, fill: palette.accent, tracking: 0.22em) = text(
  size: size, fill: fill, tracking: tracking, weight: "medium",
)[#upper(body)]

#let hairline(width: 100%, color: palette.hairline, weight: 0.4pt) = line(
  length: width, stroke: (paint: color, thickness: weight),
)
#let plain(content) = {
  let kind = repr(content.func())
  if kind == "text" { content.text }
  else if kind == "sequence" { content.children.map(plain).join() }
  else if kind == "space" { " " }
  else if kind == "linebreak" { " " }
  else if kind == "smartquote" {
    // Typst parses "’" into a smartquote element; without this branch the
    // apostrophe would vanish from headings ("Ceva's" -> "Cevas").
    if content.at("double", default: false) { "”" } else { "’" }
  }
  else { "" }
}


// ---------------------------------------------------------------------------
// The book
// ---------------------------------------------------------------------------
#let book(meta, content) = {
  let paper-size = meta.at("paper", default: (width: 156mm, height: 234mm))
  let margins = meta.at("margin", default: (
    inside: 21mm, outside: 16mm, top: 19mm, bottom: 21mm,
  ))
  let base-size = meta.at("font-size", default: 10pt)
  let leading = meta.at("leading", default: 0.62em)
  let book-title = meta.at("title", default: "")
  let short-title = meta.at("short-title", default: book-title)
  let subtitle = meta.at("subtitle", default: "")
  let author = meta.at("author", default: "")
  let edition = meta.at("edition", default: "")
  let year = meta.at("year", default: "")
  let rights = meta.at("rights", default: "")
  let status_note = meta.at("status-note", default: "")
  let isbn = meta.at("isbn", default: "")
  let publisher = meta.at("publisher", default: "")
  let lang = meta.at("language", default: "en")

  set document(
    title: book-title,
    author: author,
    keywords: meta.at("keywords", default: ()),
    description: meta.at("description", default: ""),
    // Fixed, not the compile time: the archival PDF/A profile requires a date,
    // and a deterministic build requires it not to move.
    date: datetime(year: int(meta.at("year", default: 2026)), month: 1, day: 1),
  )

  set page(
    width: paper-size.width,
    height: paper-size.height,
    margin: margins,
    numbering: "1",
    fill: palette.paper,
    header: context {
      let page-no = here().page()
      if page-no <= 3 { return }
      let heads = query(heading.where(level: 1))
      let current = none
      for head in heads {
        if head.location().page() <= page-no { current = head.body }
      }
      if current == none { return }
      set text(size: 7.2pt, fill: palette.muted, tracking: 0.16em)
      if calc.odd(page-no) {
        align(right, upper(current))
      } else {
        align(left, upper(short-title))
      }
    },
    footer: context {
      let page-no = counter(page).get().first()
      if page-no <= 3 { return }
      set text(size: 8.2pt, fill: palette.muted)
      if calc.odd(page-no) {
        align(right, numbering("1", page-no))
      } else {
        align(left, numbering("1", page-no))
      }
    },
  )

  set text(
    font: (fonts.serif,),
    size: base-size,
    fill: palette.ink,
    lang: lang,
    hyphenate: true,
    ligatures: true,
    number-type: "lining",
  )
  set par(
    justify: true,
    leading: leading,
    spacing: 0.95em,
    first-line-indent: (amount: 1.1em, all: false),
  )
  set par(hanging-indent: 0em)
  set heading(numbering: none)
  set smartquote(enabled: true)
  set block(breakable: true)

  show footnote.entry: set text(size: 8.2pt)

  // --- Part openers --------------------------------------------------------
  show heading.where(level: 1): it => {
    let body-text = plain(it.body)
    let split = body-text.split(". ")
    let label = if split.len() > 1 { split.first() } else { "" }
    let title = if split.len() > 1 { split.slice(1).join(". ") } else { body-text }
    pagebreak(weak: true)
    v(30mm, weak: true)
    block(breakable: false, above: 0em, below: 1.4em)[
      #set text(hyphenate: false)
      #if label != "" {
        block(smallcaps-label[Part #label])
        block(above: 0.7em)[
          #text(size: 26pt, weight: "regular", tracking: -0.012em)[#title]
        ]
      } else {
        block[#text(size: 26pt, weight: "regular")[#title]]
      }
      #block(above: 1.2em)[#hairline(width: 26mm, color: palette.accent, weight: 0.9pt)]
      #if label != "" {
        // The part's wreath: its sixteen marks on a ring, at 52 % of the text
        // width, exactly as docs/09-image-system.md specifies.  The same
        // drawing opens the part in the HTML, EPUB and Word editions.
        align(center, block(above: 3.2em, below: 2em)[
          #image("/design/emblems/part-" + label + ".svg",
                 width: (paper-size.width - margins.inside - margins.outside) * 0.52)
        ])
      }
    ]
  }

  // --- Wonder headings -----------------------------------------------------
  // Every wonder begins a new page.  The break is weak, so an entry that
  // already sits at the top of a page (the first after a part opener) does not
  // leave a blank page behind it.
  // A wonder opens with its number, its title and, beside them on the outer
  // edge, its code. The grid is what keeps a long title from colliding with the
  // mark: the words wrap in their own column, and every entry carries the code
  // in the same optical position. On a verso page the mark comes first and the
  // words follow, so the code stays on the outside of the spread.
  show heading.where(level: 2): it => {
    let body-text = plain(it.body)
    let split = body-text.split(". ")
    let number = if split.len() > 1 { split.first() } else { "" }
    let title = if split.len() > 1 { split.slice(1).join(". ") } else { body-text }
    let words = {
      if number != "" {
        block(smallcaps-label(number, size: 8pt, tracking: 0.14em))
        block(above: 0.22em)[
          #text(size: 15.5pt, weight: "regular", tracking: -0.005em)[#title]
        ]
      } else {
        block[#text(size: 15.5pt, weight: "regular")[#title]]
      }
    }
    pagebreak(weak: true)
    block(above: 0em, below: 0.6em, breakable: false, sticky: true)[
      #context {
        if number != "" and calc.odd(here().page()) {
          grid(
            columns: (1fr, auto),
            column-gutter: 5mm,
            align: (left + horizon, right + top),
            words,
            qr-code(number),
          )
        } else if number != "" {
          grid(
            columns: (auto, 1fr),
            column-gutter: 5mm,
            align: (left + top, left + horizon),
            qr-code(number),
            words,
          )
        } else {
          words
        }
      }
      #block(above: 0.55em)[#hairline(width: 100%, weight: 0.4pt)]
    ]
  }

  // --- Authored sections inside a wonder -----------------------------------
  show heading.where(level: 3): it => block(
    above: 1.5em, below: 0.45em, breakable: false,
  )[
    #text(size: 8pt, tracking: 0.2em, fill: palette.accent)[#upper(plain(it.body))]
  ]

  // --- Equations and pulled propositions -----------------------------------
  show math.equation.where(block: true): it => block(
    above: 1.15em, below: 1.15em, inset: (x: 0pt, y: 0.35em), sticky: true,
  )[
    #set align(center)
    #text(size: 1.06em, fill: palette.ink, it)
  ]

  // A verbal proposition, set off by a rule in the accent colour. The height
  // must come from the content: a percentage height here previously inflated
  // the block to a whole page and pushed the following entries off it.
  show quote.where(block: true): it => block(
    above: 1.0em,
    below: 1.1em,
    width: 100%,
    stroke: (left: 1.4pt + palette.accent),
    inset: (left: 1.2em, top: 0.15em, bottom: 0.15em),
  )[
    #set text(style: "italic")
    #it.body
  ]

  // --- Lists ---------------------------------------------------------------
  set list(marker: [–], indent: 1.4em)
  show list: set text(size: base-size)

  // --- Tables --------------------------------------------------------------
  show table: set text(size: 0.92em)
  show table.cell.where(y: 0): set text(weight: "semibold")

  // --- Title page ----------------------------------------------------------
  // One spacer above the title block and one below it, then a fixed foot.  The
  // earlier version nested a second `1fr` inside the centred block, which pushed
  // the author into the lower third and left a dead quarter-page beneath.
  page(numbering: none, header: none, footer: none)[
    #v(1fr)
    #align(center)[
      #text(size: 8.5pt, tracking: 0.34em, fill: palette.muted)[MATHEMATICS]
      #v(16mm)
      #text(size: 27pt, weight: "regular", tracking: -0.012em)[#book-title]
      #v(9mm)
      #hairline(width: 34mm, color: palette.accent, weight: 1pt)
      #v(9mm)
      #block(width: 104mm)[
        #set par(justify: false)
        #set text(hyphenate: false)
        #text(size: 11.5pt, style: "italic", fill: palette.muted)[#subtitle]
      ]
    ]
    #v(1fr)
    #align(center)[
      #text(size: 13pt, tracking: 0.06em)[#author]
      #v(4mm)
      #text(size: 8.5pt, fill: palette.muted)[#edition]
    ]
    #v(22mm)
  ]

  // --- Colophon ------------------------------------------------------------
  page(numbering: none, header: none, footer: none)[
    #v(1fr)
    #block(inset: (x: 0pt), width: 100%)[
      // The imprint is a block, not running prose: no first-line indent, no
      // justification, tighter leading.
      #set par(first-line-indent: 0pt, leading: 0.72em, justify: false, spacing: 0.7em)
      #text(size: 8.2pt, fill: palette.muted)[
        #book-title \
        #edition, #year \
        © #year #author. #rights
        #if status_note != "" [\ #status_note ]

        #if publisher != "" [Published by #publisher. \ ]
        #if isbn != "" [ISBN #isbn \ ]
        Typeset with typst. Set in Libertinus Serif with New Computer Modern Math.
      ]
    ]
    #v(6mm)
  ]

  // --- Contents ------------------------------------------------------------
  page(numbering: none, header: none, footer: none)[
    #v(6mm)
    #smallcaps-label[Contents]
    #v(6mm)
    #outline(title: none, indent: auto, depth: 2)
  ]

  content
}
