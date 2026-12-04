---
id: '142'
slug: knot-invariants
title: Knot invariants
part:
  numeral: IX
  slug: topology
  title: Topology & Deep Geometry
discipline: topology
themes:
  - topology
  - geometry
  - invariants
expression:
  kind: math
  latex: 'K\sim K''\ \Rightarrow\ V_K(t)=V_{K''}(t)'
  source: knot → algebraic or polynomial data
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: K
    meaning: a knot, taken as an ambient isotopy class of embeddings of the circle in three-space
    status: unverified
  - symbol: S^1
    meaning: the circle that is embedded to form the knot
    status: unverified
  - symbol: S^3
    meaning: the three-sphere, the compact space containing the knot, equivalently three-space with one point at infinity added
    status: unverified
  - symbol: Δ(t)
    meaning: the Alexander polynomial, the invariant computed in the demonstration
    status: unverified
  - symbol: V(t)
    meaning: the Jones polynomial, the invariant that separates a knot from its mirror image
    status: unverified
  - symbol: w
    meaning: the writhe, the signed count of crossings of an oriented diagram
    status: unverified
  - symbol: R_1, R_2, R_3
    meaning: the three Reidemeister moves, the local diagram changes that generate knot equivalence
    status: unverified
connection: "a tangled loop ↔ a polynomial that no deformation can alter"
payoff: "A polynomial that certifies two knots as different whenever their values disagree"
connections:
  - '137'
  - '138'
  - '140'
sources: []
status: editorial-review
accessibility:
  spoken: A knot is assigned algebraic or polynomial data that stays the same under every continuous deformation of the knot.
  equations:
    - alt: The Alexander polynomial of a positive crossing minus that of a negative crossing equals t to the half minus t to the minus half, multiplied by the polynomial of the diagram with that crossing smoothed away.
      note: the skein relation used in the demonstration
    - alt: Delta of the trefoil equals one plus the square of t to the half minus t to the minus half, which works out as t minus one plus t to the minus one.
      note: the value obtained by two applications of the skein relation
  status: auto
editorial:
  imported: false
  word_count: 1101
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
    - the attribution of the knot tables to Tait and Little is verified against their published tables (Tait 1877, Trans. Roy. Soc. Edin. 28; Little 1885, Trans. Connecticut Acad. Sci. 18) but the primary sources are recorded in research/references.bib (added 2026-11-27)
    - the HOMFLY polynomial is verified as a joint 1985 publication of four independent groups (Freyd–Yetter, Hoste, Lickorish–Millett, Ocneanu; Bull. Amer. Math. Soc. 12, 239–246) but has no recorded source in research/references.bib
    - whether the Jones polynomial detects the unknot remains open (checked against Dasbach–Hougardy 1997 and the Ohtsuki problem list); a citable survey should be recorded in research/references.bib before publication
    - the claims were checked against the recorded sources on 2026-11-27; bases for Reidemeister and for claims c1, c2, c5 and c6 remain unrecorded pending bibliography proposals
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

A knot has no marked point and no preferred direction, so nothing about it can
be measured directly. Pull here, slacken there, and the tangle rearranges
itself. The question is whether it can be rearranged into a plain circle. For
the trefoil it cannot, and no amount of pulling will show that.

What shows it is a polynomial that comes out the same from every diagram of
the knot and different for the unknot. Invariants of this kind are the only
general proof technique knot theory has.

### The expression

The source line is a schema, not an equation: it says that to a knot one
assigns algebraic or polynomial data. Two things must be in place before it
becomes a proposition. The domain is the set of knots, meaning ambient isotopy
classes of tame embeddings of a circle into three-space. Tame excludes curves
infinitely tangled at a point; isotopy allows continuous deformation that
never passes the curve through itself. The codomain is an algebraic object: a
Laurent polynomial, a group, an integer, a graded vector space.

Each concrete invariant is a separate theorem: a function defined on classes,
so that two diagrams of one knot receive the same value. None is usually
claimed to be injective.

### The meaning

An invariant is a fingerprint that a deformation cannot smudge. The trade is
deliberate: the equivalence problem is geometric and infinite, while the
codomain is finite data a machine can handle. Two knots with different
fingerprints are certainly different. Two with the same fingerprint may still
differ, so an invariant proves inequality and never equality, unless it is
complete — and almost none are.

A second design constraint is computability. One wants to read the invariant
off a diagram, a finite drawing with over- and under-crossings marked. A rule
stated at the level of diagrams is usable; a definition that refers only to
the embedding often is not.

### The symbols

$K$ is a knot, an ambient isotopy class of embeddings $S^1\to S^3$, where
$S^1$ is the circle and $S^3$ is the three-sphere. A diagram is a projection
of $K$ with crossing data, and $R_1$, $R_2$, $R_3$ are the three Reidemeister
moves. $\Delta(t)$ is the Alexander polynomial and $V(t)$ the Jones
polynomial, both Laurent polynomials in one variable. $w$ is the writhe, the
signed count of crossings in an oriented diagram.

