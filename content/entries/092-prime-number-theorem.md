---
id: '092'
slug: prime-number-theorem
title: Prime number theorem
part:
  numeral: VI
  slug: number-theory
  title: Number Theory
discipline: number theory
themes:
  - number-theory
  - primes
expression:
  kind: math
  latex: \pi (x) \sim x/\ln x
  source: π(x) ~ x/ln x
  confidence: high
  notes: []
symbols:
  - symbol: π(x)
    meaning: the prime-counting function, the number of primes less than or equal to x
    status: unverified
  - symbol: x
    meaning: a positive real number, the upper limit of the count
    status: unverified
  - symbol: ln
    meaning: the natural logarithm, the inverse of the exponential function
    status: unverified
  - symbol: ∼
    meaning: asymptotic equality, meaning that the ratio of the two sides tends to one
    status: unverified
  - symbol: θ(x)
    meaning: the Chebyshev function, the sum of the logarithms of the primes up to x
    status: unverified
  - symbol: ψ(x)
    meaning: the second Chebyshev function, the same sum extended over prime powers
    status: unverified
  - symbol: li(x)
    meaning: the logarithmic integral, the integral of one over the logarithm from two to x
    status: unverified
  - symbol: p
    meaning: a prime number, the index of the sums defining the Chebyshev functions
    status: unverified
  - symbol: ζ(s)
    meaning: the Riemann zeta function, whose logarithm is expanded in the proof
    status: unverified
  - symbol: k
    meaning: the exponent in the prime-power expansion of the logarithm of zeta
    status: unverified
connection: "the count of primes below x ↔ x divided by its logarithm"
connections:
  - '090'
  - '093'
  - '091'
sources: []
status: draft
accessibility:
  spoken: pi of x, the number of primes up to x, is asymptotic to x divided by the natural logarithm of x, so their ratio tends to one as x grows.
  equations:
    - alt: The logarithm of zeta of s equals the sum, over primes p and over positive integers k, of p to the power minus k s, divided by k.
      note: the logarithm of the Euler product, which isolates the primes
    - alt: pi of one million is seventy-eight thousand four hundred and ninety-eight, while one million divided by the natural logarithm of one million is seventy-two thousand three hundred and eighty-two point four.
      note: the count and the asymptotic estimate at one million
    - alt: theta of two n minus theta of n is at most two n times the natural logarithm of two.
      note: Chebyshev’s bound from the central binomial coefficient
  status: auto
editorial:
  imported: false
  word_count: 905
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
    - the attributions to Legendre, Gauss, Chebyshev, Hadamard, de la Vallée Poussin, Erdős and Selberg rest on secondary sources not yet recorded in research/references.bib
    - the numerical table of prime counts should be recomputed independently of the script used here
    - the Chebyshev bound is given as a sketch and needs independent mathematical review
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

Below one million there are 78,498 primes; below two million, 148,933. The gaps
between consecutive primes jump about without a visible pattern, yet the running
count stays within a few per cent of a smooth curve. Gauss noticed this from
tables of primes before any proof existed. The prime number theorem states the
curve: the number of primes below $x$ is asymptotic to $x/\ln x$. It is a precise
statement that the primes, unpredictable one at a time, are regular when counted
together.

### The expression

The relation is asymptotic, not an equation. $\pi(x)\sim x/\ln x$ means that the
ratio of the two sides tends to $1$ as $x$ tends to infinity. It does not say that
the difference is small, and it gives no bound at any particular $x$. The
statement is equivalent to $\theta(x)\sim x$, where $\theta$ sums the logarithms
of the primes up to $x$, and to $\psi(x)\sim x$, where prime powers are included.
The logarithmic integral $\operatorname{li}(x)$ is a better approximation, and
since $\operatorname{li}(x)\sim x/\ln x$, the two formulations are compatible.

### The meaning

What the theorem measures is density rather than location. Near $x$, the
proportion of numbers that are prime is about $1/\ln x$, so the expected gap
between consecutive primes near $x$ is about $\ln x$. It says nothing about which
numbers are prime; it describes the average behaviour of the sequence. The right
mental model is a random process with a slowly varying probability, not a formula
for the $n$th prime.

### The symbols

