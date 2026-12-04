---
id: '147'
slug: law-of-total-probability
title: Law of total probability
part:
  numeral: X
  slug: probability-statistics
  title: Probability & Statistics
discipline: probability and statistics
themes:
  - probability
  - statistics
expression:
  kind: math
  latex: P(B)=\sum P(B|A_{i})P(A_{i})
  source: P(B)=Σ P(B|Aᵢ)P(Aᵢ)
  confidence: medium
  notes:
    - capital sigma/pi read as an operator; confirm it is not a named matrix
symbols:
  - symbol: B
    meaning: the event whose unconditional probability is being computed
    status: unverified
  - symbol: Aᵢ
    meaning: the events of a partition, pairwise disjoint with union the whole sample space
    status: unverified
  - symbol: P
    meaning: the probability measure
    status: unverified
  - symbol: P(B|Aᵢ)
    meaning: the conditional probability of B given that the case Aᵢ has occurred
    status: unverified
  - symbol: P(Aᵢ)
    meaning: the probability of the case Aᵢ, used as the weight of its conditional probability
    status: unverified
  - symbol: Σ
    meaning: summation over the index set of the partition, finite or countably infinite
    status: unverified
  - symbol: B∩Aᵢ
    meaning: the part of B that falls inside the case Aᵢ
    status: unverified
connection: "one overall probability ↔ a weighted average of conditional probabilities"
payoff: "The explanation of how aggregate rates can reverse the ordering seen in every subgroup"
connections:
  - '145'
  - '146'
  - '148'
sources: []
status: editorial-review
accessibility:
  spoken: The probability of B equals the sum, over the cases that partition the sample space, of the probability of B given each case multiplied by the probability of that case.
  equations:
    - alt: B is the union of its intersections with the cases, and its probability is the sum of the probabilities of those intersections.
      note: the partitioning step
    - alt: The recovery rate for A is zero point nine zero times zero point one zero plus four ninths times zero point nine zero, which equals zero point four nine; the rate for B is eight ninths times zero point nine zero plus zero point four zero times zero point one zero, which equals zero point eight four.
      note: the two-treatment worked example
  status: auto
editorial:
  imported: false
  word_count: 1066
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
    - the Pascal–Fermat 1654 correspondence is verified to Oeuvres de Fermat, volume 2, pages 288 to 314 (1894); the proposed key pascalfermat1654 is in the bibliography (added 2026-11-27), so the 1654 secondary date stays basis-unverified
    - the claim that the label "law of total probability" is a twentieth-century textbook convenience is unchecked; the earliest printed use has not been traced
    - "no single date is recorded here: the rule predates its name, and the entry traces it through seventeenth- and eighteenth-century probability rather than to one publication"
    - the hospital example in c3 is an instance of Simpson's paradox; the naming source, Simpson 1951 (Journal of the Royal Statistical Society, Series B 13, pages 238 to 241), is proposed as simpson1951 and is in the bibliography (added 2026-11-27)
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

Two treatments can be compared across a hospital and produce an awkward
result. Treatment A recovers a higher proportion of its mild patients than
treatment B does, and a higher proportion of its severe patients as well, yet
B recovers a higher proportion of patients overall. Nothing is wrong with the
arithmetic and nothing is concealed. The groups are different mixtures: B was
given mostly to mild cases, A mostly to severe ones, and an overall rate is a
weighted average whose weights differ between the two. The law of total
probability is the identity that makes the reversal visible, and the reason an
aggregate rate can contradict the ordering of every case inside it.

### The expression

The law applies to a partition: events A₁, A₂, … that are pairwise disjoint
and whose union is the whole sample space, each of positive probability. Under
those conditions, for any event B,

$$
P(B)=P\Bigl(\bigcup_i (B\cap A_i)\Bigr)=\sum_i P(B\cap A_i).
$$

The right-hand side splits B into the parts that fall in each case. Each part
is a joint probability, and the definition of conditional probability rewrites
it as P(B|Aᵢ)P(Aᵢ). The displayed identity is therefore the arithmetic of
cutting an event into disjoint pieces, not a separate principle.

The index set may be finite or countably infinite. When the conditioning
variable is continuous, the sum becomes an integral against a density, and the
conditional probability has to be defined for almost every value of the
conditioning variable.

### The meaning

