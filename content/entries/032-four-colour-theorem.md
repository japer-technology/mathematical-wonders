---
id: '032'
slug: four-colour-theorem
title: Four-colour theorem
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
  latex: '\chi(G)\le 4\quad(G\ \text{planar})'
  source: Every planar map is 4-colourable
  confidence: medium
  notes:
    - formalised here as chi(G) <= 4 for planar G; the imported source stays verbal because its graph-theoretic form is clearer in prose
symbols:
  - symbol: χ(G)
    meaning: the chromatic number of G, the fewest colours a proper colouring needs
    status: unverified
  - symbol: G
    meaning: a finite planar graph representing the adjacency of map regions
    status: unverified
  - symbol: V(G)
    meaning: the set of vertices of G
    status: unverified
  - symbol: c
    meaning: a colouring function assigning one colour to each vertex or map region
    status: unverified
  - symbol: K₄
    meaning: the graph on four vertices with every pair joined by an edge
    status: unverified
  - symbol: u, v
    meaning: arbitrary vertices of G; in the colouring condition they are joined by an edge
    status: unverified
  - symbol: V
    meaning: the number of vertices in the planar triangulation
    status: unverified
  - symbol: E
    meaning: the number of edges in the planar triangulation
    status: unverified
  - symbol: F
    meaning: the number of faces in the planar triangulation
    status: unverified
connection: "local adjacency ↔ a universal bound of four colours"
payoff: "The discharging method that turns a global colouring question into local bookkeeping of charges on vertices and faces"
connections:
  - '027'
  - '129'
  - '143'
sources: []
status: editorial-review
accessibility:
  spoken: >-
    Every planar map can be coloured with four colours so that no two regions
    sharing a boundary edge carry the same colour.
  equations:
    - alt: c maps the vertices of G to the set of colours one, two, three and four, with adjacent vertices receiving different values.
      note: graph-theoretic restatement of the theorem
    - alt: three times F equals two times E, and V minus E plus F equals two.
      note: the planar counting relations used in the proof outline
  status: auto
editorial:
  imported: false
  word_count: 1057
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
    - the Francis Guthrie attribution of 1852 and the later Robertson-Sanders-Seymour-Thomas proof rest on sources now recorded in the bibliography as may1965 and robertson1997
    - the formal-verification literature is now recorded in the bibliography as gonthier2008, though its account has not been independently checked
    - an independent combinatorics review is required for the proof outline
    - the display-equation descriptions need review by a screen-reader user
    - claim c1 now rests on appel1976; claims c2, c3 and c4 still lack bibliography sources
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

A map may have a coastline that turns into a filigree, a hundred islands and
borders that meet in alarming patterns. It still needs no fifth colour. That claim
is easy to state because it ignores every feature that makes a map look geographic:
area, length, direction and scale do not matter. Only adjacency matters.

The surprise is not that a particular map can be coloured. A greedy colouring
method handles many maps immediately. The surprise is a uniform limit. Whatever
finite arrangement of regions is drawn on a sphere or a plane, four colours suffice
when regions that share a boundary segment must differ. Touching at one corner
does not count as adjacency.

### The expression

The clean formulation uses a planar graph. Put a vertex in every region and join
two vertices when their regions share an edge. The theorem says that there is a
function

$$
c:V(G)\longrightarrow\{1,2,3,4\}
$$

such that $c(u)\ne c(v)$ whenever $u$ and $v$ are joined by an edge. A map
has a planar dual graph of this kind, so the map language and graph language
describe the same colouring problem from opposite sides of the drawing.

### The meaning

“Four-colourable” means “at most four-colourable”. A map that needs only two or
three colours is still a four-colour theorem case. Nor does the theorem claim that
four colours are more attractive or easier to use. It sets a worst-case bound.

The sphere is the more natural surface because it has no special outer region. A
planar map becomes a spherical one by adding the point at infinity, and a spherical
map can be opened at any one region and drawn on the plane. The theorem changes
when the surface changes. Maps on a torus, for example, can require more colours
because a handle permits adjacency patterns that a sphere forbids.

