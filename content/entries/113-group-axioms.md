---
id: '113'
slug: group-axioms
title: Group axioms
part:
  numeral: VIII
  slug: algebra-symmetry
  title: Algebra, Symmetry & Structure
discipline: abstract algebra
themes:
- groups
- symmetry
- abstract-algebra
expression:
  kind: math
  latex: '(ab)c=a(bc),\quad\exists\,e:ea=ae=a,\quad\exists\,a^{-1}:aa^{-1}=e'
  source: closure, associativity, identity, inverses
  confidence: medium
  notes:
  - 'formalised here as the standard statement; the imported source string is kept unchanged'
symbols:
- symbol: G
  meaning: the set of elements on which the operation is defined
  status: unverified
- symbol: '·'
  meaning: the binary operation; a dot b is the result of combining a with b
  status: unverified
- symbol: e
  meaning: the identity element, which leaves every element unchanged when combined with it
  status: unverified
- symbol: a^{-1}
  meaning: the inverse of the element a, the element that undoes it
  status: unverified
- symbol: '|G|'
  meaning: the order of the group, the number of its elements
  status: unverified
connection: "a set with a reversible rule of combination ↔ every symmetry of every object"
payoff: "The omission that makes the definition powerful: saying nothing about what the elements are lets one theorem cover many objects"
connections:
- '114'
- '115'
- '120'
sources: []
status: editorial-review
accessibility:
  spoken: A group is a set with a rule for combining two elements that always stays inside the set, is unaffected by regrouping, possesses a do-nothing element, and gives every element an undo.
  equations:
  - alt: The product a b is rewritten as the product c b times a b, regrouped twice using associativity, reduced to c b using the one-sided inverse of b, and so equals e. A second line shows a e equals a, so e is also a right identity.
    note: the derivation that one-sided axioms give the two-sided versions
  equations:
    - alt: "The uniqueness chain: a b equals e times a b, which equals c b times a b, then c times b a b, then c times b a times b, and finally c e b, which is c b, which is e."
  status: auto
editorial:
  imported: false
  word_count: 1240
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
  - the four clauses are shown not to be independent, but a separate independence proof for each clause is not given
  - the Cayley (1854) and von Dyck (1882) attributions were checked and confirmed; Weber (Lehrbuch der Algebra, 1895–96) and Huntington (Bulletin of the American Mathematical Society 8, 1902, 296–300) are now recorded in the bibliography
  - claim c3 carries no bibliography basis; the one-sided derivation itself was checked by recomputation and is correct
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

A definition is not usually a discovery. These four clauses look like the least
interesting page of an algebra course, yet they are where mathematics stopped
treating a symmetry as a picture of one object and started treating it as an
element of a structure. Rotations of a cube, the integers under addition and the
six rearrangements of three letters obey the same rules, so one theorem covers
all three. What the clauses leave out is the point: they say nothing about what
the elements are. That omission lets one argument serve a rotation group and a
number system together. Remove associativity and the string $abc$ stops meaning
anything; remove inverses and cosets stop partitioning the group.

### The expression

The source string is a list of four conditions, so this is a definition rather
than an equation or a theorem. Its ingredients are a set $G$ and a binary
operation on it. Closure asks that $ab$ lie in $G$ whenever $a$ and $b$ do;
associativity asks that $(ab)c=a(bc)$; identity asks for an element $e$ with
$ea=ae=a$ for every $a$; inverses asks that each $a$ have some $b$ with
$ab=ba=e$.

The list presents the idea rather than minimising it. Closure is really a
condition on the operation’s type, since a binary operation on $G$ is by
definition a map $G\times G\to G$, and the two-sided clauses for identity and
inverses weaken to one-sided ones without changing which structures qualify.
Commutativity is deliberately absent: a group with $ab=ba$ always is called
abelian.

### The meaning

The axioms are a contract about cancellation. Each clause buys one move that a
proof may make: closure keeps a product inside the set, associativity lets
brackets be dropped, identity lets an element be introduced or deleted, and
inverses let an equation be solved. Every theorem in the subject follows from
those four permissions.

The mental model is that the elements are verbs. An element names a way of
moving, not a thing, and composition is doing one move after another. Read that
way, associativity claims that doing $a$, then $b$, then $c$ is unambiguous
without brackets. The identity is standing still and an inverse is the same move
run backwards.

### The symbols

$G$ is the underlying set and $|G|$ is its order. The operation is written
multiplicatively, so $ab$ means $a$ combined with $b$; the dot in $a\cdot b$ is
a placeholder for whatever rule is in force. It need not be commutative, so $ab$
and $ba$ may differ.

