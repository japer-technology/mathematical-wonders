# 02 · Editorial style guide

The standard every entry is held to. It is an editorial guide, not a formula: the
best entries break it in a way that earns the break.

## 1. The reader

Someone intelligent, curious, and not a specialist. They will follow an argument
that is built, and they will not tolerate one that is asserted. They want to
understand *why* a result exists, not to be told that it is beautiful.

Write as though the reader has one hour, remembers the shape of an argument
better than its details, and will notice any sentence that could have appeared in
a brochure.

## 2. Voice

Concrete, calm, unimpressed by its own subject. Confidence is carried by the
clarity of the argument, not by adjectives about the mathematics.

**Prefer**

> Euler's formula appears in the *Introductio* of 1748, where Euler expands
> $e^{ix}$ and $e^{-ix}$ in series and reads the trigonometric functions off the
> sums.

**Avoid**

> One of the most beautiful and profound results in all of mathematics, Euler's
> formula is a testament to the deep interconnectedness of seemingly unrelated
> fields.

Rules of thumb:

- One idea per sentence. If a sentence has two "and"s, it is probably two
  sentences.
- Prefer the specific verb to the general one: *reads the series off*, not
  *demonstrates*.
- Never open with a definition; open with the thing that makes the result worth
  looking at, then earn the definition.
- No rhetorical questions, except the one that genuinely organises the entry.
- Humour, when it appears, is dry and about the mathematics, never about the
  reader.

Banned outright: *delve, tapestry, testament to, it is important to note,
navigate the complexities, ever-evolving, game-changer, seamlessly, leverage,
utilize, in today's world, paradigm shift, at the end of the day, revolutionize,
unlock the*. The validator flags each of these.

## 3. The ten-part architecture

The preferred shape of an entry. Present in the three exemplars
(001, 067, 256). It is a guide to the reader's experience, not a template to be
filled mechanically: a short, sharp result may merge parts; a deep one may
double them.

| Part | Job | Failure mode |
|:--|:--|:--|
| **The wonder** | Open with the thing that is strange or consequential. | Starting with history or with a definition. |
| **The expression** | Present the mathematics, typeset properly, and say what each part names. | A formula with no statement of what kind of object it is. |
| **The meaning** | Say what it says, in language a non-specialist can hold. | Restating the symbols instead of the content. |
| **The symbols** | Make every symbol comprehensible, including the ones a reader thinks are obvious. | Skipping $0$, $1$ or a squiggle because "everyone knows". |
| **The discovery** | The human story: who, when, in response to what. | Heroic narrative without evidence; dates with no source. |
| **The insight** | The one idea that makes it work, stated as plainly as it can be. | A second explanation of the meaning. |
| **The demonstration** | An example, derivation or picture that shows rather than asserts. | Restating the theorem as its own proof. |
| **The significance** | What became possible because this is true. | A list of technologies with no causal chain. |
| **The connections** | Link to other wonders by id, and say what the link *is*. | "This is related to many areas of mathematics." |
| **The reflection** | Leave something memorable and true. | A slogan. |

Length: 700–1,300 words for a fully developed entry. Nothing in the imported
manuscript reaches this; the three exemplars do. A migrated entry's 49 words are
a placeholder, not a target.

## 4. Mathematics

- **Define every symbol** where it first appears, and again in `symbols`. If it
  cannot be defined without another entry, define it in a sentence.
- **One notation per quantity** within an entry. Do not write $x$ and $x_1$ for
  the same thing.
- **Display what matters.** A display equation gets its own line; inline
  mathematics inside a sentence must still read as part of the grammar.
- **Use the standard notation** unless the entry is about notation. The
  catalogue's `expression.latex` is canonical; the body should not silently
  invent a variant.
- **Say what kind of claim you are making.** A proof is a proof, a sketch is a
  sketch, an analogy is an analogy, a conjecture is not a theorem. The words
  matter and the reader is entitled to them.
- **Never write "clearly", "obviously", "it is easy to see"** unless the claim is
  one line and you have shown the line.
- **Approximations carry their error**, even informally: "for large $n$" is a
  claim about a limit, not a hand wave.

## 5. History

- **Attribute precisely.** Name the person, the work, the year, and the venue
  where you have it: *Introductio in analysin infinitorum* (1748), not "Euler
  showed".
- **Distinguish priority from influence.** Who wrote it first and who made it
  usable are different questions with different answers.
- **Beware the anachronism.** Peano did not write in modern notation; Cauchy did
  not use $\varepsilon$ and $\delta$. If you modernise, say so.
- **Reported quotations** are labelled as reported and cited to where you found
  them. The Peirce remark in entry 067 is treated exactly this way.
- **No origin myths.** If the story of Gauss summing a series as a child is not
  documented, it does not go in.
- **Say when the historical record is uncertain.** "The attribution is
  disputed" is a complete and useful sentence.

## 6. Citation

- Every historical claim, date, and attributed remark resolves to a key in
  `research/references.bib`, via the entry's `sources` list. The validator fails
  a key that does not exist.
- Do not cite a popular summary where the primary source exists and you have
  read it. Do not cite a primary source you have not read.
- Where a bibliographic detail has not been checked, say so in the BibTeX `note`.
  That note is the difference between a bibliography and a decoration.
- Mathematics that is theorem-and-proof does not need a citation; an attribution
  does.

## 7. Language mechanics

- **British spelling**, throughout: *colour, centre, organise, recognise,
  metre, programme* (but *program* for software).
- **Typographic punctuation**: ’ for apostrophes, — for a parenthetical break,
  – for a range. The validator flags straight apostrophes in prose.
- **Numbers**: words below ten in prose (*three colours*), numerals for
  mathematical quantities and measurements (*256 entries*, *4-colourable*).
- **Hyphenate compounds before a noun**: *a computer-assisted proof*, *a
  non-equilateral triangle*; not after: *the proof was computer assisted*.
- **No scare quotes** around ordinary words.
- **Em dashes sparingly**: at most one per paragraph, never two in a sentence.

## 8. Propositions, not fake equations

Seventy-two of the author's entries state a result in words: *every planar map is
4-colourable*. These are typeset as propositions from their original text, in the
accent-ruled pull-quote, and they are classified `statement` in the catalogue.

If a canonical formula exists and adds something, put it in `expression.latex`
and change the kind to `math` — but say in `expression.notes` that the change was
editorial. Do not manufacture notation to make a sentence look like mathematics.

## 9. The editing checklist

Before an entry leaves `draft`:

- [ ] The displayed expression and the prose describe the same object.
- [ ] Every symbol is defined in the text and in `symbols`.
- [ ] Every historical claim has a `sources` key.
- [ ] No claim is stronger than its evidence; conjectures are labelled.
- [ ] The demonstration demonstrates something.
- [ ] Connections name ids that exist and say what the link is.
- [ ] Nothing repeats a paragraph from another entry.
- [ ] Spelling is British; apostrophes are typographic.
- [ ] Reading it aloud does not embarrass you.
