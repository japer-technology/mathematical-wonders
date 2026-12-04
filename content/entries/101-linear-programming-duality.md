---
id: '101'
slug: linear-programming-duality
title: Linear programming duality
part:
  numeral: VII
  slug: linear-algebra
  title: Linear Algebra
discipline: linear algebra
themes:
  - linear-algebra
expression:
  kind: math
  latex: \max\,c^{\top}x\quad\text{subject to}\quad Ax\le b,\ x\ge 0
  source: null
  confidence: high
  notes:
    - authored display; this entry replaces the wonder formerly at this ID under the author-approved selection swap recorded in docs/selection-swaps.md (2026-12-02); no imported source string exists
symbols:
  - symbol: c
    meaning: the profit vector, one entry per activity
    status: verified
  - symbol: x
    meaning: the decision vector, the amounts chosen
    status: verified
  - symbol: A
    meaning: the constraint matrix; b the resource limits, so that Ax ≤ b says the plan respects every resource
    status: verified
  - symbol: y
    meaning: the dual vector of resource prices
    status: verified
  - symbol: c·x
    meaning: the objective to maximise; b·y the dual objective to minimise
    status: verified
connection: "a proposed solution ↔ a bound that certifies it cannot be improved"
payoff: "The distinction between finding a good answer and proving that no better one exists, via a bound any feasible certificate supplies"
connections:
  - '097'
  - '025'
  - '199'
sources:
  - kantorovich1939
  - gale1951
status: editorial-review
accessibility:
  spoken: Maximise the profit c dot x by choosing nonnegative quantities x subject to the resource constraints A x at most b. The dual problem minimises the total resource price b dot y with nonnegative prices y, subject to each activity being priced at or above its profit; when both problems are feasible and bounded, the two optimal values are equal.
  equations:
    - alt: "The dual problem: minimise b transpose y subject to A transpose y greater than or equal to c, with y nonnegative."
      note: the dual of the displayed problem
  status: auto
editorial:
  imported: false
  word_count: 866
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
    - new entry authored by the editor under the author-approved selection swap of 2026-12-02 (docs/selection-swaps.md); the history of the displaced wonder remains in the archive and in git history
    - mathematical review by the author not yet recorded
    - the historical account is partly recorded in the bibliography (kantorovich1939, gale1951), whose record details were checked against published records on 2026-12-04; the Dantzig 1947 and von Neumann attributions still need keys
    - spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
---
### The wonder

Finding a good answer and knowing no better answer exists are different jobs.
The first is search: try candidates, keep the best. The second needs a
certificate: a bound that every possible answer must respect, met by the answer
in hand. Linear programming duality is the cleanest setting where both jobs
meet. Every linear optimisation problem carries a companion problem, and any
feasible answer to the companion produces a bound on the original. When the
bound is met, the search can stop: optimality has been certified, not merely
claimed.

### The expression

The displayed problem is the primal: choose quantities $x$ to maximise a profit
$c·x$ subject to resource constraints $Ax≤b$ and non-negativity $x≥0$. The
dual turns the same data around: choose resource prices $y≥0$ to minimise the
total price $b·y$ subject to $A^{⊤}y≥c$, the condition that every activity is
priced above its profit. Weak duality is the one-line fact that any feasible
$x$ and $y$ satisfy $c·x≤b·y$: every primal candidate is bounded by every dual
candidate. Strong duality, the theorem, says the two optima are equal whenever
both problems are feasible and bounded.

### The meaning

Geometrically the feasible region is a polyhedron — the intersection of
half-spaces — and the objective is a direction; the optimum is reached at a
vertex. The dual variables price the resources, and the dual constraints say
the prices make no activity profitable at the margin. The equality of the two
optima then says: at optimality, resources are priced exactly as much as their
best use earns. A certificate for the primal optimum is simply a dual solution
with the same value; verifying it is multiplication, not search.

### The symbols

$c$ is the profit vector, one entry per activity. $x$ is the decision vector,
the amounts chosen. $A$ is the constraint matrix and $b$ the resource limits,
so $Ax≤b$ says the plan respects every resource. $y$ is the dual vector of
resource prices. $c·x$ is the objective to maximise; $b·y$ the dual objective
to minimise.

### The discovery

The subject assembled from several directions. Leonid Kantorovich formulated
production-planning problems of this form in 1939 in the Soviet Union. George
Dantzig devised the simplex method in 1947, a vertex-walking algorithm that
made large instances solvable. John von Neumann recognised the connection with
game theory and the minimax theorem. Strong duality was established by Gale,
Kuhn and Tucker in 1951. The Kantorovich and Gale–Kuhn–Tucker attributions are recorded in the
bibliography, and the record details were checked on 2026-12-04.

### The insight

Weak duality is a chain of two safe steps. Since $y≥0$, multiplying each
constraint of $Ax≤b$ by the matching price and adding gives $y^{⊤}Ax≤y^{⊤}b$.
Since $x≥0$, multiplying each dual constraint $A^{⊤}y≥c$ by the matching
quantity and adding gives $c^{⊤}x≤y^{⊤}Ax$. Chained together: $c·x≤b·y$. The
prices and the quantities are the two halves of one sandwich, and the theorem
says the sandwich can close.

### The demonstration

Maximise $3x_1+2x_2$ subject to $x_1+x_2≤4$, $2x_1+x_2≤5$, $x_1,x_2≥0$. The
feasible region is a quadrilateral with vertices $(0,0)$, $(5/2,0)$, $(0,4)$
and the crossing point of the two lines, $(1,3)$. The objective takes values
$0$, $7.5$, $8$ and $9$; the best is $9$ at $(1,3)$.

The dual minimises $4y_1+5y_2$ subject to $y_1+2y_2≥3$, $y_1+y_2≥2$,
$y_1,y_2≥0$. The candidate $y=(1,1)$ is feasible — both constraints hold with
equality — and has value $9$. Weak duality says every primal value is at most
every dual value, so no primal plan can exceed $9$; the plan $(1,3)$ achieves
$9$. Optimality is certified. The certificate is a price vector, and checking
it took no search at all.

### The significance

Duality gave optimisation its notion of proof. The pattern — a bound that
witnesses optimality — reappears in the network theorem of **[025](#w025)** and
in the variational principles of mechanics. The economic reading made dual
variables into shadow prices, the marginal worth of a resource, and the
algorithmic reading produced a subject: later methods solved linear programmes
in time polynomial in the input size. The contrast is instructive: the integer
version of the same problem, where quantities must be whole numbers, has no
such certificate, and that absence is one face of the P-versus-NP question.

### The connections

**[097](#w097)** is the computational engine underneath: the simplex method
pivots like elimination, row by row, at each vertex. **[025](#w025)** carries
the same construction-meets-certificate pattern on networks. **[199](#w199)** is
the same idea in a different uniform: a global criterion — one number per path —
equivalent to local laws.

### The reflection

The word “dual” promises symmetry, and the promise is kept: the dual of the
dual is the primal. But the real prize is the division of labour. Searching
explores; dualising certifies. A practitioner who can do only the first never
knows when to stop; one who can do only the second never starts. Linear
programming is where the two habits learned to speak to each other.