$e$ is the identity, and there is exactly one: if $e$ and $f$ both qualify then
$e=ef=f$. Inverses are unique too, since $ab=ba=e$ and $ac=ca=e$ give
$b=be=b(ac)=(ba)c=ec=c$. The notation $a^{-1}$ says nothing about reciprocals;
it is the general name for the undo move.

### The discovery

Definitions have a paper trail rather than a date, and this trail has now been
traced to its primary sources. Cayley set out an abstract definition of a group in
an 1854 paper on the symbolic equation $\theta^{n}=1$, when nearly every known
example was a set of permutations, and it was largely ignored for decades. The
textbook version arrived with the rewriting of algebra in the 1880s and 1890s,
in the work of von Dyck and Weber. Around 1900 Huntington checked which clauses
of rival axiom systems were independent.

What is not in doubt is the direction of travel. The axioms were extracted from
permutation groups and then described objects their authors had not considered:
symmetry groups of crystals, of fields, of equations.

### The insight

The clause that does the work is associativity. From associativity and inverses
one lemma follows: for a fixed $a$, the map $x\mapsto ax$ is a bijection of $G$,
with inverse $x\mapsto a^{-1}x$. Injectivity is cancellation, since $ax=ay$
gives $x=a^{-1}(ax)=a^{-1}(ay)=y$.

Everything downstream is that bijection in different clothes. A coset is its
image on a subgroup, so all cosets have the size of the subgroup and they
partition $G$; that is Lagrange’s theorem. The left regular representation is
the same map with the subgroup trivial, which is Cayley’s theorem. An orbit is
the image of $g\mapsto g\cdot x$, and its fibres are cosets of a stabiliser.

So the axioms are one requirement in four instalments: make $x\mapsto ax$ a
permutation of $G$, and make those permutations compose the way the group does.

### The demonstration

The eight symbols $\pm1,\pm i,\pm j,\pm k$ obey the rules
$i^{2}=j^{2}=k^{2}=-1$, $ij=k$, $jk=i$, $ki=j$, and the reverse products
negated, so that $ji=-k$. Checking all sixty-four ordered products returns an
element of the set every time, so the operation is closed. Checking all five
hundred and twelve ordered triples confirms associativity; $1$ acts as an
identity; and every symbol has a two-sided inverse, since $(-1)^{2}=1$ and
$i(-i)=1$. The eight symbols form the quaternion group $Q_{8}$.

The check proves the axioms for one group, but it shows what prose hides.
Multiplication is not commutative: $ij=k$ while $ji=-k$.
Associativity still has content, because $(ij)k=k^{2}=-1$ and $i(jk)=i^{2}=-1$
agree, and that agreement is the licence to write $ijk$ without brackets.

The four clauses are also not independent as written. Suppose only that $e$ is
a left identity, $ea=a$ for every $a$, and that every $a$ has a left inverse
$b$ with $ba=e$. Choose such a $b$ and choose $c$ with $cb=e$. Then

$$
ab=e(ab)=(cb)(ab)=c\bigl(b(ab)\bigr)=c\bigl((ba)b\bigr)=c(eb)=cb=e,
$$

so $b$ is a right inverse of $a$ as well. Then $ae=a(ba)=(ab)a=ea=a$, so $e$ is
a right identity too. Two one-sided clauses deliver the two-sided versions.

### The significance

A theorem proved from the axioms is proved once for every instance. That economy
is why Lagrange’s theorem, Cayley’s theorem and the orbit–stabiliser theorem
could each be proved for permutations in the nineteenth century and then
recognised, decades later, as one theorem each.

The transfer works only because the axioms mention nothing about rotations,
atoms or fields. A crystallographer sorting lattices into the 230 space groups
and a physicist labelling states by representations of a gauge group check the
same four clauses and quote the same theorems. When the transfer fails, some
clause has quietly been dropped.

### The connections

**[114](#w114)** is the first dividend: Lagrange’s theorem is the bijection
$x\mapsto ax$ applied to a subgroup, and the divisibility conclusion disappears
as soon as inverses are dropped. **[115](#w115)** applies the same bijection
with the subgroup trivial and finds every group inside a permutation group, so
the axioms describe exactly the structures that permutations already realise.
**[120](#w120)** closes the loop: a quotient is a group only when the subgroup
is normal, and normality is what makes multiplication of cosets well defined.

### The reflection

The axioms do not record what a symmetry looks like. They record what can be
done with one, and that turns out to be enough for every theorem in this part of
the book. The compression is the achievement: four clauses, no pictures, and a
theory that applies wherever a move can be undone.
