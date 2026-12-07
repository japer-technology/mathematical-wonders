// Poster measurement probe: natural widths and wrapped heights for every
// wonder, so the poster template can fit the maths to the sheet it is on.
//
// Emits one metadata row per (entry, size, kind) via <poster-fit>; the driver
// reads it back with `typst query`.  Same mechanism as design/fit.typ.

#import "/design/poster.typ": sizes

#let ids = json("/build/posters/probe-ids.json")
#let mm = 1mm
#let base = 46pt

#let emit(kind, id, size, v) = [#metadata((kind: kind, id: id, size: size, v: v)) <poster-fit>]

#for id in ids [
  #context {
    let d = json("/build/posters/data/" + id + ".json")
    let eqs = d.at("eq_scale", default: 1)
    let math = if d.math != "" {
      eval("$" + d.math + "$", mode: "markup")
    } else {
      none
    }
    let out = []

    // Paper posters: content width is the sheet minus the pad, both scaled by k.
    for size in ("A4", "A3", "A2") {
      let k = sizes.at(size).width / 210mm
      let content-w = sizes.at(size).width - 2 * 17mm * k
      if math != none {
        let full = align(center, text(base * k * eqs, math))
        // Natural one-line width, measured unconstrained.
        out += emit("math.natural", id, size, measure(width: 10000pt, full).width / 1pt)
        out += emit("math.natural_h", id, size, measure(width: 10000pt, full).height / 1pt)
        // Wrapped height at this sheet's content width (current behaviour).
        out += emit("math.wrap_h", id, size, measure(width: content-w, full).height / 1pt)
      }
      // Title block: 76 % of the content width.
      out += emit("title.natural", id, size, measure(width: 10000pt, text(26pt * k, [#d.title])).width / 1pt)
      // Summary: 88 % of the content width.
      let summ = d.summaryParts.map(part => if part.at("m", default: "") != "" {
        eval("$" + part.m + "$", mode: "markup")
      } else {
        part.t
      })
      out += emit("summary.natural", id, size, measure(width: 10000pt, text(11pt * k, summ.join())).width / 1pt)
      // Footer connection (hidden connection), italic 11pt.
      let conn = d.connectionParts.map(part => if part.at("m", default: "") != "" {
        eval("$" + part.m + "$", mode: "markup")
      } else {
        part.t
      })
      if d.connection != "" {
        out += emit("footer.natural", id, size, measure(width: 10000pt, text(11pt * k, emph(conn.join()))).width / 1pt)
      }
      // Connections list, 7.4pt, 92 % of the content width.
      let links = ()
      for (i, link) in d.connections.enumerate() {
        if i > 0 { links.push([ · ]) }
        links.push([#link.id#h(0.35em)#link.title])
      }
      if d.connections.len() > 0 {
        out += emit("links.natural", id, size, measure(width: 10000pt, text(7.4pt * k, links.join())).width / 1pt)
      }
    }

    // T-shirt: measure at the shirt's sizes inside the 210 mm plate width.
    let kt = sizes.at("tshirt").width / 210mm
    let plate-w = 210mm
    if math != none {
      let full = align(center, text(base * kt * eqs, math))
      out += emit("tee.math.natural", id, "tshirt", measure(width: 10000pt, full).width / 1pt)
      out += emit("tee.math.natural_h", id, "tshirt", measure(width: 10000pt, full).height / 1pt)
      out += emit("tee.math.wrap_h", id, "tshirt", measure(width: plate-w, full).height / 1pt)
    }
    out += emit("tee.title.natural", id, "tshirt", measure(width: 10000pt, text(34pt, [#d.title])).width / 1pt)
    if d.connection != "" {
      let conn = d.connectionParts.map(part => if part.at("m", default: "") != "" {
        eval("$" + part.m + "$", mode: "markup")
      } else {
        part.t
      })
      out += emit("tee.connection.natural", id, "tshirt", measure(width: 10000pt, text(13pt * kt, emph(conn.join()))).width / 1pt)
    }
    out
  }
]
