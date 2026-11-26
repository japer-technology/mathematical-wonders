---
id: '169'
slug: fast-fourier-transform
title: Fast Fourier transform
part:
  numeral: XI
  slug: information-computation
  title: Information & Computation
discipline: information and computation
themes:
  - information
  - computation
  - complexity
expression:
  kind: math
  latex: 'X_k=\sum_{j=0}^{n-1}x_j\,\omega^{jk},\quad\omega=e^{-2\pi i/n}'
  source: DFT in O(n log n) rather than O(n²)
  confidence: medium
  notes:
    - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
  - symbol: n
    meaning: the number of samples in the input, taken as a power of two for the radix-2 form
    status: unverified
  - symbol: x_j
    meaning: the j-th complex input sample, indexed from zero
    status: unverified
  - symbol: X_k
    meaning: the k-th output of the discrete Fourier transform, the component at the k-th frequency
    status: unverified
  - symbol: ω
    meaning: the primitive n-th root of unity e to the power minus two pi i over n
    status: unverified
  - symbol: i
    meaning: the imaginary unit, with i squared equal to minus one
    status: unverified
  - symbol: O(·)
    meaning: an upper bound on growth up to a constant factor as n becomes large
    status: unverified
connection: "a quadratic computation ↔ a divide-and-conquer computation"
connections:
  - '167'
  - '168'
  - '070'
sources: []
status: draft
accessibility:
  spoken: The discrete Fourier transform of n numbers can be computed in a number of steps growing like n times the logarithm of n, rather than like n squared.
  equations:
    - alt: X sub k equals the sum from j equals zero to n minus one of x sub j times omega to the power j k, where omega is e to the power minus two pi i over n.
      note: definition of the discrete Fourier transform
    - alt: The transform of size n splits into two transforms of size n over two, one on the even-indexed samples and one on the odd, combined with twiddle factors omega to the power k.
      note: the radix-2 decomposition
  status: auto
editorial:
  imported: false
  word_count: 1147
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
    - the claims about Gauss, Runge and Danielson–Lanczos rest on secondary summaries and have not been checked against the recorded works
    - the operation counts follow one stated convention and need checking against a standard reference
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

A million samples transformed by the definition cost a million million
multiply-adds. The same job by the fast transform costs about ten million.
Both produce identical output, digit for digit, and neither approximates the
other.

The gap is not a constant factor to be tuned away. One cost grows with the
square of the input length and the other with the length times its logarithm,
so the gap widens as n grows. At a billion operations a second the definition
takes roughly a quarter of an hour and the fast route takes a hundredth of a
second. The algorithm is why spectra are computed at all.

### The expression

The displayed line is a proposition about an algorithm, not a formula for a
number. It says that the discrete Fourier transform of a length-$n$ sequence
can be computed with a number of arithmetic operations bounded by a constant
times $n\log n$, and that the direct method costs a constant times $n^2$.

What the transform is needs stating, since the cost is a cost of computing it.
For complex inputs $x_0,\dots,x_{n-1}$,

$$
X_k=\sum_{j=0}^{n-1} x_j\,\omega^{jk},
\qquad \omega=e^{-2\pi i/n},
$$

for each $k$ from $0$ to $n-1$. The proposition makes two claims. The bound
$O(n\log n)$ is a theorem, proved by exhibiting the algorithm and counting its
work. The comparison with $n^2$ describes the straightforward method; it is
not a lower bound on all methods. No proof is known that $n\log n$ is
necessary, and the statement does not assert one.

### The meaning

The transform asks $n$ questions of the data: how much of each of $n$ equally
spaced frequencies is present. Each answer is a weighted sum in which the
weights are powers of one complex number. Written as a matrix, the transform
is an $n\times n$ array whose entries are $\omega^{jk}$.

Every one of those $n^2$ entries is a power of the same $\omega$. That is the
whole opportunity. A table of $n^2$ arbitrary numbers must be read entry by
entry, but a table generated from one number has structure: its rows repeat,
fold and change sign as the algebra of exponents dictates.

### The symbols

$n$ is the input length, taken as a power of two for the radix-2 form; other
factorisations give variants of the same idea. $x_j$ is the $j$-th input
sample and $X_k$ the $k$-th output, both complex and both indexed from zero.
$\omega$ is the primitive $n$-th root of unity $e^{-2\pi i/n}$, so
$\omega^n=1$ and no smaller positive power equals $1$. $i$ is the imaginary
unit. $O(\cdot)$ describes how a cost grows with $n$ once $n$ is large,
ignoring constant factors that matter in practice but not in the comparison.

### The discovery

