---
id: '154'
slug: markov-chains
title: Markov chains
part:
  numeral: X
  slug: probability-statistics
  title: Probability & Statistics
discipline: probability and statistics
themes:
- probability
- statistics
expression:
  kind: mixed
  latex: P(X_{n+1}|\text{past})=P(X_{n+1}|X_{n})
  source: P(X_{n+1}|past)=P(X_{n+1}|X_n)
  confidence: high
  notes: []
symbols:
  - symbol: X_n
    meaning: the state of the chain at time n, taking values in a state space S
    status: unverified
  - symbol: past
    meaning: the whole history of states up to time n, written X_0 through X_n
    status: unverified
  - symbol: p_ij
    meaning: the one-step probability of moving from state i to state j
    status: unverified
  - symbol: P
    meaning: the transition matrix whose entries are the p_ij and whose rows sum to one
    status: unverified
  - symbol: π
    meaning: a stationary distribution, a probability vector satisfying πP = π
    status: unverified
  - symbol: λ_2
    meaning: the eigenvalue of the transition matrix with second largest modulus, which sets the mixing rate
    status: unverified
connection: "a state that summarises the past ↔ long-run probabilities"
connections:
  - '147'
  - '148'
  - '155'
sources: []
status: draft
accessibility:
  spoken: The probability of the next state given the entire past equals the probability of the next state given only the present state.
  equations:
    - alt: The transition matrix has entries 0.9 and 0.1 in its first row and 0.2 and 0.8 in its second row.
      note: the two-state weather chain
    - alt: The row vector pi times the transition matrix equals pi itself, and the two entries of pi sum to one.
      note: the stationary equations solved in the demonstration
  status: auto
editorial:
  imported: false
  word_count: 1150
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
    - the transition-matrix algebra and the stationary equations need review by a probabilist, and the Perron–Frobenius argument is only named, not proved
    - the Markov, Metropolis, Hastings and PageRank attributions rest on secondary accounts that have not yet been checked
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

A game of snakes and ladders has no memory. Where the next throw takes you
depends on the square you occupy and on the die, not on the route that brought
you there. That is the Markov property in miniature, and in general it is a
strong claim: many processes do depend on their history. A patient’s
readmission risk depends on how many previous admissions there were, not only
on the current one. The property is an assumption about which variables
summarise the past, and the whole apparatus of transition matrices rests on
it.

### The expression

The display equates two conditional probabilities, and its content is that the
extra conditioning changes nothing. On the left the next state is conditioned
on the entire history; on the right, on the current state alone.

This is a conditional independence statement: the future is independent of the
past once the present is fixed. It does not say that successive states are
independent, which would make the chain trivial. Dependence is allowed, and it
is carried by the one-step probabilities $p_{ij}=P(X_{n+1}=j\mid X_n=i)$.

Two further assumptions belong here. The state space must contain everything
about the past that affects the future; if it does not, the property fails,
and the demonstration gives a case. The chain is time-homogeneous when
$p_{ij}$ does not depend on $n$, which lets one matrix describe every step.

### The meaning

A Markov chain is a model in which the state is a sufficient statistic for the
future. Whatever the past knows about what comes next is compressed into the
current value, so a distribution over histories becomes a distribution over
states.

That compression is what makes computation possible. A path of length $n$ has
exponentially many possibilities; the chain describes it with a matrix of size
$|S|\times|S|$ and a starting vector. The $n$-step probabilities are the
entries of $P^n$.

The stationary distribution is the left eigenvector of $P$ with eigenvalue
one: the distribution left unchanged by a step. When the chain is irreducible
and aperiodic, the law of $X_n$ tends to $\pi$ from any start, and the
fraction of time one long path spends in each state tends to the same vector.
An ergodic theorem connects the two.

### The symbols

$X_n$ is the state at time $n$, taking values in a countable state space $S$.
The word past abbreviates the whole history $X_0,\ldots,X_n$. $p_{ij}$ is the
one-step probability of moving from $i$ to $j$, and $P$ is the matrix of those
probabilities, whose rows sum to one. $\pi$ is a row vector of probabilities;
$\pi P=\pi$ is the stationarity condition. A chain is irreducible when every
state can be reached from every other, and aperiodic when return times are not
confined to multiples of some integer above one.

### The discovery

