---
id: 048
slug: constructible-numbers
title: Constructible numbers
part:
  numeral: III
  slug: geometry-trigonometry
  title: Geometry & Trigonometry
discipline: geometry
themes:
- geometry
- trigonometry
expression:
  kind: math
  latex: 'x\ \text{constructible}\iff[\mathbb{Q}(x):\mathbb{Q}]=2^{k}'
  source: straightedge-and-compass ⇔ field operations + square roots
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: ℚ
    meaning: the field of rational numbers, the starting point once a unit length is fixed
    status: unverified
  - symbol: F
    meaning: a field obtained from the rationals by adjoining finitely many square roots
    status: unverified
  - symbol: F(√a)
    meaning: the field F with the square root of a adjoined, a quadratic extension when a is not already a square in F
    status: unverified
  - symbol: '[K:ℚ]'
    meaning: the degree of the field K over the rationals, its dimension as a vector space
    status: unverified
  - symbol: c
    meaning: the abbreviation for the cosine of twenty degrees in the trisection argument
    status: unverified
connection: "ruler-and-compass drawing ↔ a tower of square roots"
connections:
  - '033'
  - '041'
  - '038'
sources: []
status: draft
accessibility:
  spoken: A length can be constructed with straightedge and compass exactly when it can be obtained from the rational numbers by addition, subtraction, multiplication, division and the taking of square roots.
  equations:
    - alt: Each step of the tower at most doubles the degree, so after m steps the degree over the rationals is at most two to the power m.
      note: the tower bound on the degree of a constructible field
    - alt: Four c cubed minus three c equals one half, which rearranges to eight c cubed minus six c minus one equals zero.
      note: the cubic satisfied by the cosine of twenty degrees
  status: auto
editorial:
  imported: false
  word_count: 1145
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
    - the attributions to Wantzel, Gauss and Lindemann need checking against the original papers before publication
    - the demonstration infers irreducibility from a finite rational-root check; an algebra reviewer should confirm that step and the degree bookkeeping
    - the sources behind the dating and attribution are recorded in research/references.bib, but the claims have not yet been checked against them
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

Three construction problems were posed in Greek antiquity and stayed open for
more than two thousand years: trisecting a general angle, doubling a cube, and
building a square equal in area to a given circle. Each asks for a finite
procedure with two tools, and each resisted everyone who tried. The resolution is
a translation rather than a trick. A straightedge draws lines and a compass draws
circles, and every point produced has coordinates obtainable from the starting
numbers by arithmetic and square roots; nothing else is reachable. Once that is
seen, an impossibility becomes a statement about the degree of one algebraic
number.

### The expression

The expression is a biconditional between two descriptions of one set of
numbers. On the left is a class of lengths: those produced from a given unit
segment by finitely many operations with an unmarked straightedge and a
collapsing compass. On the right is a class of real numbers: the smallest field
containing the rationals and closed under square roots of its positive elements.

The claim is that the classes coincide — every constructible length has
coordinates in that field, and every element of the field occurs as a
constructible length. The construction must use finitely many steps, and the
radicands must be non-negative, since only real lengths are at issue. The
correspondence is exact, not an approximation.

### The meaning

A construction is a computation that leaves marks on paper. The ruler contributes
addition, subtraction and the solution of linear equations; the compass
contributes one quadratic step at a time. Read that way, the plane has a
skeleton. The constructible points are dense in it and still form a countable
set, and the numbers attached to them are a thin subfield of the reals. It
contains $\sqrt{2}$ and $\sqrt{2+\sqrt{2}}$, but not $\sqrt[3]{2}$, and not
$\pi$. Geometric reach is not a matter of patience or precision: it is a matter
of how many square roots deep the answer lies.

### The symbols

$\mathbb{Q}$ is the field of rational numbers, the starting point once a unit
length is fixed. $F$ is a field obtained from $\mathbb{Q}$ by adjoining finitely
many square roots; $F(\sqrt{a})$ means $F$ with $\sqrt{a}$ adjoined, a quadratic
extension when $a$ is not already a square in $F$. A tower is a chain
$\mathbb{Q}=F_0\subset F_1\subset\cdots\subset F_m$ in which every step is
quadratic. The degree $[K:\mathbb{Q}]$ is the dimension of $K$ as a vector space
over $\mathbb{Q}$, and it multiplies along a tower. A number is constructible
when it lies in the top field of some tower. In the demonstration, $c$ abbreviates
$\cos 20^{\circ}$.

### The discovery

