---
id: '168'
slug: error-correcting-codes
title: Error-correcting codes
part:
  numeral: XI
  slug: information-computation
  title: Information & Computation
discipline: information and computation
themes:
  - information
  - computation
expression:
  kind: math
  latex: d\ge 2t+1
  source: null
  confidence: high
  notes:
    - authored display; this entry replaces the wonder formerly at this ID under the author-approved selection swap recorded in docs/selection-swaps.md (2026-12-02); no imported source string exists
symbols:
  - symbol: n
    meaning: the block length; k the number of message symbols, so the code uses n minus k parity symbols
    status: verified
  - symbol: d
    meaning: the minimum Hamming distance between distinct codewords
    status: verified
  - symbol: t
    meaning: the number of errors the decoder is guaranteed to correct
    status: verified
  - symbol: ⊕
    meaning: addition modulo two, the arithmetic of parity
    status: verified
  - symbol: p₁, p₂, p₃
    meaning: parity bits in the worked example
    status: verified
connection: "deliberate redundancy ↔ the recovery of a damaged message"
payoff: "The one error-correcting procedure the reader can perform at a desk, and the distance bound that says why it works"
connections:
  - '165'
  - '122'
  - '097'
sources:
  - hamming1950
  - shannon1948
status: editorial-review
accessibility:
  spoken: "The minimum Hamming distance d of a code satisfies d at least two t plus one exactly when the code corrects t errors: the balls of radius t around distinct codewords are then disjoint, so a word damaged in at most t places sits nearer its own codeword than any other."
  equations:
    - alt: The codeword zero one one zero zero one one, followed by the three parity sums and their interpretation as the address of the damaged position.
      note: the worked encode–damage–recover sequence
  status: auto
editorial:
  imported: false
  word_count: 931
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
    - the historical account is partly recorded in the bibliography (hamming1950, shannon1948); the hamming1950 record details were checked against published records on 2026-12-04; the Golay 1949 attribution still needs a key
    - spoken descriptions were hand-authored on 2026-12-04; review by a screen-reader user is still required
  review_proposed:
    - math
    - history
    - editorial
  review_confirmed: []
---
### The wonder

A compact disc survives a scratch, a memory chip survives a flipped bit, a
spacecraft replies across the solar system through a channel full of noise.
The common trick is redundancy — but not the naive kind that repeats each bit
three times. Codes add the redundancy as a pattern of relations, so that a
damaged message can be corrected rather than merely detected, and the reader
can perform the whole procedure at a desk: encode a short message, damage one
of its seven bits, and recover the message by arithmetic. The entry shows how.

### The expression

The displayed inequality is the condition that makes correction possible.
The Hamming distance between two binary words is the number of positions in
which they differ. A code of minimum distance $d$ can correct $t$ errors
exactly when $d≥2t+1$: balls of radius $t$ around the codewords are then
disjoint, so a word damaged in at most $t$ places sits closer to its original
codeword than to any other. Distance is the currency, and the inequality
prices it.

### The meaning

A code is a subset of the binary words of length $n$; the codewords are the
messages in encoded form. Correcting means mapping every received word to the
nearest codeword. The inequality organises this: with $d=3$, single errors are
correctable but double errors can land a word closer to a different codeword,
so the decoder would silently decode wrongly. Codes trade length for
protection — $n$ transmitted symbols carry $k$ message symbols — and the
theorem of **[165](#w165)** says the trade can be arranged so that reliable
communication is possible at any rate below capacity. Codes are the
constructive half of that theorem.

### The symbols

$n$ is the block length and $k$ the number of message symbols, so the code
uses $n-k$ parity symbols. $d$ is the minimum Hamming distance between distinct
codewords. $t$ is the number of errors the decoder is guaranteed to correct.
$⊕$ denotes addition modulo two, the arithmetic of parity. $p_1,p_2,p_3$ are
parity bits in the worked example.

### The discovery

Richard Hamming devised the code below at Bell Labs, published in 1950, with
the explicit goal of building a machine that detects its own errors and
repairs them. Claude Shannon’s 1948 analysis had already proved reliable
communication possible in principle; Hamming supplied the first practical
instance. Marcel Golay had constructed related codes in a 1949 letter. The attributions are recorded in the bibliography, and the record details were
checked on 2026-12-04.

### The insight

The geometry of the cube does the thinking. The binary words of length $n$ are
the corners of an $n$-dimensional cube, and Hamming distance is steps along
edges. A code of minimum distance $d$ is a packing of balls of radius
$(d-1)/2$ at some corners; correction is finding which ball the received word
landed in. The inequality $d≥2t+1$ is exactly the statement that balls of
radius $t$ do not overlap. Parity checks are the second idea: each check
selects a subset of positions and requires their sum mod two to be zero, so the
codewords form the solution set of linear equations — the linear algebra of
**[097](#w097)** in miniature, over two elements.

### The demonstration

The Hamming $(7,4)$ code sends four message bits as seven, protecting them
against any single error. Place the message bits $b_1b_2b_3b_4$ in positions
$3,5,6,7$ and add three parity bits: $p_1$ covers positions $1,3,5,7$,
$p_2$ covers $2,3,6,7$, $p_3$ covers $4,5,6,7$, each chosen so its set sums to
zero mod two.

Encode the message $1011$. The message bits are $b_1=1,b_2=0,b_3=1,b_4=1$, so
$p_1=1⊕0⊕1=0$, $p_2=1⊕1⊕1=1$, $p_3=0⊕1⊕1=0$, and the codeword in positions
$1$–$7$ is $0\,1\,1\,0\,0\,1\,1$.

Damage position $6$: the received word is $0110001$. Recompute the three sums
over the received word: the first gives $0⊕1⊕0⊕1=0$, the second
$1⊕1⊕0⊕1=1$, the third $0⊕0⊕0⊕1=1$. The results, read as the binary number
$110$, equal $6$: the sum that failed identifies the damaged position. Flip
position $6$ and the message $1011$ is recovered. One error, three sums,
message restored.

### The significance

Error-correcting codes run the digital world: memory, disks, compact discs,
QR codes, satellite links. The linear version shown here generalises along two
axes — longer codes correct more errors, and codes built over larger alphabets
use the finite fields of **[122](#w122)** — and the subject became a meeting
point of algebra, geometry and probability. The deep fact remains the one this
entry exhibits: distance is what makes correction possible, and redundancy
spent as pattern rather than repetition buys protection at a price repetition
cannot match.

### The connections

**[165](#w165)** is the ceiling: capacity says how much reliable communication
is possible, and codes approach it from below. **[122](#w122)** supplies the
arithmetic of the best codes, whose alphabet is a finite field. **[097](#w097)**
is the machinery: encoding and syndrome decoding are linear equations over two
elements.

### The reflection

Noise is usually the enemy of structure. Here it is the reason for structure:
the code adds relations precisely so that damage breaks them in a way that
names itself. A corrupted codeword is not merely wrong; it is wrong in a
direction that points at the error, and the arithmetic of parity turns that
direction into an address.