The property carries Andrey Markov’s name. He introduced chains of dependent
trials around 1906 while extending the law of large numbers beyond independent
sequences. His best-known application counted vowels and consonants in a long
Russian poem, usually identified as Pushkin’s *Eugene Onegin*, and compared
the observed alternation with a two-state chain.

Metropolis and colleagues used a chain to sample from a distribution in 1953,
Hastings generalised the method in 1970, and PageRank made the stationary
distribution of a very large chain a commercial object in the late 1990s.
These dates and the poem attribution are unchecked for this edition.

### The insight

The mechanism is sufficiency followed by linearity. Sufficiency reduces the
future to a function of one state; linearity then says that a distribution
over states evolves by multiplication by $P$, so that $n$ steps are given by
$P^n$. Without the first there is no state to condition on; without the second
there is no algebra.

The long-run behaviour follows from Perron–Frobenius. A stochastic matrix has
eigenvalue one with a nonnegative left eigenvector, and when the chain is
irreducible and aperiodic no other eigenvalue has modulus one. The rest lie
strictly inside the unit circle, and the largest of them, $\lambda_2$, sets
the rate: deviations from $\pi$ shrink like $|\lambda_2|^n$.

### The demonstration

A two-state weather chain with states sunny and wet has transition matrix

$$
P=\begin{pmatrix}0.9&0.1\\0.2&0.8\end{pmatrix}.
$$

A sunny day is followed by sun with probability $0.9$; a wet day by sun with
probability $0.2$. Squaring the matrix gives diagonal entries $0.83$ and
$0.66$. After ten steps the two rows are $(0.676083,0.323917)$ and
$(0.647835,0.352165)$: they are converging to each other, which is the chain
forgetting where it started. After twenty steps the leading entries are
$0.666933$ and $0.666135$, and after fifty the rows agree to six decimal
places.

The limit solves $\pi P=\pi$ together with $\pi_1+\pi_2=1$:

$$
\pi P=\pi,\qquad \pi_1+\pi_2=1.
$$

The first component reads $0.9\pi_1+0.2\pi_2=\pi_1$, so $0.2\pi_2=0.1\pi_1$
and $\pi_1=2\pi_2$. The sum then forces $\pi=(2/3,1/3)$, and substitution
confirms $0.9(2/3)+0.2(1/3)=0.6+0.0667=0.6667$.

The eigenvalues give the rate. The trace is $1.7$ and one eigenvalue is $1$,
so the other is $0.7$, and a deviation from $\pi$ is multiplied by $0.7$ per
step: the initial $1/3$ has fallen to $0.00942$ after ten steps. The half-life
is $\ln 2/\ln(1/0.7)=1.94$ steps. A million simulated steps spent $0.6664$ of
the time sunny, and the mean return time to a sunny day was $1.5006$, against
the predicted $1/\pi_1=1.5$.

The property can fail. Let the states be bits and set $X_{n+1}=X_n+X_{n-1}$
modulo $2$. If $X_1=X_2=0$ then $X_3=0$ with certainty; if only $X_2=0$ is
known, $X_3$ is $0$ with probability one half, and the simulation gave
$0.5027$. The pair $(X_{n-1},X_n)$ is a Markov state; $X_n$ alone is not. The
property belongs to the chosen state space, not to the process in itself.

### The significance

Markov chain Monte Carlo turned the stationary distribution into a
computational tool. Metropolis and colleagues needed to sample from a
distribution known only up to a constant, and a chain whose stationary law is
that distribution does the job: run it and record where it goes. Bayesian
statistics changed shape once posteriors that could not be integrated could
still be sampled.

PageRank read the web as a chain: pages are states, links are transitions, and
the stationary probability is a page’s importance. Queueing theory uses the
same matrices to compute the fraction of time a server is busy.

### The connections

**[147](#w147)** is the engine of the Chapman–Kolmogorov equation: the
probability of going from $i$ to $j$ in $n+m$ steps is a sum over the
intermediate state at time $n$, by the law of total probability.
**[148](#w148)** states the same fact in conditional expectation, since the
Markov property gives
$E[f(X_{n+k})\mid X_0,\ldots,X_n]=E[f(X_{n+k})\mid X_n]$. **[155](#w155)** is
the continuous-time relative: the matrix becomes an operator and the sum
becomes an integral.

### The reflection

The matrix algebra is exact; the assumption is not, and no amount of
computation repairs a state space that omits what matters. The honest question
about a Markov model is therefore never whether the chain converges. It is
whether the state deserves to be called sufficient.
