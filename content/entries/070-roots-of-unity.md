---
id: '070'
slug: roots-of-unity
title: Roots of unity
part:
  numeral: V
  slug: complex-numbers
  title: Complex Numbers & Complex Analysis
discipline: complex analysis
themes:
- complex-numbers
- analysis
expression:
  kind: math
  latex: z^{n}=1
  source: zⁿ=1
  confidence: high
  notes: []
symbols:
  - symbol: z
    meaning: a complex number to be found, a candidate root
    status: verified
  - symbol: n
    meaning: a positive integer, the number of roots and the number of sides of the regular polygon
    status: verified
  - symbol: ζ
    meaning: the primitive root e to the power two pi i over n, whose powers list all the roots
    status: verified
  - symbol: k
    meaning: an integer index running from zero to n minus one
    status: verified
  - symbol: i
    meaning: the imaginary unit, with square equal to minus one
    status: verified
  - symbol: w
    meaning: the auxiliary quantity z plus one over z used to solve the fifth-degree case
    status: verified
connection: "the solutions of one polynomial ↔ the vertices of a regular polygon"
payoff: "The full catalogue of finite rotational symmetry from a single elementary equation, since every cyclic group appears among these polygons"
connections:
  - '069'
  - '081'
  - '169'
sources:
- gauss1801
- wantzel1837
status: editorial-review
accessibility:
  spoken: z to the power n equals one, and its solutions are the n equally spaced points of the unit circle.
  equations:
    - alt: The five fifth roots of unity are one, e to the power two pi i over five, e to the power four pi i over five, e to the power six pi i over five and e to the power eight pi i over five, and their sum is zero.
      note: describes the list of fifth roots
    - alt: With w equal to z plus one over z, the equation becomes w squared plus w minus one equals zero, so w is the golden ratio conjugate and the cosine of seventy-two degrees is the square root of five minus one, all over four.
      note: describes the reduction of the quintic case
  status: auto
editorial:
  imported: false
  word_count: 1280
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
  - the claim about Kummer's use of cyclotomic fields is standard history (Edwards 1977) but has no bibliography record; bib addition proposed (edwards1977)
  - spoken descriptions are machine-authored and need review by a screen-reader user
  - "verified 2026-11-27: Gauss's criterion located at articles 365-366 of the Disquisitiones (1801) via Anderson-Chahal-Top (Hardy-Ramanujan Journal 44, 2021) and DeTemple (Amer. Math. Monthly 98, 1991); Wantzel's converse at J. Math. Pures Appl. 2 (1837), 366-372; note that the Disquisitiones contains no full proof of the necessity (secondary account)"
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

An equation of degree $n$ is allowed $n$ solutions, and usually has fewer. The
equation $z^n=1$ has all $n$ of them, distinct, and they are not scattered. They
sit at equal angles on the unit circle, at the vertices of a regular $n$-gon. A
statement about polynomial roots therefore turns out to be a statement about
regular polygons, which is why the ancient problem of drawing a regular
seventeen-sided figure with ruler and compass was settled by an argument about
factors of $n$ rather than by any improvement in drawing instruments. The most
elementary equation in the subject carries the whole geometry of symmetry.

### The expression

$z^n=1$ is a polynomial equation in one complex unknown, with $n$ a positive
integer. Its solutions are the $n$-th roots of unity. Over the reals the count
depends on the parity of $n$: two roots when $n$ is even, one when $n$ is odd. Over
the complex numbers the count is always exactly $n$, and the reason is the
factorisation $z^n-1=(z-1)(z^{n-1}+\cdots+z+1)$ together with the fundamental
theorem of algebra: a degree $n$ polynomial has $n$ roots counted with
multiplicity, and here the roots are distinct because the derivative $nz^{n-1}$
does not vanish at any of them.

### The meaning

The roots of unity are a clock drawn in the plane. Number the hours $0$ to $n-1$,
put hour $k$ at angle $2\pi k/n$, and multiply two hours by adding them and
reducing modulo $n$. The set of roots is closed under multiplication, every
element has an inverse, and the identity sits at hour zero on the positive real
axis. In the language of algebra it is a cyclic group of order $n$; in the
language of geometry it is a regular polygon with a multiplication.

That double life is the point. Arithmetic modulo $n$ is usually met as a
combinatorial curiosity about remainders. Here it is a set of points that can be
added, rotated and drawn, and every fact about one description can be read in the
other. The catalogue is complete: a rotation repeats after finitely many steps
exactly when it turns through a whole-number fraction of a full circle, and
every such rotation is a power of one of these roots. All the finite rotational
symmetry in the plane is on display here.

### The symbols

