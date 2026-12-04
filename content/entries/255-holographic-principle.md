---
id: '255'
slug: holographic-principle
title: Holographic principle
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
  latex: 'S\le\frac{k_B A}{4\ell_P^{2}}'
  source: information in a volume may scale with boundary area
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: S
  meaning: the entropy of the state of a region, the logarithm of its number of distinct states
  status: unverified
- symbol: A
  meaning: the area of the region’s boundary, or of a black hole horizon
  status: unverified
- symbol: ℓ_P
  meaning: the Planck length, the square root of h bar G over c cubed, about 1.6 times ten to the minus 35 metres
  status: unverified
- symbol: k_B
  meaning: Boltzmann’s constant, present so that entropy carries thermodynamic units
  status: unverified
- symbol: G
  meaning: Newton’s gravitational constant
  status: unverified
- symbol: ħ
  meaning: the reduced Planck constant
  status: unverified
- symbol: c
  meaning: the speed of light in vacuum
  status: unverified
- symbol: N
  meaning: a count of independent binary degrees of freedom in a region
  status: unverified
connection: "the information inside a region ↔ the area of its boundary"
payoff: "Why a region's information is capped by its boundary area, a conjecture whose only general evidence is consistency"
connections:
- '223'
- '256'
- '244'
sources: []
status: editorial-review
accessibility:
  spoken: The entropy of any region of space is at most Boltzmann’s constant times the area of its boundary divided by four times the square of the Planck length, so a region holds at most about one bit for every four Planck areas.
  equations:
  - alt: Entropy is at most Boltzmann’s constant times the boundary area divided by four times the Planck length squared.
    note: the bound as an inequality
  - alt: Entropy over Boltzmann’s constant equals the area over four Planck areas, which also equals four pi times Newton’s constant times the mass squared, divided by h bar times the speed of light.
    note: the black-hole case and its mass dependence
  equations:
    - alt: "The holographic bound: the entropy S is at most k B times the area A, over four times the Planck length squared."
    - alt: "The saturation equality: S over k B equals A over four Planck lengths squared, which equals four pi r s squared c cubed over four h-bar G, equal to four pi G M squared over h-bar c."
  status: auto
editorial:
  imported: false
  word_count: 1088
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
  - the principle is a conjecture in general; the entry argues for it from black-hole thermodynamics and does not present a proof
  - the numerical examples were recomputed during this review and all check out; the independent checking in math review is now completed
  - cosmological horizons, and the de Sitter case in particular, are named but not analysed
  - claim c2 now carries basis hawking1974 and c3–c4 carry susskind1995; Bekenstein and Hawking now carry bases bekenstein1973 and hawking1974; Bousso’s 1999 light-sheet reformulation is recorded as bousso1999 (added 2026-11-27)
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

Fill a room with matter and ask how much information it can hold. Volume
suggests the answer grows with the room: twice the space, twice the bits. The
holographic principle says the answer grows with the wallpaper. A cubic metre
has room for some $10^{104}$ Planck-sized cells, and a physics that assigned one
degree of freedom to each would allow that many; the principle allows about
$10^{69}$ bits, a factor of $10^{35}$ fewer. The claim is not about how much we
could ever know. It is about how much there is to know — and it is a conjecture,
supported by consistency rather than proof.

### The expression

The source is a proposition with a modal verb in it: information *may* scale
with boundary area. That “may” carries real weight, and it should not be
dropped quietly. It quantifies over regions of space and over the states inside
them: for any region and any state, the entropy is bounded by a multiple of the
boundary’s area, not by the volume.

$$
S \;\le\; \frac{k_B A}{4\ell_P^{2}}
$$

Here $S$ is entropy, $A$ the boundary area, and the constant is fixed by the
black-hole case, where equality holds. “Information” means entropy: the
logarithm of the number of distinct states compatible with what is known about
the region. The proposition says nothing about how the information is stored,
only how much of it there can be. It is a conjecture, not a theorem. No general
proof exists; it has been established in particular settings and argued for by
consistency.

### The meaning

Take the bound literally and the degrees of freedom of a region live on its
surface. The interior is then a projection of the boundary data, the way a
three-dimensional image is encoded on a flat plate — an analogy, and the source
of the name, not a description of the mechanism.

What the principle does not say is that space is two-dimensional. It says a
description in one fewer dimension can be complete. Whether that description
exists in general, and in what variables, is the open part.

### The symbols

$S$ is the entropy of the region’s state, measured in nats when $k_B=1$ and in
bits after division by $\ln 2$. $A$ is the area of the boundary — the horizon,
in the black-hole case. $\ell_P=\sqrt{\hbar G/c^{3}}$ is the Planck length,
built from Newton’s constant $G$, the reduced Planck constant $\hbar$ and the
speed of light $c$; it is about $1.6\times10^{-35}$ metres. $k_B$ is Boltzmann’s
constant, present so that $S$ has its thermodynamic units. A region with $N$
independent binary degrees of freedom has $S=k_B N\ln 2$.

