---
id: '110'
slug: matrix-exponential
title: Matrix exponential
part:
  numeral: VII
  slug: linear-algebra
  title: Linear Algebra
discipline: linear algebra
themes:
- linear-algebra
- matrices
- eigenvalues
expression:
  kind: mixed
  latex: e^{At}=\sum (At)^{n}/n!
  source: e^{At}=Σ (At)ⁿ/n!
  confidence: medium
  notes:
  - 'left in math mode as variables: At'
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: e to the power At equals the sum of open bracket At close bracket to the power n/n!
  status: auto
editorial:
  imported: true
  word_count: 40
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

**What it says.** The ordinary exponential function extends to matrices, and the result directly solves linear systems of differential equations.

**The hidden connection.** linear dynamics ↔ exponentiation.

**Why it matters.** It unifies continuous-time evolution across control theory, physics, probability and engineering.