$z$ is the unknown, a complex number. $n$ is a positive integer, and it plays
three roles at once: the degree of the polynomial, the number of roots, and the
number of sides of the polygon. The letter $\zeta$ denotes the primitive root
$e^{2\pi i/n}$, the root at the smallest positive angle, and every other root is a
power $\zeta^k$ with $k$ from $0$ to $n-1$. $k$ is that integer index. $i$ is the
imaginary unit. In the worked example $w$ stands for the auxiliary quantity
$z+z^{-1}$, which lowers the degree of the equation.

### The discovery

The equation and its geometric solution were understood in the eighteenth century
as a consequence of De Moivre’s theorem, but the depth of the subject became
visible with Gauss. In the *Disquisitiones Arithmeticae* of 1801 he analysed the
cyclotomic equation, showed that the regular seventeen-sided polygon is
constructible, and stated the general condition: $n$ must be a power of two times
a product of distinct Fermat primes. Gauss proved that the condition suffices.
The converse, that no other $n$ works, was supplied by Pierre Wantzel in 1837.

The word cyclotomic means circle-cutting, and the name records the original
application. The dates above are conventional and need primary-source checking
for this entry.

### The insight

The roots of unity are the kernel of the map that sends an angle to a point,
$\theta\mapsto e^{i\theta}$, from the additive group of angles to the
multiplicative group of the circle. Asking which points return to $1$ after $n$
steps is asking which angles are whole fractions of a full turn. There are exactly
$n$ of them, and they are equally spaced because the map is a covering of the
circle by the line.

That description yields the relation that does most of the work downstream: the
sum $\zeta^{0}+\zeta^{j}+\zeta^{2j}+\cdots+\zeta^{(n-1)j}$ equals $n$ when $n$
divides $j$, and equals $0$ otherwise. The proof is a geometric series: multiply
the sum by $\zeta^j$ and it reproduces itself, so either $\zeta^j=1$ or the sum
vanishes. This is a filter, and it is the reason a discrete Fourier transform can
separate frequencies at all.

### The demonstration

Take $n=5$ and $\zeta=e^{2\pi i/5}$. The five roots are the powers
$\zeta^0,\ldots,\zeta^4$, and their coordinates are

$$
1,\quad 0.3090\pm0.9511i,\quad -0.8090\pm0.5878i,
$$

to four decimal places. They are the vertices of a regular pentagon, and their
sum is zero.

To see why the sum vanishes without computing it, note that multiplying the sum
by $\zeta$ permutes the five terms, so $\zeta S=S$ and $(1-\zeta)S=0$; since
$\zeta\ne1$, $S=0$. The same argument gives the filter relation above.

The pentagon’s geometry can be extracted exactly. Since $z^5-1=(z-1)(z^4+z^3+z^2+z+1)$,
each root other than $1$ satisfies the quartic. Divide it by $z^2$ and set
$w=z+z^{-1}$:

$$
w^2+w-1=0,\qquad\text{so}\qquad w=\frac{-1+\sqrt{5}}{2}.
$$

But $w=z+z^{-1}=2\cos(2\pi/5)$ for the root at the smallest angle. Hence
$\cos72^\circ=(\sqrt{5}-1)/4\approx0.30902$, which is exactly the horizontal
coordinate computed above. The golden ratio has appeared inside a pentagon, as it
must, and it came out of dividing a polynomial rather than measuring a drawing.

### The significance

Three consequences follow. First, the roots of unity give the discrete Fourier
transform its basis: the transform of a list of $n$ numbers
is its projection onto the $n$ equally spaced directions $\zeta^k$, and the filter
relation is what makes the transform invertible. Audio codecs and spectrum
analysers run on that fact.

Second, cyclotomic polynomials decide constructibility. The irreducibility of
$z^4+z^3+z^2+z+1$ over the rationals fixes the arithmetic of the pentagon: the
field generated by one fifth root has degree four, a power of two, and its real
part has degree two. The same count for $n=17$ is why Gauss could draw a
seventeen-sided figure and the Greeks could not.

Third, adjoining roots of unity to the rationals produces the cyclotomic fields,
the setting in which Kummer attacked Fermat’s last theorem and in which a large
part of algebraic number theory was built.

### The connections

**[069](#w069)**, De Moivre’s theorem, is what produces the roots: multiply an
angle by $n$ and ask when the result is a whole turn. **[081](#w081)**, modular
arithmetic, is the same structure seen as remainders, since the exponent $k$ is
only defined modulo $n$. **[169](#w169)**, the fast Fourier transform, is the
algorithm that exploits this set of points to turn a sum of $n^2$ terms into about
$n\log n$ operations.

### The reflection

The roots of unity are what a clock looks like when it is drawn in the plane. The
equation $z^n=1$ is trivial to write and contains the arithmetic of remainders,
the geometry of regular polygons and the basis of harmonic analysis, because all
three are the same cyclic group wearing different clothes. Nothing about the
equation changed when the complex numbers arrived; what arrived was a place to
draw its solutions.
