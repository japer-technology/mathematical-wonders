---
id: '253'
slug: nash-equilibrium
title: Nash equilibrium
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
  latex: 'u_i(s)\ \ge\ u_i(s_{-i},\,s_i'')\quad\forall i,\ \forall s_i'''
  source: no player can improve by unilateral deviation
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: N
  meaning: the number of players in the game
  status: unverified
- symbol: S_i
  meaning: the set of pure strategies available to player i
  status: unverified
- symbol: s_i
  meaning: the strategy actually chosen by player i, an element of S_i
  status: unverified
- symbol: s_{-i}
  meaning: the strategies chosen by every player except i
  status: unverified
- symbol: u_i
  meaning: player i’s payoff function, assigning a real number to every profile of strategies
  status: unverified
- symbol: p_i
  meaning: a mixed strategy for player i, a probability distribution over S_i
  status: unverified
connection: "a best reply to everyone else ↔ an outcome no one can improve alone"
payoff: "Why randomisation guarantees an equilibrium exists, supplying the convexity a fixed-point argument requires"
connections:
- '133'
- '251'
- '252'
sources: []
status: editorial-review
accessibility:
  spoken: A profile of strategies is a Nash equilibrium when, for every player, no alternative strategy available to that player yields a higher payoff once the choices of all the other players are held fixed.
  equations:
  - alt: For every player i and every alternative strategy s i prime, the payoff to i from the profile s is at least the payoff from the profile in which i alone switches to s i prime, with everyone else unchanged.
    note: the equilibrium condition written with explicit quantifiers
  - alt: A two by two payoff matrix with rows Stag and Hare and columns for the opponent’s Stag and Hare; the entries are four, zero, three, three.
    note: the row player’s payoffs in the worked example
  equations:
    - alt: "The equilibrium condition: u i of s is at least u i of s-minus-i with s i prime substituted, for every deviation s i prime."
    - alt: "The payoff matrix: top-left four, top-right zero, bottom-left three, bottom-right three."
  status: auto
editorial:
  imported: false
  word_count: 1171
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
  - the existence theorem is discussed only for finite games; infinite strategy spaces and their extra conditions are not treated
  - refinements of the concept are named but not analysed, so the entry does not explain which equilibria survive mistakes or off-path play
  - the 1944 von Neumann–Morgenstern book, Cournot 1838, Kakutani 1941 and the 2006 PPAD-completeness results are verified against published sources, but the bibliography keys (vnm1944, cournot1838, kakutani1941, daskalakis2009, chen2006) (added to the bibliography 2026-11-27)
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

Ask what it would take for a strategic situation to be settled, and the obvious
answer is that nobody wants to move. Written down, that condition is almost
trivially weak: for each participant separately, no alternative choice pays
better than the one taken. Nothing is said about whether the outcome is good,
unique or reachable.

Weakness of that kind usually kills a definition. Here it is the source of the
idea’s reach. In any finite game — finitely many players, options and
payoffs — at least one combination of choices passes the test, provided the
players may randomise. A condition that sounds like stalemate is satisfiable
always.

### The expression

The source string names a property rather than a quantity. Fix a game, a player
$i$, and a profile $s$ assigning one choice to each player. The profile is an
equilibrium when, for every $i$ and every alternative $s_i^{\prime}$ available
to that player,

$$
u_i(s) \;\ge\; u_i(s_{-i},\, s_i^{\prime}),
$$

with $s_{-i}$ the choices of everyone except $i$. The comparison is made one
player at a time, and inside each comparison everyone else is held fixed; a
coalition that would gain by moving together is not covered.

That restriction is what “unilateral” is doing, and it is why the concept is
weak enough to exist. It is a definition, not a theorem; the existence claim is
separate, and holds once mixed strategies are admitted.

### The meaning

Each player’s best reply is a function of everyone else’s choices. An
equilibrium is a profile that every best reply maps back to itself, the point
where all the arrows of self-interest land where they started.

The same picture shows what is missing. Efficiency: the prisoners’ dilemma has
an equilibrium both players would pay to escape. Uniqueness: coordination games
have several. Stability: a small tremble can make another profile better.
Arrival: nothing says play ever gets there. Each silence was filled later by a
separate theory.

### The symbols