### The discovery

The idea arrived in pieces. Jacob Bekenstein argued in 1973 that a black hole’s
entropy must be proportional to its horizon area, since the area never decreases
in any classical process and entropy behaves the same way. Stephen Hawking’s
calculation of 1974 fixed the constant at one quarter and gave the hole a
temperature, which made the analogy a thermodynamic identity.

The general statement is later and less sharp. Gerard ’t Hooft put it forward in
a conference contribution in 1993, and Leonard Susskind gave it the name and the
black-hole argument in a paper of 1995. Raphael Bousso reformulated it in 1999 as
a bound on the entropy crossing any light-sheet, which removed the dependence on
a chosen spatial slice. John Wheeler’s slogan “it from bit” had framed the
question earlier, without the area law. These dates are standard but unchecked
against the bibliography.

### The insight

Why area rather than volume? Suppose a region of radius $R$ could hold more
entropy than the black hole with the same radius. Packing that much entropy into
the region requires energy, and enough energy in a region of that size collapses
it. The resulting horizon would be larger than $R$, so the contents would no
longer fit inside the region that was supposed to hold them. The bound is
therefore a consistency condition between quantum information and gravity rather
than a derived law. The argument is a heuristic: it assumes the second law and
the area law for black holes, and it does not say what the microscopic degrees of
freedom are.

The same reasoning explains the constant. Black holes saturate the bound, so
whatever fixes their entropy fixes the exchange rate between area and
information.

### The demonstration

The numbers are worth computing, because the two scalings differ by a factor no
diagram conveys. The Planck length is $\ell_P=1.616\times10^{-35}$ m, so
$\ell_P^{2}=2.612\times10^{-70}$ m² and $\ell_P^{3}=4.222\times10^{-105}$ m³.

For a cubic metre, $A=6$ m² and
$S/k_B=6/(4\times2.612\times10^{-70})=5.74\times10^{69}$. Dividing by $\ln 2$
gives $8.28\times10^{69}$ bits, which is one bit for every $4\ln 2\approx2.77$
Planck areas. The volume estimate would license $1/\ell_P^{3}=2.37\times10^{104}$
Planck cells, so the area bound is smaller by $3.5\times10^{-35}$ — thirty-five
orders of magnitude.

For a black hole the count is exact in the same units. Take one solar mass,
$M=1.989\times10^{30}$ kg. The Schwarzschild radius is
$r_s=2GM/c^{2}=2954$ m, so $A=4\pi r_s^{2}=1.097\times10^{8}$ m² and
$S/k_B=A/(4\ell_P^{2})=1.05\times10^{77}$, or $1.51\times10^{77}$ bits. Algebraic
substitution shows why the answer grows with the square of the mass:

$$
\frac{S}{k_B}=\frac{A}{4\ell_P^{2}}=\frac{4\pi r_s^{2}c^{3}}{4\hbar G}
=\frac{4\pi G M^{2}}{\hbar c}.
$$

The same mass of ordinary matter holds far less. It contains about
$1.19\times10^{57}$ nucleons, and even at ten times $k_B$ per nucleon the entropy
would be near $10^{58}k_B$: nineteen orders of magnitude below the black hole.

### The significance

The principle changed what physicists expect a theory of quantum gravity to look
like. It is realised concretely, and conjecturally, by the AdS/CFT
correspondence, where a gravitational theory in the bulk is conjectured to be
exactly described by a theory on the boundary with one degree of freedom per
boundary area. It underlies the Ryu–Takayanagi prescription for entanglement
entropy, the reading of black-hole interiors as quantum error-correcting codes,
and the conjecture that entangled black holes are joined by wormholes.

Its status varies sharply by setting. In AdS/CFT special cases the bound is a
calculable statement. In cosmology, where the horizon is a de Sitter horizon and
no dual description is known, it remains a conjecture with suggestive support.

### The connections

**[223](#w223)**, the Bekenstein–Hawking entropy formula, is the evidence: it
supplies both the area law and the constant one quarter. **[256](#w256)**,
AdS/CFT, is the setting in which the principle becomes a calculable duality, with
the bulk reconstructed from boundary data. **[244](#w244)**, Boltzmann entropy,
supplies the quantity being bounded: the holographic statement is a ceiling on
the logarithm of a state count, which is why it can be written as a number of
bits per unit area.

### The reflection

The principle converts a claim about information into a claim about geometry. If
it holds, the number of bits a region can contain is a property of its boundary,
and the interior is derivative. The evidence is a set of independent calculations
that agree on the same constant, which is not a proof but is more than an
analogy.
