---
id: '252'
slug: price-equation
title: Price equation
part:
  numeral: XVI
  slug: entropy-emergence
  title: Entropy, Emergence, Life & Frontiers
discipline: statistical mechanics and complexity
themes:
  - entropy
  - emergence
  - information
expression:
  kind: math
  latex: \Delta \bar{z} = \operatorname{Cov} (w,z)/\bar{w} + E[w\Delta z]/\bar{w}
  source: Δz̄ = Cov(w,z)/w̄ + E[wΔz]/w̄
  confidence: high
  notes: []
symbols:
  - symbol: z
    meaning: the value of a trait measured on one individual
    status: unverified
  - symbol: z̄
    meaning: the population mean of the trait, with a bar denoting the mean throughout
    status: unverified
  - symbol: w
    meaning: the number of offspring of an individual, so that w divided by its mean is relative fitness
    status: unverified
  - symbol: w̄
    meaning: mean offspring number in the parental population
    status: unverified
  - symbol: Cov
    meaning: covariance taken over the parental population with equal weights
    status: unverified
  - symbol: E
    meaning: expectation, or population average, over the parental generation with equal weights
    status: unverified
  - symbol: Δz
    meaning: the difference between an individual’s offspring mean trait and its own trait
    status: unverified
  - symbol: m
    meaning: the mean trait of the offspring of one individual, used in the derivation
    status: unverified
connection: "the covariance between trait and fitness ↔ the change in the mean trait"
payoff: "Why the identity cannot be wrong and therefore cannot predict, needing a model of fitness and transmission to say anything"
connections:
  - '148'
  - '251'
  - '253'
sources: []
status: editorial-review
accessibility:
  spoken: The change in the mean trait equals the covariance between offspring number and trait, divided by the mean offspring number, plus the offspring-weighted average of the within-family change in trait, also divided by the mean offspring number.
  equations:
    - alt: The covariance of w and z equals the average of w times z minus the product of their two means.
      note: definition used to recognise the selection term
    - alt: The change in the mean trait equals one point two five divided by two point five, plus minus one divided by two point five, which equals zero point five minus zero point four, which is zero point one.
      note: arithmetic of the four-individual example
  status: auto
editorial:
  imported: false
  word_count: 1034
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
    - checked 2026-11-27; the 1970 Nature paper was verified, and the relation to Robertson's 1966 secondary theorem was verified via named secondary accounts; bibliography keys for Robertson and for a biography of Price are now recorded (robertson1966, harman2010)
    - checked 2026-11-27; the four-individual example, the imperfect-copying variant and the breeder's-equation numbers were recomputed and are correct
    - the claim that the identity carries no empirical content without a model for fitness and transmission needs an explicit citation in the philosophy of biology literature, proposed to the bibliography owner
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

Populations change, and the change can be described without knowing what the population
is made of. Take any trait, any measure of reproductive success, any rule by which
parents resemble their offspring. The change in the mean trait splits exactly into two
pieces: a part that comes from the association between the trait and success, and a part
that comes from the fidelity of transmission.

The split is not an approximation or a model. It is an identity, true of any numbers you
care to write down. That is its strength and its weakness. It cannot be wrong, so it
cannot, by itself, predict anything.

### The expression

An accounting identity, not a law. $\Delta\bar z$ is the change in the population mean of
$z$ from one generation to the next. $w$ is an individual’s number of offspring and
$\bar w$ its population mean, so $w/\bar w$ is relative fitness. $\operatorname{Cov}(w,z)$
is the covariance between offspring number and trait, and $E[w\Delta z]$ is the average,
weighted by offspring number, of the change within each family between parent and
offspring.

The first term is selection: it is large when individuals with more offspring also have
more, or less, of the trait. The second is transmission: it is nonzero when offspring
differ systematically from their parents. Read in this direction, the identity says that
mean change is a covariance plus a weighted average, each divided by mean fitness.

What it does not contain is time, mechanism, or any claim about which term dominates. It
holds for genes, for culture, for market shares, for anything with a parent–offspring
relation.

### The meaning

The covariance is a regression in disguise. Plot trait against relative fitness and fit a
line, and its slope is $\operatorname{Cov}(w,z)$ divided by the variance of $z$. The
first term is that slope multiplied by the variance of the trait, so selection is not a
force but a statistical association between two quantities measured on the same
individuals.

The second term is easier to state than to measure. For each parent it asks how far the
average trait of its offspring lies from its own, and weights that difference by how many
offspring there were.

### The symbols

