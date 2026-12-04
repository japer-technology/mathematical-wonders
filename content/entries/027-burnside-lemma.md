---
id: '027'
slug: burnside-lemma
title: Burnside’s lemma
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
  kind: mixed
  latex: \#\text{orbits} = (1/|G|) \sum _{g} |\operatorname{Fix} (g)|
  source: '#orbits = (1/|G|) Σ_g |Fix(g)|'
  confidence: medium
  notes:
  - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: G
    meaning: the finite group of symmetries acting on the objects
    status: unverified
  - symbol: '|G|'
    meaning: the order of the group, the number of its elements
    status: unverified
  - symbol: g
    meaning: an element of the group, ranging over all of them in the sum
    status: unverified
  - symbol: Fix(g)
    meaning: the subset of objects left unchanged by g
    status: unverified
  - symbol: '#orbits'
    meaning: the number of orbits of the action
    status: unverified
  - symbol: X
    meaning: the finite set of objects on which the group acts
    status: unverified
connection: symmetry operations ↔ genuinely distinct arrangements
payoff: "The double-count showing why the average number of fixed points counts orbits, making 'essentially different' computable"
connections:
  - 028
  - '114'
  - '116'
sources: []
status: editorial-review
accessibility:
  spoken: The number of distinct arrangements equals the average, taken over all symmetries, of the number of arrangements that each symmetry leaves unchanged.
  equations:
  - alt: Seven hundred and twenty-nine plus six times twenty-seven plus three times eighty-one plus eight times nine plus six times twenty-seven, all divided by twenty-four, equals one thousand three hundred and sixty-eight divided by twenty-four, which equals fifty-seven.
    note: the cube colouring average over the 24 rotations
  equations:
    - alt: "The worked Burnside count: seven hundred and twenty-nine plus six times twenty-seven plus three times eighty-one plus eight times nine plus six times twenty-seven, all over twenty-four, equals thirteen sixty-eight over twenty-four, which is fifty-seven."
  status: auto
editorial:
  imported: false
  word_count: 1067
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
  - the Burnside, Frobenius and Cauchy attributions are checked against the secondary literature; the Cauchy 1845 memoir remains outside the bibliography (now recorded in the bibliography as cauchy1845)
  - the conjugation action that yields the class count is described but not worked through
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

Paint each face of a cube one of three colours: held still, the cube can be
painted in 729 ways. Allow it to be turned, and most of those paintings become
the same object seen from a different angle, so the question is how many
genuinely different cubes there are. The naive answer, 729 divided by the 24
rotations, is 30.375, which is not a whole number, and the failure is
informative.

The rotations do not act equally on every colouring. A cube painted one colour
throughout is fixed by all 24 rotations, while a cube with six different
colours is fixed by none but the identity. Burnside’s lemma replaces the
division by a weighted average, and the average comes out exact.

### The expression

$\#\text{orbits}=(1/|G|)\sum_g|\operatorname{Fix}(g)|$ is a theorem about a
finite group $G$ acting on a finite set $X$. The group is the collection of
symmetries, the set is the collection of objects being classified, and an
orbit is a class of objects that the group carries into one another.
$\operatorname{Fix}(g)$ is the subset of $X$ that $g$ leaves unchanged.

The sum runs over the elements of the group, not over the orbits or the
objects, and the total is divided by the order of the group. The name calls it
a lemma; the content is a theorem, and it is a short corollary of the
orbit–stabiliser theorem. The hypotheses are that $G$ and $X$ are finite and
that the action is a genuine action, so the identity fixes everything and
composition behaves.

### The meaning

The formula is an average of symmetry, not an average of objects. Each group
element contributes the number of objects it cannot tell apart; the identity
contributes all of $X$, and the other elements contribute less. Dividing by
$|G|$ turns the total into a mean, and the mean equals the number of orbits
exactly.

There are two ways to count the pairs $(g,x)$ with $g$ fixing $x$. Summing
over $g$ gives the numerator of the formula. Summing over orbits gives
something else: an orbit of size $m$ contains $m$ objects, each fixed by
exactly $|G|/m$ elements, so the orbit contributes $|G|$ pairs. Every orbit
contributes the same $|G|$, so the division is exact because the pairs regroup
into equal blocks.

