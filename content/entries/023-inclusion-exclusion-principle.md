---
id: '023'
slug: inclusion-exclusion-principle
title: Inclusion–exclusion principle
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
  latex: '|A\cup B|=|A|+|B|-|A\cap B|'
  source: '|A∪B|=|A|+|B|-|A∩B|'
  confidence: high
  notes: []
symbols:
  - symbol: A, B
    meaning: the two finite sets whose union is being counted
    status: unverified
  - symbol: '|S|'
    meaning: the cardinality of a set S, the number of its elements
    status: unverified
  - symbol: A ∪ B
    meaning: 'the union: the elements belonging to A or B or both'
    status: unverified
  - symbol: A ∩ B
    meaning: 'the intersection: the elements belonging to both A and B'
    status: unverified
  - symbol: A_1,…,A_n
    meaning: the sets of a finite family, indexed from 1 to n
    status: unverified
connection: overlapping sets ↔ an exact count of their union
payoff: "The per-element count showing alternating signs force every element to contribute exactly once, the basis of derangement counts"
connections:
  - '012'
  - '022'
  - '026'
sources: []
status: editorial-review
accessibility:
  spoken: The size of the union of two sets equals the size of the first plus the size of the second, minus the size of their overlap.
  equations:
  - alt: The sum from j equals one to k of minus one raised to the power j plus one, times the binomial coefficient k choose j.
    note: the alternating sum contributed by one element
  - alt: The size of A union B union C equals fifty plus thirty-three plus twenty, minus sixteen, minus ten, minus six, plus three, which equals seventy-four.
    note: the worked three-set count
  equations:
    - alt: "The inclusion-exclusion coefficient sum: for j from one to k, add minus one to the j plus one times C of k choose j."
    - alt: "The worked union: the size of A union B union C equals fifty plus thirty-three plus twenty, minus sixteen, minus ten, minus six, plus three, which is seventy-four."
  status: auto
editorial:
  imported: false
  word_count: 1058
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
  - verified 2026-11-27; the de Moivre 1718 attribution and Legendre's 1798 Essai sieve are supported by secondary accounts, and Poincaré's name on the probability form is standard French usage (formule de Poincaré, formule du crible)
  - primary-text reading of de Moivre's Doctrine of Chances and Legendre's Essai remains open; the records keep basis unverified where no bibliography entry exists
  - the general n-set form is stated and used but its derivation is only sketched in the body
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

Fifty of the numbers from one to a hundred are even, and thirty-three are
multiples of three. The counts add to eighty-three, which is too large,
because the sixteen multiples of six have each been counted twice. Subtract
them once and the answer, sixty-seven, survives an independent check. The
repair looks like the correction of a slip, but it is the first case of a rule
that fixes, for any finite family of overlapping sets, exactly how often each
region must be counted. The rule is not a convention about signs; it is forced
by the demand that every element contribute once.

### The expression

The displayed line is an identity between cardinalities, not an equation to be
solved for an unknown. The left side counts the elements belonging to at least
one of the two sets; the right side adds the two sizes and subtracts the size
of their common part once.

The identity holds for any two finite sets, with no further hypothesis:
disjoint sets reduce it to addition, and one set contained in another reduces
it to subtraction. The displayed case is the two-set member of a family. For
three sets the sizes are added, the pairwise overlaps subtracted, and the
triple overlap added back; the pattern continues to the intersection of all
$n$ sets, with the final sign fixed by parity.

### The meaning

The formula is a weighted census. Give each element a score equal to the
number of sets containing it, then weight the sets rather than the elements.
An element in exactly $k$ of the sets is counted once for each of them, so
$C(k,1)$ times in the first layer; once for each pair, so $C(k,2)$ times in
the second; and so on. The alternating total is 1 when $k\ge 1$ and 0 when
$k=0$.

That is why the principle acts as a sieve. The weights remove every class of
element except the one wanted, and only the multiplicities of membership
matter, not the shape of the overlap.

### The symbols

$A$ and $B$ are finite sets, not numbers; the expression compares their sizes.
The notation $|S|$ denotes cardinality, and the same bars elsewhere denote
absolute value, which is a different operation on a different kind of object.
The symbols $\cup$ and $\cap$ denote union and intersection.