The recursion has several independent arrivals. Runge described a scheme for
computing trigonometric sums by halving the interval in 1924, and Danielson
and Lanczos published a radix-2 method in 1942. Gauss left an equivalent
calculation in unpublished notes that are usually dated to around 1805. The
version that changed practice is Cooley and Tukey’s, published in 1965, which
stated the decomposition for arbitrary composite lengths and appeared when
computers made the saving decisive.

This paragraph is **unverified for publication**: those dates and priorities
come from secondary summaries, and the works that would let a reader check them have not yet been examined.

Why did a 1965 paper move an idea available for decades? Not because the
earlier work was ignored, but because the cost of arithmetic had changed: a
factor of a hundred was a convenience by hand and a necessity at a million
transforms a second.

### The insight

Halving. Squaring the root halves the angle: $\omega^2$ is a primitive
$(n/2)$-th root of unity. Split the sum into even and odd indices and each
half is a transform of length $n/2$ in its own right, evaluated at $\omega^2$.
Nothing is approximated; the same $n$ numbers are being reorganised.

$$
X_k=E_k+\omega^{k}O_k,\qquad
E_k=\sum_{j\ \text{even}} x_j\,\omega^{jk},\quad
O_k=\sum_{j\ \text{odd}} x_j\,\omega^{jk}.
$$

The two half-size transforms are computed once and used twice, because
$\omega^{k+n/2}=-\omega^{k}$. That single sign change is the economy: the same
sub-result serves the low and high halves of the output. Recursing gives
$T(n)=2T(n/2)+O(n)$, whose solution is $O(n\log n)$.

### The demonstration

Take $x=(1,2,3,4)$, so $n=4$ and $\omega=e^{-\pi i/2}=-i$. The definition
gives four sums. For $k=0$ they are all multiplied by $1$, so
$X_0=1+2+3+4=10$. For $k=1$, with powers $1,-i,-1,i$, the sum is
$1-2i-3+4i=-2+2i$. For $k=2$, with powers $1,-1,1,-1$, it is $1-2+3-4=-2$. For
$k=3$, with powers $1,i,-1,-i$, it is $1+2i-3-4i=-2-2i$.

Now by the recursion. The even samples are $(1,3)$ and the odd are $(2,4)$. A
two-point transform is a sum and a difference, with no multiplication:
$E=(4,-2)$ and $O=(6,-2)$. Combine with $X_k=E_k+\omega^kO_k$ and
$X_{k+2}=E_k-\omega^kO_k$. At $k=0$ this gives $4+6=10$ and $4-6=-2$. At
$k=1$, with $\omega=-i$, it gives $-2+(-i)(-2)=-2+2i$ and $-2-(-i)(-2)=-2-2i$.
The four values match the four sums.

Count the multiplications. The direct route needs sixteen products if every
term is multiplied, or twelve if the $k=0$ row is recognised as a plain sum.
The recursion needs one nontrivial product here, namely $\omega^1O_1$, because
a two-point transform has none and $\omega^0=1$. For general $n$ the count is
at most $(n/2)\log_2 n$ products, so $n=1024$ needs $5120$ against
$1\,048\,576$ for the direct method, and $n=2^{20}$ needs $10\,485\,760$
against $1\,099\,511\,627\,776$. The ratio at a million points is a hundred
thousand.

### The significance

Real-time processing rests on those numbers. An audio system that must filter
a signal in the few milliseconds between buffers cannot afford a quadratic
transform; a scanner that reconstructs an image from frequency measurements
cannot either. The same arithmetic appears in the compression of images and
sound, where the transform is applied block by block, and in the
multiplication of very large integers, where the transform is taken over a
finite ring instead.

The wider consequence is conceptual. A linear map with $n^2$ entries looks
irreducible; the transform is the standard example of one that is not. Its
matrix factors into $\log n$ sparse stages, each costing linear work, because
the entries are powers of one number.

### The connections

**[167](#w167)** is the continuous transform whose discrete form this
algorithm computes, and the same exponential basis is at work in both.
**[168](#w168)** explains why speed matters beyond the spectrum itself:
convolution can be done by transforming, multiplying and inverting, which
turns a quadratic operation into an $n\log n$ one. **[070](#w070)** supplies
the structure the algorithm exploits, since the roots of unity are the powers
of $\omega$ whose squaring halves the problem.

### The reflection

The output of the fast transform is identical to the output of the slow one.
What changed is the description of the computation, from $n^2$ independent
products to $\log n$ stages of a recursion, and the description is where the
cost lived. A cost belongs to a route, not a destination, and factoring one
matrix into many sparse ones is what the insight consists of.