### The discovery

Knot tabulation began as physics. Tait and Little, working in the 1870s and
1880s on Kelvin’s vortex theory of atoms, in which atoms were knotted tubes of
ether, drew up tables of knots by crossing number. The tables outlived the
theory that prompted them.

The first true invariant came from Alexander in 1928: a polynomial computable
from any diagram. Jones found a second and quite different one in 1984, from a
trace in operator algebras, and within a year several groups had generalised
it, in a result known by the initials of six of the authors. Quantum groups
reinterpreted both, and Khovanov’s construction in 2000 made the Jones
polynomial the shadow of a homology theory. These dates were checked against the recorded works on 2026-11-27 and stand.

### The insight

Reidemeister’s lemma is what makes diagram-level invariants possible. Two
diagrams represent the same knot exactly when one can be turned into the other
by a sequence of three local moves together with deformations of the plane. A
move alters the picture only inside a small disc. So a quantity computed from
a diagram is an invariant precisely when the three moves leave it unchanged,
and that is a finite check on three small patterns.

The second idea is the skein relation. One relates three diagrams that differ
inside a single disc: a positive crossing, a negative crossing, and the
smoothing that removes it. A linear relation among the three, with a
normalisation on the unknot, determines the invariant by recursion on the
number of crossings. The polynomial is pinned down by local data, and
computing it becomes algebra.

### The demonstration

Compute the Alexander polynomial of the trefoil from the skein relation

$$
\Delta(L_+)-\Delta(L_-)=\bigl(t^{1/2}-t^{-1/2}\bigr)\Delta(L_0),
$$

normalised by $\Delta=1$ on the unknot, with $\Delta=0$ on a two-component
split link.

Change one crossing of the trefoil and the result is the unknot; smooth that
crossing instead and the result is the Hopf link. Hence
$\Delta(\text{trefoil})-1=(t^{1/2}-t^{-1/2})\Delta(\text{Hopf})$. For the Hopf
link, changing a crossing gives the two-component unlink and smoothing gives
the unknot, so $\Delta(\text{Hopf})=(t^{1/2}-t^{-1/2})$. Substituting,

$$
\Delta(\text{trefoil})=1+\bigl(t^{1/2}-t^{-1/2}\bigr)^2=t-1+t^{-1}.
$$

The unknot has $\Delta=1$, and $t-1+t^{-1}$ is not $1$ nor any unit multiple
$\pm t^k$ of it. So the two knots differ, and the trefoil cannot be untied.
That is a proof, not an illustration.

Two checks on the arithmetic. At $t=1$ the value is
$1-1+1=1$, as it must be for any knot, and at $t=-1$ it is $-3$, whose
absolute value is the trefoil’s determinant, $3$.

Now the limitation. Replacing $t$ by $t^{-1}$ leaves $t-1+t^{-1}$ unchanged,
and that substitution is exactly what mirror imaging does to the polynomial.
The Alexander polynomial therefore cannot separate the trefoil from its mirror
image. The Jones polynomial can: in one common normalisation the trefoil gives
$-t^{-4}+t^{-3}+t^{-1}$ and its mirror gives $-t^{4}+t^{3}+t$. Two invariants,
two different resolutions of the same knot.

### The significance

The immediate use is tabulation. The list of knots up to sixteen crossings,
1,701,936 of them, was compiled in the 1990s with polynomial invariants doing
the work of spotting duplicates. In physics the Jones polynomial turned out to
be a partition function of a statistical model and, in Witten’s 1989 account,
an expectation value in a three-dimensional gauge theory, which made it the
model case of a topological quantum field theory.

In biology the same algebra measures knotted circular DNA. A topoisomerase
changes the knot type of a closed loop, and the change is detected by a
polynomial, not by looking. One question remains open: whether the Jones
polynomial detects the unknot. No proof is known, and a failure would be as
informative as a proof.

### The connections

**[137](#w137)** constructs the fundamental group, and its knot-theoretic
form, the knot group, predates both polynomials: the trefoil’s group has the
presentation $\langle x,y\mid x^2=y^3\rangle$, which the unknot’s does not.
**[138](#w138)** develops homology, which supplies the Alexander
polynomial through the infinite cyclic cover and, in Khovanov’s version,
refines the Jones polynomial into graded groups rather than a single
polynomial. **[140](#w140)**, Poincaré duality, is at work in the Seifert
surface, whose linking form on the first homology gives the matrix from which
the Alexander polynomial is read.

### The reflection

An invariant is a decision procedure that answers only one way. Equal values
prove nothing; unequal values settle the matter. Knot theory is built on that
asymmetry. The trefoil is proved knotted by an accident of a Laurent
polynomial, and a polynomial’s failure to separate two knots becomes a
question in its own right rather than a defect of the method.
