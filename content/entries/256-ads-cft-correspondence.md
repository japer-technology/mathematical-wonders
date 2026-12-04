---
id: '256'
slug: ads-cft-correspondence
title: AdS/CFT correspondence
part:
  numeral: XVI
  slug: entropy-emergence
  title: Entropy, Emergence, Life & Frontiers
discipline: theoretical physics
themes:
  - holography
  - gravity
  - quantum-field-theory
expression:
  kind: math
  latex: '\left\langle\exp\left(\int J\,\mathcal{O}\right)\right\rangle_{\text{CFT}} = Z_{\text{AdS}}[\,\phi\to J\,]'
  source: 'gravity in AdS ↔ conformal quantum field theory on its boundary'
  confidence: high
  notes:
    - the author’s line is verbal; the editor has rendered the dictionary that the verbal statement names (Gubser–Klebanov–Polyakov and Witten, 1998)
    - this relation is a conjectured duality in its most studied cases, not a theorem
symbols:
  - symbol: AdS
    meaning: anti-de Sitter space, a maximally symmetric spacetime with negative cosmological constant
    status: verified
  - symbol: CFT
    meaning: conformal field theory, a quantum field theory invariant under changes of scale
    status: verified
  - symbol: J
    meaning: a source coupled to the boundary operator O; also the boundary value of the bulk field
    status: unverified
  - symbol: 𝒪
    meaning: an operator in the conformal field theory
    status: unverified
  - symbol: φ
    meaning: a field in the bulk whose boundary limit is the source J
    status: unverified
  - symbol: Z_AdS
    meaning: the gravitational partition function with prescribed boundary data
    status: unverified
connection: "gravity ↔ quantum field theory"
payoff: "How a conjectured equivalence between gravity and a boundary field theory becomes a calculable laboratory, though not one describing our universe"
connections:
  - '223'
  - '236'
  - '255'
sources:
  - maldacena1998
  - gubser1998
  - witten1998
  - thooft1974
  - susskind1995
  - ryutakayanagi2006
  - kss2005
status: editorial-review
accessibility:
  spoken: >-
    The expectation value, in a conformal field theory, of the exponential of the
    integral of the source J times the operator O, equals the gravitational
    partition function in anti-de Sitter space with the bulk field approaching J
    at the boundary.
  equations:
    - alt: "S is of order r cubed over G five, which is of order N squared times r over R cubed"
      note: describes the additional display inside this entry
  status: auto
editorial:
  imported: false
  word_count: 1149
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
    - mathematical review by the author not yet recorded
    - the duality is a conjecture; the text says so, but the strength of evidence should be reviewed before publication
    - parameter conventions differ between papers; the relations quoted here are stated up to conventional factors
    - "no figure yet: a boundary-versus-bulk diagram would carry most of this entry’s argument"
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
---

### The wonder

Two theories that appear to share nothing — a theory of gravity in a curved
space of one higher dimension, and a quantum field theory with no gravity at all
living on its edge — are conjectured to be two descriptions of the same thing.
Change the question in one and, if the conjecture holds, the answer arrives in
the other, translated by a dictionary. The correspondence is not proved: it has
passed many checks and has no known counterexample, but it remains a conjecture.
If it is right, space itself is not fundamental. It is what a certain kind of
quantum entanglement looks like from far away.

### The expression

The left side is a quantum field theory calculation: the generating functional
of correlation functions, with a source $J$ coupled to an operator
$\mathcal{O}$. The right side is a gravitational one: the partition function of
a theory in anti-de Sitter space, computed with a bulk field $\phi$ whose value
at the boundary is $J$. The equality says the two calculations always agree.

### The meaning

The boundary of anti-de Sitter space is where the dictionary is read. For every
field in the bulk there is a corresponding operator on the boundary; for every
boundary condition there is a source. A gravitational calculation that is hard
in the bulk becomes a field-theory calculation that is easy on the boundary, or
the other way round, depending on the regime.

The correspondence is a duality, not an approximation: in its best-studied case
the two descriptions are supposed to be *exactly* equivalent, with no
information lost in either direction. When one side is hard, the other is
usually tractable. That trade is why the idea became a tool.

### The symbols

AdS is anti-de Sitter space, a spacetime with constant negative curvature: the
hyperbolic analogue of a sphere, with a timelike direction. A CFT is a conformal
field theory, one whose physics looks the same at every length scale. $J$ is a
source — an external knob coupled to an operator $\mathcal{O}$ — and also, on the
gravity side, the boundary value of a bulk field $\phi$. $Z$ is a partition
function: the sum over all configurations, weighted by their action, from which
all correlation functions follow.

### The discovery

