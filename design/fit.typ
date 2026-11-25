// Measures what each wonder carries, at every trim — twice.
//
// Pass one composes the page cumulatively, one item at a time, so the difference
// between two compositions is an item's true cost in context. Pass two takes the
// plan that pass one chose for each wonder and page, composes exactly that, and
// reports the real height — so a page budget is never a sum of estimates.
//
// Mode is read from build/fit/mode.json so neither pass pays for the other.

#import "/design/edition.typ": parts, hero

#let specs = json("/build/fit/specs.json")
#let data = json("/build/fit/entries.json")
#let order = json("/build/fit/order.json")
#let mode = json("/build/fit/mode.json")
#let plans = if mode.at("plans", default: false) { json("/build/fit/plans.json") } else { () }

#let mm = 1mm

#let emit(kind, id, size, item, h) = [#metadata((
  kind: kind, id: id, size: size, item: item, h: h,
)) <fit>]

// Every presentable item, as content, for one wonder at one trim.
#let content(s, d) = {
  let lead(k) = 0.62 * s.body * k * 1pt
  (
    "head": [
      #set par(leading: lead(1))
      #text(size: s.kicker * 1pt, tracking: 0.22em)[#upper(d.discipline)]
      #h(3mm)
      #text(size: s.kicker * 1pt, tracking: 0.2em)[#upper("part " + d.part)]
      #if s.show_date and d.date != "" [
        #h(3mm)
        #text(size: s.kicker * 1pt, tracking: 0.18em)[#d.date]
      ]
    ],
    "formula": [
      #align(center)[#hero(d, s.formula * 1pt, s.maxw * mm)]
      #v(0.32mm)
      #align(center)[#line(length: s.rule * 1mm, stroke: 0.9pt + black)]
    ],
    "title": [
      #set par(leading: lead(1))
      #text(size: s.title * 1pt)[#d.title]
    ],
    "connection": [
      #block(stroke: (left: 1pt + black), inset: (
        left: 3.5mm, top: 0.5mm, bottom: 0.5mm,
      ))[
        #set par(leading: lead(1.05))
        #parts(d.connectionParts, s.body * 1.05 * 1pt)
      ]
    ],
    "summary": [
      #block(width: 92%)[
        #set par(leading: lead(0.95))
        #parts(d.summaryParts, s.body * 0.95 * 1pt)
      ]
    ],
    "symbols": [
      #set par(leading: lead(0.8))
      #text(size: s.kicker * 1pt)[SYMBOLS]
      #v(1.8mm)
      #grid(
        columns: (1fr, 1fr),
        column-gutter: s.body * 1.2 * 1pt,
        row-gutter: s.body * 0.55 * 1pt,
        ..d.symbols.map(it => text(size: s.body * 0.8 * 1pt)[
          #it.s #h(0.5em) #text(fill: luma(120))[#it.d]
        ]),
      )
    ],
    "code": [
      #align(right)[#box(width: s.code_mm * mm, height: s.code_mm * mm)]
    ],
    "connections": [
      #set par(leading: lead(0.85))
      #text(size: s.kicker * 1pt)[CONNECTIONS]
      #v(1.8mm)
      #grid(
        columns: (auto, 1fr),
        column-gutter: s.body * 0.9 * 1pt,
        row-gutter: s.body * 0.4 * 1pt,
        ..d.connections.map(link => (
          text(size: s.body * 0.8 * 1pt)[#link.id],
          text(size: s.body * 0.8 * 1pt)[#link.title],
        )).flatten(),
      )
    ],
    "claims": [
      #set par(leading: lead(0.85))
      #text(size: s.kicker * 1pt)[CLAIMS]
      #v(1.8mm)
      #d.claims.map(c => block(above: 0pt, below: s.body * 0.3 * 1pt)[
        #text(size: s.kicker * 0.95 * 1pt, tracking: 0.16em, fill: luma(120))[#upper(c.kind)]
        #h(2mm)
        #text(size: s.body * 0.82 * 1pt)[#c.text]
      ]).join()
    ],
    "people": [
      #set par(leading: lead(0.85))
      #text(size: s.kicker * 1pt)[PEOPLE]
      #v(1.8mm)
      #d.people.map(p => block(above: 0pt, below: s.body * 0.3 * 1pt)[
        #text(size: s.body * 0.82 * 1pt)[#p.name]
        #h(1.5mm)
        #text(size: s.body * 0.82 * 1pt, fill: luma(120))[#p.role]
      ]).join()
    ],
    "caption": [
      #block(width: 92%)[
        #set par(leading: lead(0.82))
        #text(size: s.body * 0.82 * 1pt, style: "italic", fill: luma(120))[
          The figure shows the argument in three steps, each marked where the
          construction meets the curve, so the caption runs to the length a real one would.
        ]
      ]
    ],
  )
}

// The air before each item, as the plate sets it.
#let gaps = (
  "head": 0mm, "formula": 2.5mm, "title": 2.4mm, "connection": 2.4mm,
  "summary": 4mm, "symbols": 5mm, "connections": 4mm, "claims": 4mm,
  "people": 4mm, "caption": 1.5mm, "image": 4mm,
)

// One page, composed exactly as the plan says: the named items in order, with an
// image box of the given width where the plan puts it.
#let compose(s, d, items, image-mm: 0) = {
  let c = content(s, d)
  block(width: s.maxw * mm, above: 0pt, below: 0pt)[
    #for (i, key) in items.enumerate() {
      if i > 0 { v(gaps.at(key, default: 2.4mm)) }
      if key == "image" {
        if image-mm > 0 { box(width: image-mm * mm, height: image-mm * mm) }
      } else {
        context [#(c.at(key))]
      }
    }
  ]
}

#let present(s, d) = (
  "head": true, "formula": true, "title": true, "connection": true,
  "summary": d.summaryParts.len() > 0,
  "symbols": d.symbols.len() > 0,
  "code": s.code_mm > 0,
  "connections": d.connections.len() > 0,
  "claims": d.claims.len() > 0,
  "people": d.people.len() > 0,
  "caption": true,
)

// Pass one: the page with 1, 2, 3 … items.
#if mode.at("prefix", default: true) {
  for s in specs {
    for d in data {
      context {
        let keys = order.filter(k => k != "image" and present(s, d).at(k, default: false))
        for (i, _key) in keys.enumerate() {
          let upto = keys.slice(0, i + 1)
          emit("prefix", d.id, s.name, keys.at(i),
               measure(compose(s, d, upto)).height / 1pt)
        }
      }
    }
  }
}

// Pass two: exactly the plan, measured rather than added up.
#if mode.at("plans", default: false) and plans.len() > 0 {
  for plan in plans {
    let s = specs.filter(x => x.name == plan.size).first()
    let d = data.filter(x => x.id == plan.id).first()
    context {
      let h = measure(compose(s, d, plan.items, image-mm: plan.image)).height / 1pt
      emit("plan", plan.id, plan.size, "plan", h)
    }
  }
}
