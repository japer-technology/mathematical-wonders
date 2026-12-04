---
id: '237'
slug: bell-theorem
title: Bell’s theorem
part:
  numeral: XV
  slug: quantum-mechanics
  title: Quantum Mechanics & Particle Physics
discipline: quantum theory
themes:
  - quantum-mechanics
  - particle-physics
expression:
  kind: math
  latex: '\left|E(a,b)+E(a,b'')+E(a'',b)-E(a'',b'')\right|\le 2'
  source: quantum correlations can violate Bell inequalities
  confidence: medium
  notes:
    - formalised here as the CHSH inequality; the precise bound still depends on the experimental assumptions
symbols:
  - symbol: λ
    meaning: a hypothetical hidden variable specifying a common cause or underlying state
    status: verified
  - symbol: a, a′, b, b′
    meaning: two possible measurement settings at each of two separated stations
    status: verified
  - symbol: E(a,b)
    meaning: the correlation between binary outcomes for settings a and b
    status: verified
  - symbol: S
    meaning: the CHSH combination of four correlations
    status: verified
  - symbol: ±1
    meaning: the two possible values assigned to a binary measurement outcome
    status: verified
  - symbol: A(a, λ), A(a′, λ)
    meaning: assigned plus-or-minus-one outcomes at the first station for its two settings, conditional on lambda
    status: verified
  - symbol: B(b, λ), B(b′, λ)
    meaning: assigned plus-or-minus-one outcomes at the second station for its two settings, conditional on lambda
    status: verified
  - symbol: s_λ
    meaning: the CHSH combination for a fixed hidden-variable value
    status: verified
connection: "entangled quantum predictions ↔ limits on local hidden-variable explanations"
payoff: "Why hidden variables are cornered by arithmetic: a four-term combination can never exceed two, yet nature reaches two root two"
connections:
  - '227'
  - '228'
  - '229'
sources:
  - bell1964
status: editorial-review
accessibility:
  spoken: >-
    Quantum correlations can violate Bell inequalities: no local hidden-variable
    model reproduces all the predictions of quantum mechanics.
  equations:
    - alt: The absolute value of S, equal to E of a b plus E of a b prime plus E of a prime b minus E of a prime b prime, is at most two for a local hidden-variable model.
      note: CHSH inequality
    - alt: For each hidden-variable value, little s equals A of a times open parenthesis B of b plus B of b prime close parenthesis, plus A of a prime times open parenthesis B of b minus B of b prime close parenthesis; it is either minus two or two.
      note: local bound used in the derivation
  status: auto
editorial:
  imported: false
  word_count: 854
  sections:
    - the-wonder
    - the-expression
    - the-meaning
    - the-symbols
    - the-discovery
    - the-insight
    - the-demonstration
    - the-significance
    - the-connections
    - the-reflection
  gaps:
    - Bell’s 1964 paper (Physics Physique Fizika 1, 195–200) is verified against the publisher record; the CHSH paper (Clauser, Horne, Shimony, Holt, Phys. Rev. Lett. 23, 880–884, 1969) and the 2022 Nobel press release were checked; bibliography entries for both are proposed
    - the CHSH bound (absolute S at most two) and the quantum maximum two root two were re-derived and match the entry
    - an independent quantum-foundations review is still required for the assumptions behind the CHSH formulation
    - the discovery paragraph in the body carried its draft-era unverified-for-publication sentence; it was replaced on 2026-11-27 with the checked publication records
    - the display-equation descriptions need review by a screen-reader user
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
provenance:
  source_file: archive/original-import/256_Mathematical_Wonders.md
  source_sha256: 93aa07456f1010df1fe403c29ba09aa6e7cf6526071dc8a4bc217d12b8eb7af6
  imported: '2026-10-29'
---

### The wonder

Two particles can be prepared together and then sent far apart. Measure one along
a chosen direction; measure the other along another. Quantum mechanics predicts
correlations between the results that are stronger than any account in which each
particle carries a complete set of local instructions for every possible
measurement. Bell’s theorem makes that contrast numerical.

The theorem does not say that a signal travels faster than light when one result is
observed. Quantum theory still prevents controllable faster-than-light messaging.
It says something more precise and more troubling for a classical picture: under
specified assumptions about locality and hidden variables, the observed correlations
cannot be explained as the revelation of pre-arranged local answers.

### The expression

One common experimental form is the CHSH inequality. At each of two separated
stations, choose between two settings, $a$ or $a'$ on one side and $b$ or $b'$ on
the other. If each measurement has outcomes $+1$ or $-1$, define the correlation
$E(a,b)$ as the average product of the two outcomes. A local hidden-variable model
must satisfy

