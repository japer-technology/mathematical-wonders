---
id: '017'
slug: quadratic-formula
title: Quadratic formula
part:
  numeral: II
  slug: algebra-combinatorics
  title: Algebra, Combinatorics & Discrete Structure
discipline: algebra and combinatorics
themes:
  - algebra
  - combinatorics
  - discrete-mathematics
expression:
  kind: math
  latex: x = (-b \pm \sqrt{b^{2}-4ac})/(2a)
  source: x = (-b ± √(b²-4ac))/(2a)
  confidence: high
  notes: []
symbols:
  - symbol: a
    meaning: the coefficient of x squared, required to be nonzero
    status: unverified
  - symbol: b
    meaning: the coefficient of the linear term
    status: unverified
  - symbol: c
    meaning: the constant term
    status: unverified
  - symbol: x
    meaning: the unknown whose two values the formula returns
    status: unverified
  - symbol: ±
    meaning: shorthand for two evaluations of the right-hand side, one with a plus and one with a minus
    status: unverified
  - symbol: b²−4ac
    meaning: the discriminant, whose sign decides whether the roots are real and distinct, repeated, or a conjugate pair
    status: unverified
  - symbol: √
    meaning: the principal square root, real when the discriminant is non-negative and complex otherwise
    status: unverified
connection: "three coefficients ↔ where a parabola crosses its axis"
payoff: "The shift that removes the linear term, plus the warning that the formula cancels digits when roots differ wildly"
connections:
  - '018'
  - '019'
  - '021'
sources: []
status: editorial-review
accessibility:
  spoken: x equals minus b plus or minus the square root of b squared minus four a c, all divided by two a, where a is not zero.
  equations:
    - alt: u squared equals b squared minus four a c, all divided by four a squared.
      note: result of shifting the unknown to the axis of symmetry
    - alt: x equals minus b over two a, plus or minus the square root of b squared minus four a c over two a.
      note: the formula after taking both square roots
  status: auto
editorial:
  imported: false
  word_count: 1293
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
    - the Babylonian material was checked against secondary accounts; tablet BM 13901 is a graduated course of quadratic problems from the Old Babylonian period, about 1800 to 1600 BCE, which matches the early second millennium BCE display; boyer2011 itself was not consulted page by page
    - al-Khwarizmi's treatise (Baghdad, c. 820) sorts quadratics into six cases with positive coefficients only, as the entry states; the recorded bibliography entry (alkhwarizmi820) marks its date approximate
    - Descartes's basis was set to descartes1637; La Geometrie (1637) introduces the notation for powers and the a, b, c and x, y, z conventions the entry credits to him
    - the derivations were recomputed and the three worked equations with their substitutions check out; the floating-point example returns minus 7.450580596923828 times ten to the minus nine against a true value near minus ten to the minus eight, an error of about a quarter as the entry claims
    - the numerical-conditioning paragraph should still be reviewed against a standard floating-point reference (goldberg1991 is already in the bibliography)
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

Write down any quadratic — $3x^2-5x+2$, say — and the formula returns both solutions
without a search. Nothing about the particular numbers is examined in advance: the
same symbols absorb every case, including the ones whose solutions are complex. That
universality is the first surprise. The second is that the formula announces what
kind of answer to expect before any root is computed, because the discriminant
decides whether the roots are real and distinct, real and repeated, or a conjugate
pair.

### The expression

The displayed expression is not an identity in $x$. It is a solution formula and a
compressed way of writing two equations at once: the sign $\pm$ tells the reader to
evaluate the right-hand side twice. Read that way, it asserts that $ax^2+bx+c=0$
has exactly the two solutions it names, provided $a\ne 0$.

The condition on $a$ is structural. If $a=0$ the equation is linear, with the single
solution $-c/b$, and the denominator vanishes. A second condition concerns the
square root: over the reals it exists only when $b^2-4ac\ge 0$, while over the
complex numbers it always exists. One string of symbols covers three regimes, and
the discriminant separates them.

### The meaning

The formula describes the shape of a parabola. Completing the square rewrites
$ax^2+bx+c$ as a constant times $(x+b/2a)^2$ plus a remainder, which puts the axis
of symmetry at $x=-b/2a$ and the vertex at the height the remainder records. The
roots, when they exist, sit on opposite sides of that axis at equal distances.

So two jobs are folded together. The term $-b/2a$ finds the centre; the term
$\sqrt{b^2-4ac}/2a$ measures how far the crossings lie from it. When the
discriminant is zero the distance is zero and the crossings merge into a tangency.
When it is negative there is no crossing, and the same distance, now imaginary,
records how far the vertex sits above the axis.

### The symbols

$a$, $b$ and $c$ are coefficients from a field in which $2a\ne 0$, which over the
reals or complex numbers follows from $a\ne 0$. The variable $x$ is the unknown, and
the formula returns values of $x$, not functions of $x$. The sign $\pm$ is shorthand
for two evaluations, not an arithmetic operation. The radical denotes the principal
square root: real and non-negative when the discriminant is, principal and complex
otherwise. The discriminant $b^2-4ac$ has no letter of its own in the expression,
which is why the front matter lists it separately.