The law says that a probability can be computed case by case: calculate within
each case, then average the results with the case probabilities as weights.
The weights come from the model, not from the data, which is why two studies
with identical stratum rates can report different overall rates. The overall
rate inherits the mixture.

The same identity governs tables. When two variables have a joint
distribution, the marginal probability of an outcome is the sum of the joint
probabilities in its column. Marginalisation is this law written in tabular
form.

### The symbols

B is the event whose probability is wanted. The Aᵢ are the cases of a
partition: pairwise disjoint, with union Ω, so exactly one of them occurs. P
is the probability measure, and P(B|Aᵢ) is a conditional probability, defined
as P(B∩Aᵢ)/P(Aᵢ), which is why each P(Aᵢ) must be positive. Σ means summation
over the index set. In the continuous version the index is a value x of a
variable X, and the sum becomes an integral of P(B|X=x) against the density of
X.

### The discovery

The rule has no single discoverer whose name it carries. Decomposing an event
into cases is older than the notation, appearing wherever compound chances
were computed: in the seventeenth-century correspondence on games of chance,
and in eighteenth-century inverse-probability calculations where an unknown
chance was integrated out against a prior. Laplace used the decomposition
routinely. The label “law of total probability” is a textbook convenience of
the twentieth century, not a priority claim, and the dates in this paragraph
were checked against the recorded works on 2026-11-27; the origin of the label remains a recorded gap.

### The insight

Two ingredients do the work: disjointness, so that probabilities add, and
exhaustiveness, so that nothing is left out. The law is the third axiom
applied to a well-chosen partition, with the definition of conditional
probability read backwards.

Seen that way, conditioning is not a restriction of the sample space but a
reweighting of it. Reweighting by each case and then averaging with the case
probabilities returns the original measure. Written with an indicator
function, the same statement says that the expected value of P(B|Y) over the
distribution of Y is P(B). That is the tower property of conditional
expectation in its simplest form, and it is why the two entries share an
argument rather than merely a resemblance.

### The demonstration

Since the Aᵢ partition the space, B is the disjoint union of the pieces B∩Aᵢ.
Additivity gives the first equality above, and the definition of conditional
probability turns each joint probability into a product, so the law follows in
one line.

Now the hospital. Of 1,000 patients given treatment A, 100 were mild and 90 of
those recovered, while 900 were severe and 400 recovered. Of 1,000 given B,
900 were mild and 800 recovered, while 100 were severe and 40 recovered.
Applying the law inside each treatment group, with severity as the partition,

$$
P(R\mid A)=0.90\times0.10+\frac{4}{9}\times0.90=0.49,\qquad
P(R\mid B)=\frac{8}{9}\times0.90+0.40\times0.10=0.84.
$$

Each result is a weighted average of that treatment’s own stratum rates, 0.90
and 0.444 for A, 0.889 and 0.40 for B, so each lies between its own extremes.
The comparison reverses because the weights do: A treats a group that is 90
per cent severe, B one that is 90 per cent mild. Treatment A is better for a
mild patient and better for a severe patient, and worse for a patient whose
severity is not known and is drawn from the trial’s own mixture.

The reversal is often called Simpson’s paradox. It is not a contradiction. It
is the law of total probability doing exactly what it states, with two
different sets of weights.

### The significance

The law is why a marginal distribution can be read off a joint one, which is
what makes contingency tables and mixture models work. It is the denominator
of Bayes’ theorem whenever several hypotheses compete, and therefore the step
that forces a prior to be stated rather than assumed. In experimental design
it explains how an aggregate comparison can disagree with every subgroup
comparison, so that randomisation or stratification is needed before a causal
reading is possible. It also licenses computation by conditioning: work within
cases, then average with the case probabilities.

### The connections

**[145](#w145)** supplies the axiom that makes the sum legitimate, since
additivity over disjoint events is what allows the pieces to be added at all.
**[146](#w146)** uses this law for the denominator that turns a likelihood
into a posterior. **[148](#w148)** generalises the same idea from indicators
to random variables, where averaging conditional expectations over the
conditioning variable returns the unconditional expectation.

### The reflection

The law does not remove uncertainty. It relocates it into two explicit
choices, the cases and their weights, where it can be inspected. A rate quoted
without its mixture is not wrong, only incomplete, and the law supplies the
missing half.
