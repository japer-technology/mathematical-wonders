---
id: '051'
slug: chain-rule
title: Chain rule
part:
  numeral: IV
  slug: calculus-analysis
  title: Calculus & Real Analysis
discipline: analysis
themes:
- calculus
- analysis
- limits
expression:
  kind: math
  latex: d/dx f(g(x)) = f' (g(x))g' (x)
  source: d/dx f(g(x)) = f′(g(x))g′(x)
  confidence: medium
  notes:
  - 'left in math mode as variables: dx'
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: d/dx f open bracket g open bracket x close bracket close bracket equals f' open
    bracket g open bracket x close bracket close bracket g' open bracket x close bracket
  status: auto
editorial:
  imported: true
  word_count: 50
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

**What it says.** When one changing quantity depends on another changing quantity, their rates multiply. The effect of a change propagates through layers of dependence.

**The hidden connection.** nested dependence ↔ multiplied rates.

**Why it matters.** The chain rule powers differential equations, optimisation and modern automatic differentiation used in neural-network training.
