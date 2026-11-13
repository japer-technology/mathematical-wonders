// Pandoc template: markdown -> typst -> PDF.
// The paths are relative to the generated file in build/typst/, which is why
// the import climbs two directories to reach design/theme.typ.
#import "../../design/theme.typ": book

#book(
  (
    title: "256 Mathematical Wonders",
    subtitle: "Beautiful connections that reveal how mathematics, information and reality fit together",
    short-title: "256 Mathematical Wonders",
    author: "Eric Mourant +AI",
    edition: "First edition",
    year: "2026",
    rights: "All rights reserved.",
    isbn: "",
    publisher: "",
    language: "en",
    description: "A curated journey through 256 mathematical expressions, principles and constructions, tracing what they say, why they were discovered, and how they connect to one another.",
    paper: (width: 156mm, height: 234mm),
    margin: (
      inside: 22mm,
      outside: 18mm,
      top: 20mm,
      bottom: 22mm,
    ),
    font-size: 10pt,
    leading: 0.62em,
  ),
  [
= IX. Topology & Deep Geometry
<part-ix>
Topology studies the properties of spaces that survive bending and stretching. It turns holes, boundaries and curvature into algebraic information, revealing that geometry has a structure deeper than measurement alone.

== 129. Euler characteristic
<w129>
#figure($ chi = V - E + F $, alt: "The Euler characteristic equals the number of vertices minus the number of edges plus the number of faces of a decomposition.", supplement: none)

=== The wonder
<the-wonder>
A box has eight corners, twelve edges and six faces. Add the corners to the faces, subtract the edges, and the answer is two. A tetrahedron has four, six and four, and the same combination gives two again, although it has no parallel faces where the box has three. Dent the box, stretch it, replace its squares with triangles: the answer refuses to move.

Replace the box with a bagel and the answer becomes zero, with no change to the arithmetic. So the combination measures neither size nor shape but how the solid is assembled, and it gives the same value to every solid assembled the same way.

=== The expression
<the-expression>
The expression is a definition on its left and a theorem on its right. Read as a definition, it assigns to a space cut into finitely many cells --- vertices, edges, faces and higher-dimensional pieces --- the alternating count of those cells. Read as a theorem, it says the count does not depend on the cutting: every finite decomposition of the same space gives the same value.

For a convex polyhedron the value is 2. The hypotheses matter: the solid must be a topological ball with no handle, and a cube with a square tunnel bored through it has $chi = 0$. For a closed surface the value is fixed by the genus: an orientable surface with $g$ handles has $chi = 2 - 2 g$, which gives 2 for the sphere, 0 for the torus and $- 2$ for the double torus.

=== The meaning
<the-meaning>
The alternating sign is the whole content. A cell contributes with a sign set by its dimension: a vertex adds one, an edge subtracts one, a face adds one, a solid cell subtracts one. Anything paired with something one dimension higher disappears.

For a surface the surviving count has a reading. Let $b_0$ be the number of connected pieces, $b_1$ the number of independent loops that do not contract to a point, and $b_2$ the number of enclosed voids. Then $chi = b_0 - b_1 + b_2$. A sphere has one piece, no such loops and one void, so $1 - 0 + 1 = 2$. A torus has one piece, two independent loops --- one round the hole, one through it --- and one void, so $1 - 2 + 1 = 0$.

The count is not complete: a torus and a Klein bottle both give 0, and separating them needs a second question --- whether the surface has two sides.

=== The symbols
<the-symbols>
$V$ counts the vertices of a decomposition, $E$ the edges and $F$ the faces; $chi$ is their alternating sum. The numbers $b_k$ count independent $k$-dimensional holes, so $b_0$ counts components, $b_1$ loops and $b_2$ enclosed voids; on a surface no $b_k$ beyond $b_2$ can be nonzero. The genus $g$ is the number of handles, and $chi = 2 - 2 g$ applies only to closed orientable surfaces. The connected sum $M\#N$ is formed by removing a small disc from each surface and gluing the two boundary circles.

=== The discovery
<the-discovery>
The polyhedron formula is Euler's. Its publication history is more tangled than the textbooks allow: the relation appeared in the middle of the eighteenth century, when “polyhedron” still carried assumptions nobody had written down. The general definition --- an alternating sum of Betti numbers --- belongs to the twentieth century, when homology gave the symbol a meaning independent of any particular decomposition.

#strong[The dates, the priority order and the intermediate attributions await a check against the recorded works]. What survives without them is the shape of the development: a combinatorial observation about solids became a computable invariant of spaces.

=== The insight
<the-insight>
Refine a decomposition and watch the sum. Insert a vertex in the middle of an edge: the edge becomes two, so $V$ and $E$ each rise by one and $chi$ is unchanged. Draw a new edge across a face: the face becomes two, so $E$ and $F$ each rise by one, and again nothing changes. Every elementary subdivision is invisible to the alternating sum, and any two decompositions of a surface share a common refinement, so they agree.

That is the mechanism. $chi$ is invariant because it was built to be blind to subdivision; the alternating signs are precisely the weights that make a cell and its refinement cancel.

=== The demonstration
<the-demonstration>
The tetrahedron gives $4 - 6 + 4 = 2$. The cube gives $8 - 12 + 6 = 2$\; both surfaces are spheres, and so is the octahedron's $6 - 12 + 8 = 2$.

Build a torus from a square by gluing the left edge to the right and the top edge to the bottom. The four corners become one vertex, the two pairs of sides become two edges, and the square is one face, so $V = 1$, $E = 2$, $F = 1$ and $chi = 1 - 2 + 1 = 0$. Glue the same square with a half-twist in one pair of edges instead and the result is a Klein bottle: the same three counts, the same 0.

The projective plane uses the square differently. Identify each boundary point with the point antipodal to it: all four corners coincide, the two pairs of sides become a single edge, and $V = 1$, $E = 1$, $F = 1$, so $chi = 1$.

The genus formula agrees with these values: $2 - 2 g$ is 2 at $g = 0$ and 0 at $g = 1$. Connected sums obey

#figure($ chi\(M\#N\)= chi\(M\)+ chi\(N\)- 2\, $, alt: "Chi of the connected sum of M and N equals chi of M plus chi of N minus two.", supplement: none)

so two tori give $0 + 0 - 2 = - 2$, which is $2 - 2 dot.op 2$, the double torus.

=== The significance
<the-significance>
One consequence is a bound on planar graphs. For a simple connected planar graph with $V$ vertices, $E$ edges and $F$ faces including the outer one, $V - E + F = 2$. Every face has at least three sides and every edge borders two faces, so $3 F lt.eq 2 E$, and substituting gives $E lt.eq 3 V - 6$. The complete graph on five vertices has $V = 5$ and $E = 10$ against a bound of 9, so it cannot be drawn in the plane without crossings.

A second is geometric: Gauss--Bonnet says the total curvature of a closed surface is $2 pi chi$, so the integer computed here is also an integral of curvature.

A third is practical: a mesh reports its own genus from $V - E + F$ without measuring any length, which is how software recognises a hole in a surface.

=== The connections
<the-connections>
#strong[131], Gauss--Bonnet, turns the count into geometry: the integral of Gaussian curvature over a closed surface equals $2 pi chi$, so the number derived from corners and faces is also a total curvature.

#strong[138], homology, explains why the definition works: $chi$ is the alternating sum of Betti numbers, and that sum is unchanged by continuous deformation.

#strong[143], the classification of surfaces, uses the number: a closed surface is determined by whether it is orientable together with its Euler characteristic, so one integer and one yes-or-no answer name the surface completely.

=== The reflection
<the-reflection>
The formula counts dimensions rather than shapes. A vertex, an edge and a face differ by one dimension each, and the alternating signs are the only weights that make the count vanish under subdivision. What survives the cancellation is a count of holes, which is why bending cannot alter it and why the same subtraction reappears inside the curvature theorem.

],
)
