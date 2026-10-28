---
id: '076'
slug: residue-theorem
title: Residue theorem
part:
  numeral: V
  slug: complex-numbers
  title: Complex Numbers & Complex Analysis
discipline: complex analysis
themes:
- complex-numbers
- analysis
expression:
  kind: math
  latex: \oint f(z)dz = 2\pi i \sum \operatorname{Res} (f)
  source: ∮ f(z)dz = 2πi Σ Res(f)
  confidence: medium
  notes:
  - 'left in math mode as variables: dz'
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: the contour integral of f open bracket z close bracket dz equals 2 pi i the sum
    of residue open bracket f close bracket
  status: auto
editorial:
  imported: true
  word_count: 51
  sections:
  - what-it-says
  - the-hidden-connection
  - why-it-matters
  gaps:
  - historical origin and attribution not researched
  - derivation or proof not authored
  - no citations or sources recorded
  - symbol table not authored
  - worked example or demonstration not authored
  - connections to other entries not specified
provenance:
  source_file: archive/original-import/256_Mathematical_Wonders.md
  source_sha256: 93aa07456f1010df1fe403c29ba09aa6e7cf6526071dc8a4bc217d12b8eb7af6
  imported: '2026-10-29'
---

**What it says.** A contour integral around a complicated region can be computed from a finite sum of local coefficients at singularities inside it.

**The hidden connection.** global integral ↔ local singularities.

**Why it matters.** It converts difficult real and complex integrals into algebraic bookkeeping and is widely used in mathematical physics.
