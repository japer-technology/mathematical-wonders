---
id: '162'
slug: mutual-information
title: Mutual information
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
  latex: I(X;Y)=H(X)+H(Y)-H(X,Y)
  source: I(X;Y)=H(X)+H(Y)-H(X,Y)
  confidence: high
  notes: []
symbols:
  - symbol: X, Y
    meaning: two random variables, possibly with different sets of outcomes
    status: unverified
  - symbol: p(x,y)
    meaning: the joint probability of the pair, whose marginals p(x) and p(y) are found by summing over the other variable
    status: unverified
  - symbol: H(X)
    meaning: the Shannon entropy of X in bits, and likewise H(Y) and H(X,Y) for the pair
    status: unverified
  - symbol: I(X;Y)
    meaning: the mutual information between X and Y, a single non-negative number attached to the pair
    status: unverified
  - symbol: H(Y|X)
    meaning: the conditional entropy, the average uncertainty about Y that remains once X is revealed
    status: unverified
  - symbol: h(ε)
    meaning: the entropy in bits of a two-outcome distribution with probabilities ε and 1 minus ε
    status: unverified
connection: "how much one variable says about another ↔ a count of shared bits"
connections:
  - '161'
  - '163'
  - '165'
sources: []
status: draft
accessibility:
  spoken: The mutual information between X and Y equals the entropy of X, plus the entropy of Y, minus the entropy of the pair.
  equations:
    - alt: One bit plus one bit minus one point four six nine bits gives nought point five three one bits.
      note: entropy subtraction for the noisy-copy example
    - alt: Two lots of nought point four five times the base-two logarithm of one point eight, plus two lots of nought point nought five times the base-two logarithm of nought point two, equals nought point five three one bits.
      note: the same quantity computed as a divergence from the product distribution
  status: auto
editorial:
  imported: false
  word_count: 1153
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
  - the 1948 and 1949 papers and the later reformulation as a divergence await a check against the recorded works before this account can be treated as final
  - the claim that the plug-in estimator is biased upward needs an independent statistical check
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

Two instruments watch the same event through different noise. Neither reading
determines the other, but a reading of one shifts the odds you should attach to
the other. How far the odds shift can be counted: mutual information is the
number of bits that one variable supplies about another.

Two properties make the count useful rather than merely definable. It is
symmetric, so $X$ tells you as much about $Y$ as $Y$ tells you about $X$, even
when the two live in different alphabets. And it is zero exactly when the
variables are independent, so one number separates dependence from its absence.

### The expression

The relation is an identity, though it is often used as a definition. Both sides
are functions of one object, the joint distribution of the pair $(X,Y)$.
Expanding the joint entropy by the chain rule, $H(X,Y)=H(X)+H(Y\mid X)$, and
substituting leaves $I(X;Y)=H(Y)-H(Y\mid X)$; the same step with the roles
exchanged leaves $H(X)-H(X\mid Y)$. That is where the symmetry comes from.

Each of the three terms is an entropy in bits, two for the individual variables
and one for the pair, so the identity compares three quantities of the same kind.

The identity presumes discrete variables on finite or countable alphabets. For
continuous variables the same formula holds with differential entropies, and the
result is still non-negative even though the individual entropy terms may be
negative.

### The meaning

The familiar picture is two overlapping circles, one for the uncertainty in $X$
and one for the uncertainty in $Y$, with the overlap labelled $I(X;Y)$. The
picture is a mnemonic, not a construction: there is generally no set of outcomes
playing the role of the overlap, and the areas cannot be handled as though they
were sets. What the diagram encodes correctly is the arithmetic. Add the two
uncertainties, subtract the uncertainty of the pair, and what remains is what
the two share.

The overlap cannot exceed either circle. Knowing $X$ cannot resolve more about
$Y$ than $Y$’s own uncertainty allows, and cannot supply more than $X$ contains.
Both bounds follow from the inequality that also makes the quantity
non-negative.

### The symbols

$X$ and $Y$ are random variables, possibly with different sets of outcomes.
$p(x,y)$ is their joint probability, and $p(x)$ and $p(y)$ are the marginals
obtained by summing the joint over the other variable. $H(X)$ and $H(Y)$ are the
entropies of those marginals in bits, and $H(X,Y)$ is the entropy of the pair.
$I(X;Y)$ is the mutual information, with the semicolon separating its two
arguments in the standard notation. It is a number attached to the pair of
variables, not a function of particular values.