### The symbols

$G$ denotes the graph made from the map, and $V(G)$ is its vertex set. The
colouring $c$ assigns a label from a set of four labels to each vertex. The labels
need not be pigments: they might be radio channels, exam slots or storage classes,
provided only that adjacent items receive different labels. $K_4$ is the complete
graph on four vertices. It provides a small configuration in which every pair of
vertices conflicts with every other, so four colours can genuinely be necessary.

### The discovery

This historical section is **unverified for publication** because the works behind it have not yet been checked in detail. The
problem is conventionally traced to Francis Guthrie in 1852. After several failed
proofs, Kenneth Appel and Wolfgang Haken announced a computer-assisted proof in
1976. A later proof by Robertson, Sanders, Seymour and Thomas used the same broad
strategy with a smaller unavoidable set of configurations. These dates and
attributions need checked source records before this entry can advance.

The historical controversy was not merely about whether a computer was allowed in
mathematics. It concerned the object that readers were being asked to trust: a long
case analysis, the program implementing it, and the machine execution. That
question changed how mathematicians discussed reproducibility and formal proof.

### The insight

Assume, for contradiction, that some planar graph cannot be coloured with four
colours, and choose a smallest such counterexample. It can be shown to have a very
rigid shape. In particular, after standard reductions it is a triangulation: every
face is a triangle.

For a triangulation with $V$ vertices, $E$ edges and $F$ faces, edge-face counting
and Euler’s formula give

$$
3F=2E,\qquad V-E+F=2.
$$

Together they imply $E=3V-6$, so the average vertex degree is less than six. Some
vertex has degree at most five. That observation does not finish the proof, but it
begins the discharging method: distribute a numerical charge over vertices and
faces, then show that a hypothetical smallest counterexample would be forced to
contain one of a finite set of local patterns.

Each pattern is proved reducible. If it occurred, it could be replaced by a smaller
piece, four-coloured, and then restored without creating a conflict. An unavoidable
set is a list guaranteed to occur; a reducible set is a list forbidden in a smallest
counterexample. A list with both properties leaves no smallest counterexample.

### The demonstration

The lower bound already has a compact witness. Draw $K_4$ in the plane: it has
four vertices, with an edge between every pair. Choose a colour for one vertex.
Every remaining vertex is adjacent to it, so none may use that colour. Choose a
second colour for another vertex; the remaining two cannot use either chosen
colour. The third vertex needs a third colour, and the final vertex is adjacent to
all three earlier vertices, so it needs a fourth.

This proves that the number four cannot be replaced by three. The difficult half is
sufficiency. The reduction-and-discharge argument above explains its shape, but a
full proof needs the finite configuration list and a verification that every listed
configuration is reducible. That finite verification is where computation enters;
it is not a picture-based argument that can be reconstructed from the theorem
statement alone.

### The significance

The theorem made a lasting distinction between discovery, proof and checking.
A program may search for a strategy, but its output becomes part of a proof only
when the mathematical reduction tells us what the program must verify and the
implementation can be independently checked. That standard now matters in areas
where exhaustive cases exceed what one reader can inspect by hand.

The result also belongs to the larger subject of graph colouring. The planar
assumption is the source of the four-colour bound; without it, complete graphs of
arbitrarily large size require arbitrarily many colours. A geometric restriction has
become a combinatorial guarantee.

### The connections

**[129](#w129)** supplies Euler characteristic, the count behind the average-degree
argument. **[143](#w143)** explains why the topology of the surface matters: a
sphere and a torus do not admit the same map-colouring bounds. **[027](#w027)**,
Burnside’s lemma, addresses a different colouring question: how to count
colourings once symmetries identify arrangements that look the same.

### The reflection

Four colours are enough because a planar map cannot sustain arbitrary local
complexity everywhere at once. Euler’s count turns a global surface constraint into
a forced local weakness. The proof succeeds by finding and exhausting that
weakness, not by colouring maps one at a time.
