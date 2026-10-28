---
id: '025'
slug: vandermonde-identity
title: Vandermonde’s identity
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
- algebra
- combinatorics
- discrete-mathematics
expression:
  kind: math
  latex: C(m+n,r)=\sum C(m,k)C(n,r-k)
  source: C(m+n,r)=Σ C(m,k)C(n,r-k)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: C open bracket m plus n,r close bracket equals the sum of C open bracket m,k close
    bracket C open bracket n,r minus k close bracket
  status: auto
editorial:
  imported: true
  word_count: 59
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

**What it says.** Choosing r objects from two groups can be counted directly or by conditioning on how many came from the first group. The two methods must give the same answer.

**The hidden connection.** algebraic identity ↔ double counting.

**Why it matters.** It illustrates a fundamental combinatorial strategy: prove an equation by showing both sides count the same collection.