$\pi(x)$ counts the primes up to $x$, and $x$ is a positive real number. $\ln$ is
the natural logarithm, the inverse of the exponential. The relation $\sim$ is
asymptotic equality, a statement about a ratio in the limit, not about a
difference. $\theta(x)$ is the sum of $\ln p$ over primes $p\le x$, and $\psi(x)$
extends the sum to prime powers $p^k\le x$ with each power counted once. The
logarithmic integral $\operatorname{li}(x)$ is the integral of $1/\ln t$ from $2$
to $x$.

### The discovery

Legendre published a conjectural formula in 1798, and Gauss had reached the
logarithmic-integral form earlier from tables, though he published later.
Chebyshev proved in 1851 that the ratio of $\pi(x)$ to $x/\ln x$, if it has a
limit, must equal $1$, and gave explicit bounds trapping the count between
constant multiples. Hadamard and de la Vallée Poussin proved the theorem
independently in 1896, using the non-vanishing of $\zeta(s)$ on the line
$\operatorname{Re}(s)=1$. Erdős and Selberg found an elementary proof in 1949,
where elementary means that complex analysis is avoided, not that the argument is
short.

### The insight

A single pole does the work. Taking logarithms of the Euler product,

$$
\log\zeta(s)=\sum_p\sum_{k\ge1}\frac{p^{-ks}}{k},
$$

and the pole of $\zeta$ at $s=1$ makes $\log\zeta(s)$ behave like
$\log(1/(s-1))$. A Tauberian argument converts that singularity into a count of
size $x$. The non-vanishing of $\zeta$ on $\operatorname{Re}(s)=1$ guarantees that
no other singularity contributes at the same scale. The theorem is therefore a
statement about one function at one point and along one line.

### The demonstration

A sieve gives the following counts. Below $10^3$ there are $168$ primes, against
$10^3/\ln10^3=144.76$; below $10^4$, $1229$ against $1085.74$; below $10^5$,
$9592$ against $8685.89$; below $10^6$,

$$
\pi(10^6)=78498,\qquad \frac{10^6}{\ln 10^6}=72382.4.
$$

The ratios are $1.1605$, $1.1320$, $1.1043$ and $1.0845$. They fall slowly, and
four values are evidence rather than proof: the theorem concerns a limit that no
computation reaches.

Chebyshev’s first step shows that the order of magnitude cannot be far from
$x/\ln x$. Every prime $p$ with $n<p\le2n$ divides the central binomial
coefficient $\binom{2n}{n}$, since it divides $(2n)!$ and not $n!\,n!$. And
$\binom{2n}{n}<4^n$, so the logarithm of the product of those primes is at most
$2n\ln2$:

$$
\theta(2n)-\theta(n)\le 2n\ln2.
$$

Summing over dyadic intervals gives $\theta(x)\le Cx$ for a constant $C$, and
partial summation turns that into $\pi(x)\le C_1x/\ln x$. The same binomial
coefficient, bounded below by $4^n/(2n+1)$, supplies the matching lower bound.
Chebyshev obtained both, with constants rather than the exact limit.

The exact limit needed the zeros. Once $\zeta$ is known to have none on the line
$\operatorname{Re}(s)=1$, no secondary contribution of the same size as the main
term survives, and the ratio tends to $1$.

### The significance

The theorem gives the density of the primes, and therefore the expected number of
candidates a search must test. Near $2^{1024}$ the density of primes is about
$1/\ln(2^{1024})=1/710$, and since even numbers are excluded, roughly $355$ odd
candidates need testing on average. That estimate underlies the choice of key
sizes and the predicted cost of primality testing. The theorem also implies that
the $n$th prime is asymptotic to $n\ln n$, which converts a count into a location.

### The connections

**[090](#w090)** provides the Euler product, whose logarithm produces the sum
over primes that the proof controls. **[093](#w093)** is the Riemann hypothesis,
which sharpens the error term from what the prime number theorem alone provides.
**[091](#w091)** is the functional equation, which pairs the zeros of $\zeta$
and so fixes the symmetry of the error term in the explicit formula.

### The reflection

The theorem fixes the leading term and says nothing about the next. That is its
strength and its limit: it gives the density of primes without locating any
particular prime. The size of the error, measured against $\operatorname{li}(x)$,
is what the Riemann hypothesis controls, and that is why a statement about a
complex function can sharpen a statement about counting.