### The discovery

Quadratic problems are older than algebra. Babylonian scribes solved them with
step-by-step word recipes, stated for particular numbers and checked by substitution,
on tablets usually dated to the early second millennium BCE. They are algorithms, not
formulas: they say which quantity to take, which to add, which root to extract, in an
order that works.

The symbolic formula arrives much later, and its history is a history of notation.
Al-Khwārizmī, writing in Baghdad in the ninth century, sorted quadratics into several
cases because his arithmetic did not admit negative coefficients; each case needed
its own recipe. One expression covering all cases requires a sign convention, a
symbol for the unknown and a general notation for powers — the apparatus Viète and
Descartes assembled in the sixteenth and seventeenth centuries. **The dating and
attribution here still await a check against the sources the entry names**, and so does the route by which
the $\pm$ form became standard.

### The insight

The equation contains $x$ twice, once squared and once linear, and that is the only
obstacle. Substituting $x=u-b/2a$ removes the linear term, because the two
contributions from the shift cancel. What remains is a pure square equal to a number:

$$
u^{2}=\frac{b^{2}-4ac}{4a^{2}}.
$$

The rest is forced. A square has two square roots, opposite in sign, and the $\pm$ is
that fact written down. The discriminant appears as the quantity under the root, and
its sign decides whether the two roots are real, coincident or imaginary.

This is why degree two is solvable by radicals: the shift removes the term of degree
one, and a square can be inverted by a root. A cubic has two lower terms to remove,
and its sixteenth-century solution needed a stranger manoeuvre.

### The demonstration

Start from $ax^2+bx+c=0$ with $a\ne 0$ and divide by $a$, giving
$x^2+(b/a)x+c/a=0$. Put $x=u-b/2a$. Expanding the shift gives
$u^2-(b/a)u+b^2/4a^2$; the linear terms cancel against $(b/a)u$, leaving the square
displayed above. Taking roots and shifting back,

$$
x=-\frac{b}{2a}\pm\frac{\sqrt{b^{2}-4ac}}{2a},
$$

which is the displayed formula with the fractions combined.

Three cases test it. First, $2x^2-7x+3=0$, where $a=2$, $b=-7$, $c=3$ and the
discriminant is $49-24=25$. The formula gives $x=(7\pm5)/4$, so $x=3$ or $x=1/2$.
Substitution confirms both: $2\cdot9-21+3=0$ and $2\cdot\frac14-\frac72+3=0$.

Second, $x^2+2x+5=0$, where the discriminant is $4-20=-16$ and its root is $4i$. The
formula gives $x=-1\pm2i$, and
$(-1+2i)^2+2(-1+2i)+5=(1-4i-4)+(-2+4i)+5=0$. The answers are conjugates, as real
coefficients require.

Third, $x^2-6x+9=0$, where the discriminant is $36-36=0$. The formula returns $x=3$
twice, and the quadratic is $(x-3)^2$. The three cases exhaust the possible signs of the
discriminant, and each produces the kind of root the meaning section predicted.

The derivation covers the general case as well. With $s=\sqrt{b^2-4ac}$ and
$r=(-b+s)/(2a)$, substitution gives
$ar^2+br=(b^2-2bs+s^2-2b^2+2bs)/(4a)=(s^2-b^2)/(4a)=-c$, since $s^2=b^2-4ac$. So
$ar^2+br+c=0$, and the same computation with $-s$ gives the other root.

### The significance

The discriminant became a standard classification tool, and the same quantity
reappears for binary quadratic forms and conics. The formula settled, for degree two,
the question of solvability by radicals; Abel and Ruffini later showed that degree
five is different in kind.

The third consequence is numerical and cuts against the formula’s reputation. When
$b^2$ greatly exceeds $4ac$ the roots differ enormously in size, and
$-b+\sqrt{b^2-4ac}$ subtracts nearly equal numbers. For $x^2+10^{8}x+1=0$ the smaller
root is close to $-10^{-8}$, but double precision returns $-7.45\times10^{-9}$, an
error of about a quarter. Computing the larger root first and taking the smaller from
the product $c/a$ repairs it. A closed form is exact on paper, not automatically
accurate in floating point.

### The connections

**[018](#w018)** reads the same two roots through their sum and product: the $\pm$
pair sums to $-b/a$ and multiplies to $c/a$. **[019](#w019)** guarantees that the
square root always has somewhere to live, because every complex polynomial splits
into linear factors. **[021](#w021)** uses this formula directly: the closed form of
a linear recurrence comes from solving its characteristic quadratic, and Fibonacci’s
growth rate is the larger root of $r^2=r+1$.

### The reflection

The formula is a decision procedure. Three coefficients in, a complete description of
the solution set out: two real roots, one repeated root, or a conjugate pair. Nothing
is left to check case by case, and nothing about the equation’s geometry is lost in
the translation. The price is that the procedure exists only because degree two is
small enough for a shift to remove the linear term; raise the degree and the same
ambition fails.