The idea has a prehistory in a technical observation. In 1974 Gerard 't Hooft
noticed that gauge theories with many colours simplify when the number of colours
$N$ is taken to be large: the Feynman diagrams arrange themselves into surfaces,
as if the theory were made of strings. For two decades this was a suggestive
resemblance without a space for the strings to live in.

Juan Maldacena supplied the space in late 1997. His proposal: type IIB string
theory on the product of five-dimensional anti-de Sitter space and a
five-sphere is dual to four-dimensional $\mathcal{N}=4$ supersymmetric
Yang–Mills theory with gauge group $SU(N)$. The two parameters line up. The
't Hooft coupling $\lambda=g_{YM}^{2}N$ is related to the curvature radius $R$ in
string units by $\lambda=R^{4}/\ell_{s}^{4}$, and the string coupling $g_{s}$ is
proportional to $1/N$, up to conventional factors. Strong coupling on one side is
weak curvature on the other — precisely the regime where each description is
most useful.

Two papers followed within months, by Gubser, Klebanov and Polyakov, and by
Witten, turning the proposal into the working dictionary displayed above. The
holographic principle it realises had already been articulated by 't Hooft and by
Susskind, following Bekenstein and Hawking’s discovery that a black hole’s
entropy grows with its surface area rather than its volume.

### The insight

The entropy of a region of space, in a theory with gravity, appears to scale
with the area of its boundary rather than with its volume. If that is true, the
interior cannot contain independent degrees of freedom for every point: its
contents are already encoded on the edge, one bit per Planck area. A
higher-dimensional world of gravity would then be a projection of a
lower-dimensional world without it.

AdS/CFT is the concrete realisation of that idea. The boundary CFT lives in one
dimension fewer, has no gravity in its own right, and yet reproduces every
gravitational question asked in the bulk. The radial direction of AdS turns out
to behave like an energy scale in the CFT: moving inward is moving to the
infrared.

### The demonstration

The entropy count is the cleanest order-of-magnitude test. In five dimensions the
Bekenstein–Hawking entropy of a black hole is
$S=A/(4G_{5})$, with $A$ the horizon area. For a large black hole in AdS the
horizon is a three-sphere of radius $r\gg R$, so $A\sim r^{3}$.

Einstein’s equations in five dimensions give $1/G_{5}\sim N^{2}/R^{3}$, so
$$
S \sim \frac{r^{3}}{G_{5}} \sim N^{2}\left(\frac{r}{R}\right)^{3}.
$$

On the boundary, a conformal field theory with $N^{2}$ degrees of freedom at
temperature $T\sim r/R^{2}$ has entropy $S\sim N^{2}(RT)^{3}$. The two
expressions agree, and they agree because the degrees of freedom match: the
black hole’s area is counting the field theory’s microstates.

This is a consistency check, not a proof. But it is a check in a regime where
neither side is under computational control, which is why it carries weight.

### The significance

The correspondence became a tool for problems that resisted direct attack. It
supplied the first calculable model of a strongly coupled quantum fluid, and from
it came the conjecture that the ratio of shear viscosity to entropy density has a
lower bound of $\hbar/(4\pi k_{B})$ for a wide class of theories — a conjecture
since qualified by counterexamples, but productive. It gave a geometric account
of entanglement entropy through the Ryu–Takayanagi prescription, in which the
entanglement between two regions is computed by the area of a minimal surface in
the bulk. It reframed the black hole information problem as a question about
quantum error correction.

Its limits are as important as its reach. The correspondence is best established
in supersymmetric and large-$N$ settings; there is no general proof, and no
derivation of the dictionary from first principles. Anti-de Sitter space has a
negative cosmological constant, whereas our universe appears to have a small
positive one. Whether a comparable duality holds for de Sitter space — let alone
for the world we inhabit — is open. Treating the correspondence as established
physics of our universe would be a mistake; treating it as a laboratory in which
quantum gravity can be calculated is not.

### The connections

**[223](#w223)**, the Bekenstein–Hawking entropy formula, is the observation this
entry explains. **[255](#w255)** states the holographic principle in general
form. **[236](#w236)**, the Feynman path integral, is the calculational object
appearing on both sides of the equality: one integral over geometries, one over
field configurations, evaluated for the same boundary data.

### The reflection

The correspondence is the most radical instance of the pattern this book keeps
returning to: two apparently different objects turning out to be one object
described twice. What makes it radical is the direction of the reduction. Earlier
entries identified a hidden sameness inside mathematics. This one suggests that
the dimensionality of space may itself be a feature of a description rather than
a fact about the world — and that a theory with gravity can be, in full, a theory
without it.