$z$ is the trait value and $\bar z$ its population mean; a bar means a mean throughout.
$w$ is offspring number and $\bar w$ its mean. $\operatorname{Cov}$ is the covariance over
the parental generation with equal weights, and $E$ is the corresponding average.
$\Delta z$ is the within-family change, and $m$ denotes the mean trait of an individual’s
offspring in the derivation below.

### The discovery

George Price published the equation in 1970 while working on the evolution of altruism.
He was not a trained biologist, having come to the subject from physical chemistry,
and the equation was devised to separate the effect of helping relatives from the effect
of being helped. Its generality was recognised afterwards: restricted versions had
appeared in quantitative genetics, where the same covariance term is the secondary
theorem of natural selection.

The equation’s later reputation rests on that generality rather than on its origin. It is
now used wherever a population changes and the change can be attributed to parents.
Details and priority await a check against the recorded works.

### The insight

The proof is one application of the law of total expectation. Let $m_i$ be the mean trait
of the offspring of individual $i$. The next generation’s mean is the offspring-weighted
average of $m_i$, that is $E[wm]/\bar w$. Writing $m_i=z_i+\Delta z_i$ gives
$E[wm]=E[wz]+E[w\Delta z]$, and subtracting $\bar w\bar z$ from both sides turns the
first term into a covariance, because

$$
\operatorname{Cov}(w,z)=E[wz]-\bar w\,\bar z .
$$

That is the whole derivation. The selection term is a covariance for the elementary reason
that a weighted mean minus an unweighted mean is a covariance. Nothing was assumed about
the trait, the fitness or the inheritance.

### The demonstration

Take four individuals with trait values 1, 2, 3, 4 and offspring counts 1, 2, 3, 4. Then
$\bar w=2.5$, $\bar z=2.5$ and $E[wz]=(1+4+9+16)/4=7.5$, so the covariance is
$7.5-6.25=1.25$ and the first term is $1.25/2.5=0.5$.

If transmission is faithful, $\Delta z=0$ and the prediction is a change of $0.5$. Direct
check: the next generation is weighted by offspring number, so its mean trait is
$(1\cdot1+2\cdot2+3\cdot3+4\cdot4)/(1+2+3+4)=30/10=3.0$, and $3.0-2.5=0.5$. The two
routes agree.

Now break the fidelity. Suppose the individual with trait 4 has offspring averaging 3
instead of 4. Then $E[w\Delta z]=(1/4)(4\times(-1))=-1$, the second term is
$-1/2.5=-0.4$, and the prediction becomes

$$
\Delta\bar z=\frac{1.25}{2.5}+\frac{-1.0}{2.5}=0.5-0.4=0.1 .
$$

Direct check: the weighted mean of the offspring traits is $(1+4+9+12)/10=2.6$, and
$2.6-2.5=0.1$. Again the two routes agree, and the two terms now carry visibly different
meanings: half a unit of selection, four tenths of a unit of imperfect copying.

The breeder’s equation falls out of the same algebra. If offspring trait is a linear
regression on parental trait with slope $h^{2}$ and the mean is otherwise preserved, the
transmission term equals $(h^{2}-1)S$, where $S$ is the selection differential, and the
total is $h^{2}S$. With the numbers above and $h^{2}=0.5$, the offspring values are 1.75,
2.25, 2.75 and 3.25, whose weighted mean is 2.75: a change of 0.25, which is $0.5\times0.5$.

### The significance

The equation is used as bookkeeping across social evolution, animal breeding and cultural
change, because it separates who reproduces from what they pass on. That is exactly the
distinction kin-selection arguments need, and in breeding it reduces to the response
equation above. For cultural traits it splits the change in a practice into the part
explained by who adopts it and the part explained by how faithfully it is copied.

Its critics make a fair point. Because the identity holds by construction, fitting it to
data does not test a hypothesis. Everything depends on the model supplied for $w$ and for
transmission, and the equation will accept any model without complaint.

### The connections

**[148](#w148)** gives the tower property of expectation, which is the single step the
derivation uses. **[251](#w251)** gives the Lotka–Volterra equations, whose continuous-time
selection dynamics is the replicator equation, the differential analogue of the covariance
term here. **[253](#w253)** gives the Nash equilibrium, the rest point that a
selection process of this kind converges to when the trait is a strategy.

### The reflection

An identity is not an explanation. The Price equation says exactly where to look for one,
at the covariance between success and trait and at the fidelity of copying, and it
declines to say what will be found there. That division of labour is the reason it
survives in fields that share nothing but the shape of their data.