The algebraic criterion came from Pierre Wantzel in 1837. He proved that doubling
the cube and trisecting a general angle are impossible, and supplied the converse
half of Gauss’s criterion for constructible regular polygons; Gauss had shown in
1796 that the 17-sided polygon can be built. Wantzel worked with irreducible
equations rather than fields; the vocabulary of extensions and degrees is later,
and the modern statement translates his argument into a language that did not yet
exist. The circle was settled separately, by Lindemann in 1882, when he proved
that $\pi$ is transcendental: a stronger fact than non-constructibility, and one
that no degree count could deliver.

### The insight

One step of a construction adds at most a square root, and that is the whole
mechanism. A new point is an intersection of two lines, a line and a circle, or
two circles. Two lines give a linear system. A line and a circle give a quadratic,
since substituting the line’s equation into the circle’s leaves a quadratic in
one variable. Two circles look worse, since each equation is quadratic in both
variables — until the equations are subtracted, when the squared terms cancel
and leave a line. Every step therefore takes coordinates in a field $F$ to
coordinates in $F(\sqrt{a})$ for some $a\in F$.

$$
[F_{j+1}:F_j] \le 2 \quad\text{for each step,}\qquad\text{so}\qquad
[F_m:\mathbb{Q}] \le 2^{m}.
$$

After $m$ steps the coordinates lie in a field of degree at most $2^m$ over
$\mathbb{Q}$. The test is one-directional: a degree that is not a power of two
rules construction out, while a degree that is a power of two does not by itself
guarantee a route, since the intermediate fields must also form a tower of
quadratics.

### The demonstration

Two steps carry the argument.

The first is the reduction the insight relies on. Take the circles
$x^2+y^2=25$ and $(x-4)^2+y^2=9$. Subtracting the second from the first cancels
$y^2$ and leaves $x^2-(x-4)^2=16$, which is $8x-16=16$, so $x=4$. Substituting
back gives $y^2=9$, and the intersections are $(4,3)$ and $(4,-3)$. Two
quadratics became one linear equation and one quadratic, which is what the
subtraction buys.

The second is the trisection. To trisect an angle $\theta$ is to construct
$\cos(\theta/3)$ from $\cos\theta$; for $\theta=60^{\circ}$ the target is
$c=\cos 20^{\circ}$. The triple-angle identity gives
$\cos 3\phi=4\cos^{3}\phi-3\cos\phi$, so with $\phi=20^{\circ}$,

$$
4c^{3}-3c=\tfrac{1}{2},
$$

that is $8c^{3}-6c-1=0$. A rational root would have to be one of $\pm 1$,
$\pm 1/2$, $\pm 1/4$, $\pm 1/8$; the eight values give $1$, $-3$, $-3$, $1$,
$-19/8$, $3/8$, $-111/64$ and $-17/64$, and none is zero. So the cubic is
irreducible over $\mathbb{Q}$, and $[\mathbb{Q}(c):\mathbb{Q}]=3$, which is not a
power of two. The angle of $60^{\circ}$ cannot be trisected. The same count
settles the cube: $\sqrt[3]{2}$ satisfies $x^3-2=0$, irreducible by
Eisenstein’s criterion at the prime $2$, so its degree is $3$.

### The significance

The criterion turned a list of failed constructions into a theorem with a one-line
test. It gave the exact list of constructible regular polygons: $n$ must be a
power of two times a product of distinct Fermat primes, admitting the 17-gon and
the 257-gon, excluding the 7-gon and the 9-gon. It also produced the first proofs
that particular numbers cannot be reached at all, at a time when “impossible”
usually meant “not yet done”. The pattern recurs in the Abel–Ruffini theorem,
where the general quintic is ruled out by a symmetry group too large for
radicals; Galois theory generalises the argument that starts here.

### The connections

**[033](#w033)** supplies the first non-rational constructible number: $\sqrt{2}$
is the diagonal of the unit square, and every later step generalises that one.
**[041](#w041)** gives the angle-addition formulas, whose specialisation to
$3\phi$ turns trisection into a cubic and is where the degree $3$ enters.
**[038](#w038)** makes the quadrature precise: a square equal in area to a circle
of radius one has side $\sqrt{\pi}$, and Lindemann’s theorem rules out
constructing it.

### The reflection

The boundary is not a limit on ingenuity but a property of the tools. A compass
solves quadratics and nothing higher, so the constructible numbers are exactly
those reachable by square roots, and a problem needing a cube root is not
difficult but impossible. That distinction, between hard and ruled out, is what
the nineteenth century added to geometry.