$$
\left|S\right|=
\left|E(a,b)+E(a,b')+E(a',b)-E(a',b')\right|\leq2.
$$

Quantum mechanics predicts settings and entangled states for which the magnitude
reaches $2\sqrt2$. An observed violation of the bound rules out the whole class of
models used to derive it; it does not rule out every imaginable completion of
quantum theory.

### The meaning

“Local” here means local causality: conditional on a complete hidden variable
$\lambda$, the joint outcome probability is a product of response probabilities,
one for each station, each depending only on its own setting and $\lambda$. Thus
neither response depends on the distant setting once $\lambda$ is fixed.

The derivation also assumes measurement independence: the distribution of
$\lambda$ does not depend on the selected settings. Experiments address practical
loopholes, such as incomplete detection and insufficient separation, but an
experiment never proves a philosophical label in isolation. It tests a
mathematically specified class of local-causal explanations.

### The symbols

$\lambda$ denotes a putative hidden variable. The settings $a,a'$ and $b,b'$ are
alternative measurement choices at the two stations. $E(a,b)$ is a correlation, not
a probability for one result. $S$ packages four such correlations into the CHSH
combination. The symbols $+1$ and $-1$ merely encode two outcomes; they can stand
for opposite spin values, two detector outputs or any binary result.

### The discovery

John Bell derived his original
inequality in 1964, turning an argument about quantum completeness into a proposed
experimental distinction. The later CHSH form made a particularly practical
inequality for laboratory tests. Experiments by several groups progressively closed
important loopholes, and the 2022 Nobel Prize in Physics recognised work on
entangled photons, Bell-inequality violations and quantum information. The Bell
paper, the CHSH paper and the Nobel citation were checked against their
published records on 2026-11-27.

### The insight

A local hidden-variable theory may be complicated, but the CHSH combination forces
it into a simple arithmetic corner. For a fixed $\lambda$, after any local
randomness has been included in $\lambda$, let the four prospective outcomes be
$A(a,\lambda)$, $A(a',\lambda)$, $B(b,\lambda)$ and $B(b',\lambda)$, each equal
to $+1$ or $-1$. Locality allows all four labels to be discussed as functions of
their own setting and the shared variable, even though an experiment chooses only
one setting on each side in one run.

The resulting bound is an average over these fixed assignments. Randomness in
$\lambda$ cannot evade it, because averaging values already restricted to the
interval from $-2$ to $2$ cannot create a larger magnitude. The inequality is
therefore a constraint on correlations, not an assumption that every individual
outcome is predictable to an observer.

### The demonstration

For one fixed hidden-variable value, form

$$
s_\lambda=A(a,\lambda)\bigl(B(b,\lambda)+B(b',\lambda)\bigr)
+A(a',\lambda)\bigl(B(b,\lambda)-B(b',\lambda)\bigr).
$$

Because $B(b,\lambda)$ and $B(b',\lambda)$ are each $+1$ or $-1$, either their
sum is $\pm2$ and their difference is $0$, or the other way round. Thus
$s_\lambda$ is always $+2$ or $-2$. Average over all values of $\lambda$ and the
CHSH inequality follows: $|S|\leq2$.

This is a genuine theorem about the specified assumptions. The empirical step is
to build a test in which the correlations violate the inequality while the relevant
loopholes are controlled. Quantum mechanics supplies a state and measurement
settings expected to do so; experiments decide whether the observed correlations
match that prediction.

### The significance

Bell changed a dispute over interpretation into a program of precision experiments.
The result placed local hidden-variable explanations under risk of refutation rather
than leaving them as competing stories. It also exposed entanglement as a usable
resource: correlations once described as paradoxical now support protocols for
quantum communication, randomness certification and secure key distribution.

The theorem does not settle every interpretation of quantum mechanics. It rules out
local hidden-variable theories meeting its assumptions, not nonlocal theories,
models that reject measurement independence, or every metaphysical account of the
wave function. Precision about that boundary is the theorem’s value.

### The connections

**[227](#w227)** gives the Schrödinger equation governing quantum-state evolution.
**[228](#w228)** supplies the Born rule that turns a state into probabilities for
outcomes. **[229](#w229)** introduces superposition, which is used in the quantum
description of the entangled states considered here but is not by itself sufficient
for a Bell-inequality violation; the entangled state and measurement choices both
matter.

### The reflection

Bell’s theorem does not tell us that distant particles send messages to one another.
It tells us that a comforting local story about what they already carried cannot
reproduce every correlation nature permits. The result is sharp because it says
exactly which assumptions have been forced to give way.