The vertical bar in $H(Y\mid X)$ denotes conditional entropy, the average
uncertainty about $Y$ that survives the revelation of $X$.

### The discovery

Shannon introduced the quantity in 1948 under the name rate of transmission, as
the measure of how much information a channel carries. The entropy combination
in the displayed identity is his. Reading it instead as a divergence from
independence came later and is now the standard route to its properties.

Shannon used it again in his 1949 paper on secrecy, where a system has perfect
secrecy exactly when the mutual information between message and ciphertext is
zero. The terminology has been unstable ever since: transinformation and
information gain name the same quantity in different literatures. The
publication details behind this paragraph still await a check against the recorded works.

### The insight

The mechanism is that dependence is a departure from a product. If $X$ and $Y$
are independent, the joint distribution factors as $p(x)p(y)$; if they are not,
the joint assigns too much or too little probability to some pairs. Mutual
information measures the size of that departure, and measuring it with a
logarithm is what makes the result come out in bits and agree with the entropy
combination.

Once the quantity is seen as a departure from the product distribution, its
properties stop being coincidences. Non-negativity is the non-negativity of that
departure. Vanishing exactly at independence is the same fact stated again. And
additivity over independent pairs follows because logarithms turn products into
sums.

### The demonstration

Let $X$ be a fair coin and let $Y$ be a copy of $X$ that is flipped with
probability $0.1$. The joint distribution puts probability $0.45$ on each
agreeing pair and $0.05$ on each disagreeing one.

The entropies are easy to collect. $H(X)=1$ bit and, by symmetry, $H(Y)=1$ bit.
The pair is not uniform: $H(X,Y)=1+h(0.1)=1+0.469=1.469$ bits, where $h$ is the
entropy of a two-outcome distribution. Substituting,

$$
I(X;Y)=1+1-1.469=0.531 \text{ bits}.
$$

The conditional route agrees, as it must. Given $Y$, the remaining uncertainty
about $X$ is exactly the uncertainty of the noise, $h(0.1)=0.469$ bits, so
$I=H(X)-H(X\mid Y)=1-0.469=0.531$.

The divergence route gives the same number. Compare the joint distribution with
the product of its marginals, which would place $0.25$ in each of the four
cells:

$$
D=\sum_{x,y}p(x,y)\log_2\frac{p(x,y)}{p(x)p(y)}
=2(0.45)\log_2 1.8+2(0.05)\log_2 0.2=0.531 \text{ bits}.
$$

Three computations, one number, which is what the identity asserts.

The endpoints are worth having too. With no noise the variables agree always,
$I=1$ bit, the whole of $X$. At a crossover of $0.25$ the value falls to
$1-h(0.25)=1-0.811=0.189$ bits, and at $0.5$ the channel destroys everything and
$I=0$. The approach to zero is steep: a crossover of one in twenty already
removes almost a third of the information, while the last stretch towards the
useless channel is flat.

### The significance

Mutual information is the objective that channel capacity maximises. The
capacity of a discrete channel is the largest value of $I(X;Y)$ over input
distributions, so the $0.531$ bits computed above is the rate a binary symmetric
channel with crossover $0.1$ sustains when its input is fair. In cryptography,
Shannon’s definition of perfect secrecy asks that the mutual information between
message and ciphertext be zero, which forbids leaking even a fraction of a bit.

In statistics it serves as a measure of dependence that assumes no functional
form, unlike correlation, which sees only linear association. Its weakness is
practical: the plug-in estimate from a finite sample is biased upward, so a
positive value from a small table is weak evidence of dependence.

### The connections

**[161](#w161)** defines the entropies that this identity combines, and shows
why the uniform distribution is the hardest case to predict. **[163](#w163)**
presents the divergence that mutual information turns out to be, taken between
the joint distribution and the product of the marginals. **[165](#w165)** uses
the quantity as the thing channel capacity maximises, which is why the number
computed above is also the capacity of a noisy binary channel.

### The reflection

Mutual information measures dependence, and dependence is not causation: a
common cause raises it as effectively as a direct link. What the number states
precisely is how many bits of one variable survive in the other, a claim about
the joint distribution rather than about any mechanism connecting the two.
