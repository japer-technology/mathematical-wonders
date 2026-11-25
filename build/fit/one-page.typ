#import "/design/edition.typ": plate

#let page-data = json("/build/fit/one-page.json")
#let s = page-data.spec
#let d = page-data.entry
#let plan = page-data.plan

#set page(
  width: s.w * 1mm, height: s.h * 1mm,
  margin: (inside: s.gutter * 1mm, outside: s.mout * 1mm,
           top: s.mtop * 1mm, bottom: s.mbot * 1mm),
  fill: white,
)
#set text(font: "Libertinus Serif", size: s.body * 1pt, fill: rgb("#111111"))
#set par(justify: false, leading: 0.62 * s.body * 1pt)

#plate(d, s, plan: plan)