$N$ is the number of players and $S_i$ the finite set of pure strategies open to
player $i$; $s_i\in S_i$ is the one picked. The profile $s=(s_1,\dots,s_N)$
lists all the picks, and $s_{-i}$ is that list with $i$’s entry removed. The
payoff function $u_i$ returns a real number for each profile; utilities compare
within one player’s ranking, not across players. A mixed strategy $p_i$ is a
probability distribution on $S_i$, the set of them is a simplex $\Delta_i$,
and payoffs under mixing are expectations.

### The discovery

Antoine Augustin Cournot found the equilibrium of a two-firm quantity game in
1838, an instance of the idea a century before it was named; John von Neumann
and Oskar Morgenstern treated the two-player zero-sum case in 1944. The general
definition and the existence proof are John Nash’s: a short note in the
Proceedings of the National Academy of Sciences in 1950, a fuller paper in the
Annals of Mathematics in 1951.

Nash called the objects “equilibrium points”; the label “Nash equilibrium”
came later, as did the refinements — Selten’s subgame perfection in 1965,
Harsanyi’s incomplete information in the late 1960s, Maynard Smith and Price’s
evolutionarily stable strategy in 1973. The proof used a fixed-point theorem
Shizuo Kakutani had published in 1941, and Nash, Harsanyi and Selten shared the
economics Nobel in 1994. These dates are standard but not yet checked against
the bibliography.

### The insight

The mechanism is a fixed point, and a fixed point needs convexity. Pure
strategies are a finite set, and a map from a finite set to itself need not have
a fixed point: matching pennies has none. Randomising replaces that set with a
simplex, which is convex and compact, and replaces the best-reply function with
a correspondence, which is what Kakutani’s theorem accepts.

Two properties must hold, and both are easy once randomisation is in place. Best
replies to a fixed profile form a face of the simplex, hence a nonempty convex
set; and the correspondence varies upper hemicontinuously, because payoffs are
continuous in the probabilities. The product therefore maps a compact convex set
to convex subsets with a closed graph, and Kakutani supplies a point inside
every player’s correspondence.

### The demonstration

Two players choose Stag or Hare at once. Stag succeeds only if both choose it;
Hare is worth something either way. The row player’s payoffs are

$$
\begin{pmatrix} 4 & 0 \\ 3 & 3 \end{pmatrix},
$$

rows for Stag and Hare, columns for the opponent’s choice; symmetry lets one
matrix serve both.

If the opponent plays Stag with probability $q$, Stag pays $4q$ and Hare pays
$3q+3(1-q)=3$. The two are equal at $q=3/4$; above that Stag is the better
reply, below it Hare is.

Three profiles pass the test. (Stag, Stag): against a certain Stag, $4>3$.
(Hare, Hare): against a certain Hare, $3>0$. And the mixed profile in which each
plays Stag with probability $3/4$: against $q=3/4$, Stag pays $3$ and Hare pays
$3$, so every mixture pays $3$ and no deviation improves on it.

The decisive check is the mixed one, where indifference must be exact. At
$q=1/2$ the same arithmetic gives Stag $2$ and Hare $3$, so $(1/2,1/2)$
fails. The best-reply correspondence jumps at $q=3/4$, and its graph meets the
diagonal three times — the fixed-point argument drawn in one dimension.

### The significance

Auction design is the clearest application: the spectrum auctions governments
ran in the 1990s were specified by analysing the equilibria of the proposed
rules. The concept also gave computer science a measure of the cost of selfish
behaviour. When every driver takes the currently fastest route, the equilibrium
can take up to four thirds as long as the best coordinated arrangement, provided
travel times grow linearly with load.

Existence is not an algorithm: finding a Nash equilibrium of a general finite
game is complete for the complexity class PPAD, shown in 2006 by two independent
groups.

### The connections

**[133](#w133)**, the Brouwer fixed-point theorem, is the engine, in the
correspondence form Kakutani proved: the best-reply map carries the product of
the players’ simplices into itself, and a fixed point is exactly a profile no
one can improve alone.
**[251](#w251)**, Lotka–Volterra, states the same indifference for
populations — the interior steady state is where no species can grow by changing
its own behaviour — and the closed orbits around it show that such a point need
not attract. **[252](#w252)**, the Price equation, splits change into selection
and transmission; the selection term vanishes when every surviving strategy
earns the same payoff — the mixed-equilibrium condition in the language of
inheritance.

### The reflection

The definition asks little of each player in isolation and nothing of them
together. That is why it exists in every finite game, and why it settles so
little alone. It tells you which profiles survive the question “would I do
better on my own?”; not that the answer is good, or unique, or reachable.
