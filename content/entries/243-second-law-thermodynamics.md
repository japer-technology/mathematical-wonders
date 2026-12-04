---
id: '243'
slug: second-law-thermodynamics
title: Second law of thermodynamics
part:
  numeral: XVI
  slug: entropy-emergence
  title: Entropy, Emergence, Life & Frontiers
discipline: statistical mechanics and complexity
themes:
  - entropy
  - emergence
  - information
expression:
  kind: math
  latex: '\Delta S\ge 0'
  source: ΔS ≥ 0 for an isolated system
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: ΔS
    meaning: the change in entropy of the system between two equilibrium states, in joules per kelvin
    status: unverified
  - symbol: S
    meaning: entropy, a state function of the system
    status: unverified
  - symbol: Q
    meaning: heat crossing the boundary, so that Q divided by T has the units of entropy
    status: unverified
  - symbol: T
    meaning: absolute temperature in kelvin
    status: unverified
  - symbol: Ω
    meaning: the number of microstates compatible with a macrostate
    status: unverified
  - symbol: k_B
    meaning: Boltzmann’s constant, which converts a count of arrangements into joules per kelvin
    status: unverified
  - symbol: N
    meaning: the number of particles, or of independent two-state units, in a counting argument
    status: unverified
connection: "a count of microscopic arrangements ↔ the direction of spontaneous change"
payoff: "Why reversible mechanics plus enormous numbers produces irreversible thermodynamics, direction living in the arithmetic, not the laws"
connections:
  - '244'
  - '246'
  - '250'
sources: []
status: editorial-review
accessibility:
  spoken: For an isolated system the change in entropy is greater than or equal to zero, and it is zero only for a reversible process.
  equations:
    - alt: The entropy change of the mixed water equals two terms, one for each kilogram, each the mass times the specific heat times the logarithm of the final temperature over its starting temperature, giving plus 101 joules per kelvin.
      note: entropy of mixing two kilograms of water
    - alt: The ratio of arrangements with 500 of 1000 units in the first state to those with 600 is e to the power 20.1, about 5.4 times 10 to the eighth.
      note: multiplicity ratio for a two-state system
  status: auto
editorial:
  imported: false
  word_count: 1053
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
    - Clausius's 1865 memoir (clausius1865) is checked - it names entropy, defines it through heat divided by temperature and states the law; the Kelvin formulation of 1851 and the absolute-scale argument of 1848 need their own bibliography entries (keys thomson1851 and thomson1848, added 2026-11-27)
    - the entry gives the law as a proposition and needs a reviewer to confirm that the statistical caveat is stated strongly enough
    - the demonstration was recomputed and one rounding slip was corrected on 2026-11-27; the separation cost now uses the unrounded entropy change of 101.5 joules per kelvin, which gives 29.7 kilojoules
    - spoken descriptions are machine-authored and need review by a screen-reader user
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

Newton’s laws run equally well backwards. A film of two billiard balls
colliding looks plausible played in reverse, and so does a film of planets
orbiting. Nothing in the microscopic equations distinguishes past from future.
Yet coffee cools, a shattered glass does not reassemble, and gas released into
a vacuum fills it and never retreats into the bottle. The second law is the
one law of physics that appears to break that symmetry.

The appearance is the point. The law is not a microscopic rule but a statement
about counts, and counts are where the asymmetry lives. Seeing how reversible
mechanics plus an enormous number of particles produces irreversible
thermodynamics is the whole argument.

### The expression

The imported source is a verbal proposition: an inequality quantifying over systems,
processes and times. The display above states it in symbols. For any isolated system, the entropy of its
final equilibrium state is never less than the entropy of its initial state.
“Isolated” means that no heat, no work and no matter cross the boundary.
Equality holds for a reversible process, the inequality is strict for an
irreversible one, and a decrease is excluded.

It is not a theorem of mechanics, and it is not an identity. It is an
empirical law, derivable from statistical assumptions about initial conditions
and about the size of the system, but not from Newton’s equations alone. It is
also a statement about isolated systems. A refrigerator, a growing crystal and
a living organism all lower their own entropy while raising the entropy of
everything else.

### The meaning

Entropy has two faces, and the law needs the second. Clausius defined it by
heat divided by temperature; Boltzmann counted the arrangements behind a
macroscopic description. The counting version explains why anything should
have a direction. Every macrostate occupies a region of the space of
microstates, and the regions are not equally large: the state in which a gas
fills its box has vastly more microstates than the state in which it sits in
one corner.