### The symbols

$G$ is a finite group acting on a finite set $X$, and $|G|$ is its order. The
letter $g$ ranges over the elements of $G$. $\operatorname{Fix}(g)$ is the set
of points of $X$ fixed by $g$, and $|\operatorname{Fix}(g)|$ counts them. The
number of orbits is written $\#\text{orbits}$; an orbit is the set of all
$g\cdot x$ for a fixed $x$, and the orbits partition $X$.

The dot in $g\cdot x$ denotes the action, not multiplication of numbers. Two
points lie in the same orbit exactly when some element of the group carries
one to the other.

### The discovery

Burnside published the result in his 1897 book on finite groups and attributed
it to Frobenius, who had stated it a decade earlier. Cauchy had a version of
the counting argument in the 1840s. Some texts therefore call it the
Cauchy–Frobenius lemma.

Burnside’s book was the channel through which generations of students met the
result, so his name travelled with it, while the paper that first contained it
did not. Naming records readership as much as priority.

### The insight

The mechanism is a double count, and it succeeds because the set of pairs has
two descriptions of different sizes. Counting by group elements is easy: for
each $g$, count the fixed points. Counting by orbits is easy too, once
orbit–stabiliser is available: each orbit contributes exactly $|G|$ pairs
regardless of its size. The equality of the two counts is the theorem.

What makes orbits contribute equally is the relation
$|\operatorname{Orb}(x)|\cdot|\operatorname{Stab}(x)|=|G|$. An object with a
large stabiliser sits in a small orbit, and the product is constant.
Burnside’s lemma is that constancy summed over $X$, so the average is not a
statistical device at all; it is an exact partition of the pair set into equal
blocks.

### The demonstration

The cube with three colours makes the average concrete. The rotation group has
24 elements and acts on the six faces. The identity fixes all $3^6=729$
colourings. Each of the six quarter-turns about an axis through a pair of
opposite faces fixes $3^3=27$: the two faces on the axis are fixed, and the
other four form one cycle. Each of the three half-turns about such an axis
fixes $3^4=81$, since the four side faces then form two pairs. Each of the
eight third-turns about a space diagonal fixes $3^2=9$, since the faces form
two cycles of three. Each of the six half-turns about an axis through opposite
edges fixes $3^3=27$, since the faces form three pairs. The class sizes
$1+6+3+8+6$ account for all 24 rotations.

$$
\frac{729+6\cdot 27+3\cdot 81+8\cdot 9+6\cdot 27}{24}
=\frac{1368}{24}=57.
$$

So there are 57 distinct cubes. The answer is not 729/24 rounded in either
direction; the average is exact, and its exactness is the content of the
theorem. An exhaustive listing of the 729 colourings, each reduced to its
orbit, produces the same 57 classes.

### The significance

The immediate consequence is that questions of the form "how many essentially
different arrangements" become arithmetic on a group. In chemistry, the count
of substitution patterns on a fixed molecular skeleton is this average. In
combinatorics, the number of distinct necklaces and circular words is this
average. In graph theory, counting graphs up to isomorphism is the same
computation applied to the action induced on pairs of vertices.

The lemma also does structural work. Applied to a group acting on itself by
conjugation, the orbits are conjugacy classes and the fixed points of $g$ are
its centraliser, so the number of classes is the average size of a
centraliser. That identity is where representation theory begins, because the
number of irreducible characters equals the number of conjugacy classes.

### The connections

**[116](#w116)** states the orbit–stabiliser relation that makes the proof
work: every orbit contributes $|G|$ pairs because orbit size times stabiliser
size is $|G|$. **[028](#w028)** generalises the lemma by replacing the number
of colours with a generating function, so that the count is refined by what
each object carries rather than flattened to a single number. **[114](#w114)**
guarantees that orbit sizes divide $|G|$, which is why the average is a whole
number.

### The reflection

The formula does not say that symmetry reduces a count by a fixed factor. It
says that each object contributes in proportion to how much symmetry it has,
and that the contributions average correctly. Two classification problems with
the same symmetry group can have different answers, because the fixed points
depend on the objects and not on the group alone.
