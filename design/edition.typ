// The art editions: one engine, every trim.
//
// A page either holds one wonder as a plate, or two as cards. What a page
// carries is decided by its area, not by its name: the smaller the page, the
// less it says and the smaller — or absent — its mark. The typographic sizes,
// margins and page count are solved in tools/wonders/edition.py and arrive in
// `spec`; this file only places them.
//
// Nothing here is authored per edition. Change a dimension in book.yaml and
// everything below re-solves.

#import "theme.typ": palette
#import "qr.typ": qr-code, qr-book

#let ink = palette.ink
#let muted = palette.muted
#let accent = palette.accent
#let hair = palette.hairline
#let ghost = rgb("#efe9df")

// A formula, or the author's proposition when the entry has no display, sized
// to the plate and then fitted: a long display is scaled to the measure rather
// than allowed to run into the margin, and a tall one — a binomial, a nested
// fraction — is scaled to a height budget so it cannot swallow the page.
#let hero(d, size, maxw, maxh: none) = context {
  let budget = if maxh == none { size * 2.2 } else { maxh }
  let inner = if d.math != "" {
    eval("$" + d.math + "$", mode: "markup")
  } else {
    text(size: size * 0.6, style: "italic")[#d.display]
  }
  let c = text(size: size)[#inner]
  let m = measure(c)
  let k = calc.min(1.0, maxw / m.width, budget / m.height)
  if k < 1.0 {
    scale(x: k * 100%, y: k * 100%, reflow: true,
          origin: top + center, c)
  } else {
    c
  }
}

// A pre-split prose line: text runs and converted maths, in order.
#let parts(list, size, fill: ink) = {
  for p in list {
    if p.at("m", default: "") != "" {
      text(size: size, fill: fill)[#eval("$" + p.m + "$", mode: "markup")]
    } else {
      text(size: size, fill: fill)[#p.t]
    }
  }
}

// Two wonders to a page: number, title, formula, connection.
#let card(d, s) = {
  text(size: s.kicker * 1pt, tracking: 0.2em, fill: accent)[#upper(d.id)#h(2.5mm)#upper[part #d.part]]
  v(1.4mm)
  text(size: s.title * 1pt)[#d.title]
  v(2.2mm)
  align(center)[#hero(d, s.formula * 1pt, s.maxw * 1mm)]
  v(2.2mm)
  text(size: s.body * 0.86 * 1pt, style: "italic", fill: muted)[
    #parts(d.connectionParts, s.body * 0.86 * 1pt, fill: muted)
  ]
}

// One wonder to a page: a plate. The fields are the ladder — a small page gets
// number, title, formula and connection; a large one adds the date, the
// summary, the symbols, and a mark.
#let plate(d, s, plan: (:)) = {
  // The plan, when there is one, decides what this wonder carries on this trim.
  // Without it the plate falls back to the tier ladder below.
  let planned = plan.len() > 0
  let wants(k) = if planned {
    plan.items.contains(k)
  } else if k == "summary" {
    s.show_summary
  } else if k == "symbols" {
    s.show_symbols
  } else {
    false
  }
  place(top + right, dx: -(s.mout + 1) * 1mm, dy: 1mm,
    text(size: s.ghost * 1mm, weight: "bold", tracking: -0.045em, fill: ghost)[#d.id])

  text(size: s.kicker * 1pt, tracking: 0.22em, fill: muted)[#upper(d.discipline)]
  h(3mm)
  text(size: s.kicker * 1pt, tracking: 0.2em, fill: accent)[#upper[part #d.part]]
  if s.show_date and d.date != "" {
    h(3mm)
    text(size: s.kicker * 1pt, tracking: 0.18em, fill: muted)[#d.date]
  }

  v(1fr)

  align(center)[#hero(d, s.formula * 1pt, s.maxw * 1mm)]
  v(2.5mm)
  align(center)[#line(length: s.rule * 1mm, stroke: 0.9pt + accent)]

  v(1fr)

  block[#text(size: s.title * 1pt)[#d.title]]
  v(2.4mm)
  block(stroke: (left: 1pt + accent), inset: (left: 3.5mm, top: 0.5mm, bottom: 0.5mm))[
    #parts(d.connectionParts, s.body * 1.05 * 1pt)
  ]

  if wants("summary") [
    #v(4mm)
    #block(width: 92%)[
      #set par(leading: 0.62 * s.body * 0.95 * 1pt)
      #parts(d.summaryParts, s.body * 0.95 * 1pt, fill: muted)
    ]
  ]

  if wants("symbols") and d.symbols.len() > 0 [
    #v(5mm)
    #text(size: s.kicker * 1pt, tracking: 0.2em, fill: muted)[SYMBOLS]
    #v(1.8mm)
    #block(width: 100%)[
      #set par(leading: 0.62 * s.body * 0.8 * 1pt)
      #grid(
        columns: (1fr, 1fr),
        column-gutter: s.body * 1.2 * 1pt,
        row-gutter: s.body * 0.55 * 1pt,
        ..d.symbols.map(item => text(size: s.body * 0.8 * 1pt)[
          #if item.at("m", default: "") != "" [
            #eval("$" + item.m + "$", mode: "markup")
          ] else [
            #item.s
          ]
          #h(0.5em)
          #text(fill: muted)[#item.d]
        ])
      )
    ]
  ]

  if s.code_mm > 0 and (not planned or plan.items.contains("code")) [
    #v(4mm)
    #align(right)[#qr-code(d.id, size: s.code_mm * 1mm)]
  ]

  if wants("connections") and d.connections.len() > 0 [
    #v(4mm)
    #text(size: s.kicker * 1pt, tracking: 0.2em, fill: muted)[CONNECTIONS]
    #v(1.8mm)
    #set par(leading: 0.62 * s.body * 0.85 * 1pt)
    #grid(
        columns: (auto, 1fr),
        column-gutter: s.body * 0.9 * 1pt,
        row-gutter: s.body * 0.4 * 1pt,
        ..d.connections.map(link => (
          text(size: s.body * 0.8 * 1pt)[#link.id],
          text(size: s.body * 0.8 * 1pt)[#link.title],
      )).flatten(),
    )
  ]

  // The mark, at the size the plan measured for it, with the caption it cannot
  // travel without. Drawn at 92% of the measured width: the plan is a
  // measurement, not the render, and the slack is what keeps a measured page
  // from spilling its caption on the last millimetre.
  if (wants("image")
      and plan.at("image_mm", default: 0) > 0
      and d.at("image", default: "") != "") [
    #v(4mm)
    #align(center)[#image(d.image, width: plan.image_mm * 0.92 * 1mm)]
    #if wants("caption") and d.at("caption", default: "") != "" [
      #v(2mm)
      #block(width: 92%)[
        #set par(leading: 0.62 * s.body * 0.95 * 1pt)
        #text(size: s.body * 0.8 * 1pt, style: "italic", fill: muted)[#d.caption]
      ]
    ]
  ]
}

// A chapter opens the part: numeral, title, rule and the part's own note.
// Everything scales from the solved body size, so the same opener serves a
// 60 mm miniature and a 500 mm folio.
#let opener(p, s) = {
  let b = s.body * 1pt
  v(b * 6)
  text(size: s.kicker * 1pt, tracking: 0.24em, fill: accent)[#upper[part #p.numeral]]
  v(b * 1.0)
  text(size: s.title * 1.3 * 1pt)[#p.title]
  v(b * 1.1)
  line(length: s.rule * 1.3 * 1mm, stroke: 1.1pt + accent)
  if p.intro != "" [
    #v(b * 1.5)
    #block(width: 88%)[
      #text(size: b * 0.95, fill: muted)[#p.intro]
    ]
  ]
  // The part's wreath: its own sixteen marks, in the order the part prints them.
  // A miniature has no room for it, and a square page has no height for it: the
  // wreath needs a chapter opening — a portrait trim tall enough to carry one.
  if p.at("emblem", default: "") != "" and s.h >= 190 and s.w / s.h <= 0.85 [
    #v(b * 2.2)
    #align(left)[#image(p.emblem, width: calc.min(s.maxw * 0.52, s.h * 0.26) * 1mm)]
  ]
}

#let edition(data, s) = {
  // Fixed, not the compile time: deterministic PDFs, and the date comes from
  // book.yaml through the edition data.
  set document(date: datetime(year: int(data.book.year), month: 1, day: 1))
  set page(
    width: s.w * 1mm,
    height: s.h * 1mm,
    margin: (inside: s.gutter * 1mm, outside: s.mout * 1mm,
             top: s.mtop * 1mm, bottom: s.mbot * 1mm),
    fill: white,
    numbering: "1",
    footer: context {
      let n = counter(page).get().first()
      if n <= 1 { return }
      set text(size: s.kicker * 1pt, fill: muted)
      if calc.odd(here().page()) { align(right, numbering("1", n)) }
      else { align(left, numbering("1", n)) }
    },
  )
  set text(font: "Libertinus Serif", size: s.body * 1pt, fill: ink, lang: "en")
  // Leading is set as a length, not in em: an em here resolves against the
  // page's default size, which leaves large type with almost no air.
  set par(justify: false, leading: 0.62 * s.body * 1pt)

  // Title page. One page, so the entries begin on page 2. A trim too small
  // for per-wonder codes carries one code for the whole book: the address of
  // the digital edition, set with its readable form at the foot.
  page(numbering: none)[
    #v(1fr)
    #text(size: s.title * 1.35 * 1pt)[#data.book.title]
    #v(3mm)
    #text(size: s.body * 1pt, fill: muted)[#s.label edition]
    #v(1fr)
    #if s.book_code_mm > 0 {
      grid(
        columns: (1fr, auto),
        align: (left + bottom, right + bottom),
        column-gutter: s.body * 1.2 * 1pt,
        [#text(size: s.body * 1pt)[#data.book.author]],
        [
          #align(right)[
            #text(size: s.kicker * 0.9 * 1pt, fill: muted)[#data.book.address_display]
            #v(1.4mm)
            #qr-book(size: s.book_code_mm * 1mm)
          ]
        ],
      )
    } else {
      text(size: s.body * 1pt)[#data.book.author]
    }
  ]

  // Chapter by chapter: every part opens with its own page, then its wonders.
  // A part is the unit a physical edition is bound in, so the same loop serves
  // one volume of 256 and a shelf of sixteen chapter books.
  let groups = data.parts.map(p => (
    part: p,
    entries: data.entries.filter(e => e.part == p.numeral),
  ))

  for group in groups {
    pagebreak()
    opener(group.part, s)
    if s.per == 1 {
      for d in group.entries {
        pagebreak()
        plate(d, s, plan: data.at("plans", default: (:))
          .at(s.name, default: (:))
          .at(d.id, default: (:)))
      }
    } else {
      for i in range(0, group.entries.len(), step: 2) {
        pagebreak()
        grid(
          rows: (1fr, auto, 1fr),
          align: (left + horizon, center + horizon, left + horizon),
          card(group.entries.at(i), s),
          line(length: 100%, stroke: 0.4pt + hair),
          if i + 1 < group.entries.len() { card(group.entries.at(i + 1), s) } else { [] },
        )
      }
    }
  }
}