So “entropy increases” becomes “the system moves into a larger region”.
Nothing pushes it there. A system wandering among its possibilities is found in
the largest region almost always, for the same reason that a shuffled deck
rarely comes back in its original order.

The two definitions agree for equilibrium states. That agreement is not
obvious, and it is worth saying plainly: they are one quantity reached from two
directions.

### The symbols

$\Delta S$ is the change in entropy between two equilibrium states, measured
in joules per kelvin. $S$ is entropy itself, $Q$ is heat crossing the boundary
and $T$ is absolute temperature, so $Q/T$ has the units of entropy. $\Omega$
counts the microstates of a macrostate and $k_B$ converts that count into
joules per kelvin. $N$ is the number of particles, or of independent two-state
units, in a counting argument. “Isolated” is a condition on the boundary, not
a property of the material inside it.

### The discovery

Carnot established the reversible cycle and its efficiency bound in 1824,
working inside the caloric theory and without any concept of entropy.
Clausius, through the 1850s, abstracted the quantity that stays unchanged
around a reversible cycle; he named it entropy in 1865, and the inequality
follows from that work. Kelvin gave a formulation in 1851, and Boltzmann
supplied the statistical reading in the 1870s.

Clausius built the word from Greek roots suggesting a turning or
transformation, though the exact reasoning behind the coinage needs checking.
The attributions here follow the standard account and were checked against the
recorded works on 2026-11-27.

### The insight

Multiplicities multiply. Two independent systems have joint microstates formed
by pairing one microstate of each, so $\Omega_{1+2}=\Omega_1\Omega_2$. Any
additive measure of multiplicity must therefore be logarithmic, which is why
entropy carries a logarithm. Once $S=k_B\ln\Omega$, independence becomes
addition.

Then counting does the rest. Ask for the fraction of a gas’s microstates in
which every molecule happens to sit in the left half of the box. That fraction
is $2^{-N}$. For a thimbleful of gas $N$ is of order $10^{22}$, so the
fraction is a number with roughly $3\times10^{21}$ digits after the decimal
point. The law’s “never” is a statement about that number.

### The demonstration

Mix one kilogram of water at $373$ K with one kilogram at $273$ K in an
insulated vessel. Equal masses and equal specific heats give a final
temperature of $323$ K. With $c=4184$ joules per kilogram per kelvin,

$$
\Delta S=mc\ln\frac{T_f}{T_h}+mc\ln\frac{T_f}{T_c}
=4184\left(\ln\frac{323}{373}+\ln\frac{323}{273}\right)=+101\ \text{J K}^{-1}.
$$

Positive, as required. The reverse change — $101$ joules per kelvin vanishing
from an insulated vessel — is not forbidden by mechanics, only by counting.
The number also has a price: at an ambient $293$ K, separating the two
kilograms again costs at least $T\Delta S=293\times101.5=29.7$ kilojoules of
work. That is the second law presented as an industrial bill.

Now the counting. Take $N=1000$ two-state units with no energy difference, so
that every microstate is equally likely. Arrangements with 500 units in the
first state outnumber those with 600 by a factor of about five hundred
million:

$$
\frac{\Omega(500)}{\Omega(600)}=e^{20.1}\approx5.4\times10^{8}.
$$

The entropy difference is $-20.1\,k_B$, small per unit and decisive in total.
At $N=10^{24}$ the same imbalance carries a factor of order
$e^{-2\times10^{22}}$, which is why a gas does not gather in one corner of its
box and stay there.

### The significance

The Carnot bound follows: no engine working between $T_h$ and $T_c$ exceeds
$1-T_c/T_h$. A power station with steam at $800$ K and a condenser at $300$ K
is capped at $62.5$ per cent; real plant reaches about $40$ per cent, and the
gap is engineering rather than a loophole in the law.

The law also fixes the absolute temperature scale, because the ratio of heats
exchanged in a reversible cycle equals the ratio of temperatures, which
calibrates a thermometer without reference to any particular substance. And it
makes entropy a usable state function in process design: refrigeration,
distillation and heat exchange are arguments about where the entropy goes.

### The connections

**[244](#w244)** supplies the counting that turns the inequality into a
probability statement. **[246](#w246)** rewrites the same inequality for a
system held at fixed temperature and pressure, where it becomes $\Delta G\le
0$. **[250](#w250)** applies it to information: erasing one bit lowers the
entropy of a memory by $k_B\ln 2$, so at least $k_BT\ln 2$ must leave as heat.

### The reflection

The second law does not forbid a broken cup from reassembling. It assigns the
event a probability so small that no observation could tell it from
impossible. The arrow of time is not built into the mechanics; it is built
into the arithmetic of large numbers.
