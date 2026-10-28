---
id: '026'
slug: mobius-inversion
title: Möbius inversion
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
  latex: g(n)=\sum _{d|n} f(d) \iff f(n)=\sum _{d|n} \mu (d)g(n/d)
  source: g(n)=Σ_{d|n} f(d) ⇔ f(n)=Σ_{d|n} μ(d)g(n/d)
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: g open bracket n close bracket equals the sum of sub d vertical bar n f open bracket
    d close bracket if and only if f open bracket n close bracket equals the sum of sub d
    vertical bar n mu open bracket d close bracket g open bracket n/d close bracket
  status: auto
editorial:
  imported: true
  word_count: 57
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

**What it says.** A sum taken over all divisors of an integer can be inverted using the Möbius function. Information blurred across divisibility relations can therefore be recovered exactly.

**The hidden connection.** divisor sums ↔ inversion.

**Why it matters.** It is a central technique in multiplicative number theory and an example of inversion on partially ordered structures.
