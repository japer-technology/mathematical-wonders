---
id: '004'
slug: euclidean-algorithm
title: Euclidean algorithm
part:
  numeral: I
  slug: numbers-foundations
  title: Numbers & Foundations
discipline: foundations of mathematics
themes:
- numbers
- proof
- infinity
expression:
  kind: math
  latex: \gcd (a,b) = \gcd (b, a \bmod b)
  source: gcd(a,b) = gcd(b, a mod b)
  confidence: high
  notes: []
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: open bracket a,b close bracket equals open bracket b, a modulo b close bracket
  status: auto
editorial:
  imported: true
  word_count: 56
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

**What it says.** The greatest common divisor of two integers can be found by repeatedly replacing the larger problem with a smaller remainder problem. The method is more than two millennia old and remains extremely efficient.

**The hidden connection.** division remainders ↔ common structure.

**Why it matters.** It underlies modular arithmetic, Diophantine equations and modern cryptographic algorithms.
