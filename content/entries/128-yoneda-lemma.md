---
id: '128'
slug: yoneda-lemma
title: Yoneda lemma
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
  latex: '\operatorname{Nat}(\operatorname{Hom}(A,-),F)\cong F(A)'
  source: an object is determined by its maps to or from all other objects
  confidence: medium
  notes:
    - formalised here as the natural isomorphism; the imported source stays verbal
symbols:
  - symbol: C
    meaning: a locally small category, containing objects and composable morphisms
    status: unverified
  - symbol: A
    meaning: the fixed object whose relationships are being represented
    status: unverified
  - symbol: X
    meaning: an arbitrary object of the category
    status: unverified
  - symbol: Hom(A,X)
    meaning: the set of morphisms from A to X
    status: unverified
  - symbol: F
    meaning: a functor from the category to sets
    status: unverified
  - symbol: 1_A
    meaning: the identity morphism of A
    status: unverified
connection: "an object’s identity ↔ the pattern of all its morphisms"
payoff: "The upgrade from slogan to theorem: with naturality imposed, the pattern of maps determines the object up to isomorphism"
connections:
  - '113'
  - '119'
  - '126'
sources:
- yoneda1954
status: editorial-review
accessibility:
  spoken: The Yoneda lemma says that an object in a category is determined, up to isomorphism, by the natural pattern of maps between it and every other object.
  status: auto
editorial:
  imported: false
  word_count: 1013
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
    - "wave 4 verification (2026-11-27): Mac Lane's note in Categories for the Working Mathematician and his Mathematica Japonica obituary of Yoneda were consulted (secondary accounts); the lemma was named by Mac Lane after Yoneda explained it in 1954, and the 1954 paper carries the module-theoretic form; Yoneda's paper itself was not read page by page"
    - an independent category-theory review is required for the covariant and contravariant terminology
    - the spoken description needs review by a screen-reader user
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

Most mathematics identifies an object by its internal ingredients. A group has an
operation; a topological space has open sets; a vector space has addition and
scalar multiplication. The Yoneda lemma begins elsewhere. Instead of opening the
object, it asks what maps can enter it or leave it, and how those maps change when
the rest of the category changes.

The answer is unexpectedly strong. The complete, coherent pattern of those maps
determines the object up to isomorphism. Two objects that respond in exactly the
same natural way to every possible probe are isomorphic.

### The expression

The imported statement is deliberately verbal. Its standard formal form mentions
categories, set-valued functors and natural transformations, and it has both
covariant and contravariant versions. The display above adopts one of those
formulae, in the covariant form; the prose that follows keeps the notation-free
statement, which does not choose an orientation.

Fix an object $A$. For every object $X$, collect the maps from $A$ to $X$. This
collection varies systematically with $X$: whenever there is a map from $X$ to
$Y$, composition turns each map from $A$ to $X$ into a map from $A$ to $Y$. The
Yoneda lemma says that a natural way to transform this entire map-collecting
machine is determined by one datum at $A$ itself.

### The meaning

Think of each map from $A$ as an experiment performed on $A$. A numerical
measurement is too narrow an analogy, because the experiment may land in any
object and must respect every route between targets. The requirement of naturality
is what prevents arbitrary labels from being mistaken for information about $A$.

The lemma does not say that one convenient list of maps identifies an object. It
requires the whole functorial pattern and its compatibility with composition. That
is why it turns a slogan about relationships into a theorem rather than a loose
philosophy of mathematics.

### The symbols

$\mathcal{C}$ is a category: a setting with objects and morphisms, where morphisms
compose and every object has an identity morphism. $A$ is the object being probed,
and $X$ is a possible target. $\operatorname{Hom}(A,X)$ denotes the set of maps
from $A$ to $X$. A functor $F$ sends objects and maps of $\mathcal{C}$ to sets and
functions while preserving composition. The map $1_A$ is the identity of $A$; it is
the single map from which the usual proof recovers every component of a natural
transformation.

### The discovery

This historical paragraph is **unverified for publication** because the works behind it have not yet been checked in detail. Category theory was developed in the
mid-twentieth century as a language for structural relationships, and Nobuo Yoneda
published the lemma bearing his name in the 1950s. Exact dates, original wording
and the relationship between Yoneda’s work and the earlier development of category
theory need source records before this entry can advance.

The lesson does not depend on priority. Once categories treat maps as first-class
mathematical objects, the lemma is a remarkably economical answer to the question
of what those maps know.

### The insight

Suppose a natural transformation assigns to every map $f:A\to X$ an element of
$F(X)$, in a way compatible with every map between targets. Ask what it does to
$1_A$. That produces one element of $F(A)$. Naturality then forces the value at
any $f:A\to X$: apply $F$ to $f$ and to that one chosen element. There is no
freedom left.

The converse is equally direct. Start with an element of $F(A)$. For each map from
$A$ to $X$, apply $F$ to that map. The resulting assignments automatically respect
composition, so they form a natural transformation. The two constructions undo one
another. The identity map is the point at which the apparently global statement
collapses to one local piece of data.

### The demonstration

Use the category of sets and let $A$ be a one-element set containing $*$. A map
from $A$ to a set $X$ is completely determined by the image of $*$, so maps from
$A$ to $X$ are in one-to-one correspondence with the elements of $X$.

Now take the functor that sends a set $X$ to ordered pairs from $X$. A natural
assignment taking a chosen element $x$ of $X$ to a pair in $X\times X$ has no
room to choose unrelated elements of $X$: every function out of $X$ must preserve
the assignment. Evaluating at the one-element set gives only the pair $(*,*)$.
Naturality therefore forces the assignment $x\mapsto(x,x)$ for every set $X$.

This small case displays the general mechanism. The behaviour on the identity map
of the representing object determines the behaviour on all maps from it. What looks
like an infinite catalogue of compatible rules is controlled by one value.

### The significance

The lemma makes representability usable. For a covariant functor $F:\mathcal{C}
to\mathbf{Set}$, natural transformations from $\operatorname{Hom}(A,-)$ to $F$
correspond naturally to elements of $F(A)$. Dually, transformations from
$\operatorname{Hom}(-,A)$ to a contravariant set-valued functor correspond to
its value at $A$. Transformations between representables then correspond to
morphisms, with the direction fixed by the chosen convention. Universal
properties, which define an object through its maps, become a practical method
rather than a vague promise of uniqueness.

It also yields the Yoneda embedding. A category can be embedded fully faithfully
into a larger category of set-valued functors, where objects are replaced by their
full networks of maps. The objects are not lost in that replacement: the lemma is
the reason the embedding remembers them.

### The connections

**[113](#w113)** gives the axioms that make groups into algebraic objects; a group
can also be viewed categorically through its maps and actions. **[119](#w119)**
turns a map into a structural comparison through kernel and image. **[126](#w126)**
uses maps from abstract group elements to matrices, another case where structure is
known by the transformations it permits.

### The reflection

The Yoneda lemma does not claim that internal structure is unimportant. It says that
internal structure leaves a complete trace in the maps it supports, provided those
maps are compared naturally. In category theory, identity is not hidden behind the
relationships. It is recovered from them.