In the general form, $A_1,\dots,A_n$ are the sets of a finite family, the
index $i$ runs from 1 to $n$, and a sum such as $\sum_{i<j}$ runs over
unordered pairs of distinct indices. Every quantity in the identity is a
non-negative integer, so the equality can be checked by counting.

### The discovery

The technique is older than its name. Abraham de Moivre used the alternating
correction on the problem of derangements in the early eighteenth century;
Legendre turned the same idea into a sieve for counting primes; in probability
the formula is often called the sieve formula, with Poincaré’s name attached
to it there. No single paper announces the principle.

What the nineteenth and twentieth centuries added was not the identity but its
reach, from permutations to arithmetic to probability. Exact priority would need
a reading of the eighteenth-century texts that this entry has not done.

### The insight

The mechanism is a computation about one element. Suppose $x$ belongs to
exactly $k$ of the sets. It is counted $C(k,1)$ times in the first layer,
$C(k,2)$ times in the second, and so on, so its total contribution is

$$
\sum_{j=1}^{k}(-1)^{j+1}C(k,j).
$$

For $k\ge 1$ the binomial theorem gives $(1-1)^k=0$, so the same sum with the
$j=0$ term included vanishes; removing that term leaves 1. When $k=0$ the sum is
empty and contributes 0. Everything else follows: the signs must alternate
because the binomial expansion does, and the sum must run to the full
intersection because a point in all $n$ sets needs all $n$ layers.

### The demonstration

The count of numbers up to a hundred divisible by two or by three can be
checked without the formula. In each block of six consecutive integers exactly
two are divisible by neither, those congruent to 1 and 5. The sixteen complete
blocks up to 96 contribute 32 such numbers, and the integers 97 to 100
contribute one more, 97 itself. So 33 numbers are divisible by neither and 67
by at least one, which is what $50+33-16$ gives.

For three sets there is one more layer. Take the same range and add multiples
of five.

$$
|A\cup B\cup C|=50+33+20-16-10-6+3=74.
$$

Each pairwise subtraction removes a double count, and the final addition
repairs the three multiples of 30, removed once too often.

The arithmetic can also be tested element by element. The number 30 lies in
all three sets and contributes $3-3+1=1$; the number 6 lies in two and
contributes $2-1=1$; the number 7 lies in none and contributes 0. Every
integer in the range falls into one of these classes, so the sum counts the
union rather than approximating it.

The general statement has the same proof: expand the alternating sum over $n$
sets and collect by element. The only content of the theorem is the binomial
identity.

### The significance

The derangement count is the clearest consequence. The number of permutations
of $n$ objects with no fixed point is $n!-C(n,1)(n-1)!+C(n,2)(n-2)!-\cdots$,
which simplifies to $n!\sum_{k=0}^{n}(-1)^k/k!$. For $n=4$ the value is 9 and
for $n=5$ it is 44.

In number theory the same sieve counts integers free of small prime factors,
and Legendre’s count of primes below a bound is an inclusion–exclusion over
the primes up to its square root. In probability, truncating the alternating
sum gives one-sided bounds: the first term overestimates the union, the first
two underestimate it. Those Bonferroni inequalities make the principle usable
when the higher intersections cannot be computed.

### The connections

**[026](#w026)** is the same inversion on a different lattice: on the Boolean
lattice the Möbius function is $(-1)^{|T\setminus S|}$, and the inversion
formula becomes inclusion–exclusion. **[022](#w022)** reaches the same numbers
from the other side, since the count of surjections from an $n$-element set
onto a $k$-element set is an alternating sum equal to $n!$ times the
coefficient of $x^n$ in $(e^x-1)^k$. **[012](#w012)** contains the identity
that does the work: the alternating sum along row $k$ of Pascal’s triangle is
zero for every $k\ge 1$.

### The reflection

Nothing in the argument requires the sets to be finite in any deep sense; what
it requires is a notion of size that behaves additively on disjoint pieces.
The cost is a different kind of exactness. The principle is only as useful as
the intersections are easy to count, and when they are as hard as the union
itself, the formula is true and gives nothing.
