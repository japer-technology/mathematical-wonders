---
id: '154'
slug: markov-chains
title: Markov chains
part:
  numeral: X
  slug: probability-statistics
  title: Probability & Statistics
discipline: probability and statistics
themes:
- probability
- statistics
expression:
  kind: mixed
  latex: P(X_{n+1}|\text{past})=P(X_{n+1}|X_{n})
  source: P(X_{n+1}|past)=P(X_{n+1}|X_n)
  confidence: high
  notes: []
symbols: []
connections: []
sources: []
status: draft
accessibility:
  spoken: P open bracket X sub n plus 1 vertical bar past close bracket equals P open bracket
    X sub n plus 1 vertical bar X sub n close bracket
  status: auto
editorial:
  imported: true
  word_count: 52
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

**What it says.** In a Markov chain, the next state depends on the present state but not on the full history. Simple local transition probabilities can generate rich long-term behaviour.

**The hidden connection.** memoryless local rules ↔ global dynamics.

**Why it matters.** Markov chains model queues, genetics, web ranking, language and stochastic simulation.
