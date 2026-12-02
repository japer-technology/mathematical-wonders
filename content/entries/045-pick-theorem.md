---
id: '045'
slug: pick-theorem
title: Pick’s theorem
part:
  numeral: III
  slug: geometry-trigonometry
  title: Geometry & Trigonometry
discipline: geometry
themes:
  - geometry
  - trigonometry
expression:
  kind: math
  latex: 'A=I+\frac{B}{2}-1'
  source: A = I + B/2 - 1
  confidence: high
  notes:
    - the formula applies to simple lattice polygons without holes; the source string is unchanged
symbols:
  - symbol: A
    meaning: the area of the polygon measured in unit lattice squares
    status: verified
  - symbol: I
    meaning: the number of lattice points strictly inside the polygon
    status: verified
  - symbol: B
    meaning: the number of lattice points on the polygon boundary, including vertices
    status: verified
  - symbol: x, y
    meaning: the horizontal and vertical integer coordinates of lattice points in the rectangle example
    status: verified
connection: "continuous area ↔ a count of interior and boundary points"
payoff: "The gluing argument that makes the point count additive, and the warning that no such count works in three dimensions"
connections:
  - '038'
  - '129'
  - '131'
sources:
  - pick1899
status: editorial-review
accessibility:
  spoken: A equals I plus one half of B minus one, where I counts lattice points inside a simple polygon and B counts lattice points on its boundary.
  equations:
    - alt: The area of the rectangle is four times three, which equals twelve; its six interior points plus half of its fourteen boundary points minus one also equals twelve.
      note: describes the worked example
  status: auto
editorial:
  imported: false
  word_count: 977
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
    - mathematical review by the author not yet recorded
    - the spoken descriptions need review by a screen-reader user
    - "verified 2026-11-27: Pick 1899 publication details (Sitzungsberichte des deutschen naturwissenschaftlich-medizinischen Vereines für Böhmen \"Lotos\" in Prag, 19 (1899), 311-319) confirmed against MacTutor and other secondary accounts; the three-dimensional failure verified via Reeve's tetrahedra (1957); bib additions proposed for Reeve (reeve1957) and for the completed page data of pick1899"
    - "body prose: the discovery section no longer carries the unverified flag; the route into modern textbooks (Steinhaus, Mathematical Snapshots, 1969) is now stated with the publication details (fixed on 2026-11-27)"
    - the proof sketch of additivity under gluing was re-derived and checked; independent mathematical review remains open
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

A square grid may seem a crude measuring device. Here one counts points rather
than measuring side lengths or angles. Yet for a polygon whose corners land on
grid intersections, the grid determines the exact area. Count the points inside the
boundary. Count the points on it. Combine the two counts in one short expression,
and the polygon’s shape has disappeared from the calculation.

That compression has limits, which make it more interesting rather than less. The
formula is not about every planar region. It is about a polygon tied to a lattice,
and it uses the lattice as part of the geometry. Move a vertex off the grid and the
same two counts need not determine the area at all.

### The expression

For a simple lattice polygon with no holes, the displayed expression applies. A lattice
polygon has vertices with integer coordinates, such as $(0,0)$ or
$(4,3)$. “Simple” means that its boundary does not cross itself. The formula
counts all lattice points on the boundary, not only the corners. A long sloping edge
may pass through several grid points, and each of those points contributes to $B$.

The restriction against holes is essential to this form. A version for a polygon
with holes needs an extra topological correction. That is an early hint that the
constant $-1$ is recording more than a numerical accident.

### The meaning

Interior points count in whole units because they belong wholly to the region.
Boundary points count in halves because cutting a lattice polygon into pieces makes
most boundary points become shared points. The formula is balanced so that cutting
and rejoining do not change the final value.

This does not mean that every individual point owns a little square of area one or
one half. A point has no area. The weights arise from how a lattice polygon can be
assembled from elementary pieces. Pick’s theorem is a global statement about a
whole boundary, expressed through local counts.

### The symbols

$A$ is the Euclidean area in units of one grid square. $I$ counts lattice points
strictly inside the polygon, while $B$ counts points lying on its edges, including
vertices. The capital letters are counts and an area, not arbitrary coordinates. If
the grid spacing changes, the unit used for $A$ changes with it; the formula should
be read in the natural area units of that lattice.

### The discovery

The theorem was published by
Georg Pick in 1899 (Sitzungsberichte des deutschen naturwissenschaftlich-medizinischen
Vereines für Böhmen „Lotos“ in Prag 19, 311–319) and remained much less famous
than many results of comparable power. It entered the wider literature through
Steinhaus’s Mathematical Snapshots of 1969.

Its later setting is clearer than its origin story. Pick’s theorem belongs to lattice
geometry, where geometric questions are constrained by integer coordinates. In that
setting, an area formula can become a statement about counting, divisibility and
combinatorial structure.

### The insight

Define the Pick count of a lattice polygon by $I+B/2-1$. The central fact is that
this count behaves like area under a permitted cut. When two lattice polygons are
glued along a lattice edge, points in the middle of that shared edge cease to be on
the outer boundary and become interior points. The changes in $I$ and $B/2$
exactly compensate.

That additivity permits a reduction. A polygon can be triangulated, and lattice
triangles can be subdivided into simpler lattice pieces. Once the formula is
established for elementary pieces and shown to survive gluing, it holds for the
assembled polygon. This is the same strategic shape as many geometric proofs:
find a quantity that is easy on atoms and stable under composition.

### The demonstration

Take the rectangle with corners $(0,0)$, $(4,0)$, $(4,3)$ and $(0,3)$. Ordinary
geometry gives it area $4\times3=12$. Its interior lattice points have coordinates
with $x=1,2,3$ and $y=1,2$, so $I=6$. Its boundary contains $14$ lattice points:
five along each horizontal edge and four new points along each vertical edge.
Thus $B=14$.

Pick’s count gives

$$
I+\frac{B}{2}-1=6+\frac{14}{2}-1=12,
$$

which agrees with the measured area. The example is not a proof for all polygons,
but it makes the half-weight visible. The rectangle’s $14$ boundary points would
be overcounted if each supplied a full unit of area.

A full proof continues by checking suitable elementary triangles and showing that
the formula is preserved when pieces meet along lattice edges. The bookkeeping,
not a hidden appeal to visual plausibility, carries the general case.

### The significance

Pick’s theorem gives an exact bridge between discrete and continuous mathematics.
It can prove, for example, that the area of a simple square-lattice polygon is
always an integer or a half-integer. It also exposes a sharp limit: in three
dimensions, the number of interior and boundary lattice points alone does not
determine a polyhedron’s volume. The two-dimensional formula is special.

Later lattice-point theory studies what happens when a polygon is enlarged by a
whole-number factor. The resulting counts are governed by polynomials whose
leading terms encode area or volume. Pick’s theorem is a small, lucid instance of
that general relation between geometry and arithmetic.

### The connections

**[038](#w038)** gives the area of a circle from its radius; Pick’s theorem
instead gets an exact area from a discrete grid. **[129](#w129)** explains Euler characteristic, whose boundary correction
has the same topological flavour as Pick’s constant term. **[131](#w131)**,
Gauss–Bonnet, is another formula in which local geometric data sum to a global
property of a surface.

### The reflection

The formula does not make geometry disappear into arithmetic. It shows that a
lattice has already imposed enough geometry for a count to remember the area. The
answer is exact because the grid is not decoration; it is the structure doing the
measuring.
