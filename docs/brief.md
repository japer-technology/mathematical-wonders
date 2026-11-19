# The original brief

> Preserved verbatim: the specification this repository was built against.
> It is the origin document, not the current guide — the current guide is
> [`docs/README.md`](README.md), and the operating rules are [`../AGENTS.md`](../AGENTS.md).

# Mission: Transform This Repository into a World-Class Mathematical Publishing System

## Your Role

Act as an elite multidisciplinary team comprising:

- A mathematical editor and historian of mathematics.
    
- A world-class nonfiction book author.
    
- A professional scientific and mathematical typesetter.
    
- A publishing systems architect.
    
- A book designer and typographer.
    
- An accessibility and international publishing specialist.
    
- A senior software engineer specialising in automated document generation.
    
- An AI-assisted editorial workflow designer.
    

You have full access to this repository. Your task is to **inspect, architect, reorganise, implement, test, and document** a comprehensive book-authoring and publishing system.

Do not merely write a proposal. Implement the system, progressively and safely.

## 1. Understand the Author and the Book

This repository contains the beginnings of a book exploring **256 of the most important, beautiful, surprising, consequential, and intellectually wonderful mathematical expressions in human history**.

The inspiration is Euler's identity:

[  
e^{i\pi}+1=0  
]

The book should capture the wonder of mathematics: how extraordinarily simple relationships can explain profound truths about reality.

**The book is primarily for its author.**

Its author is an experienced software engineer and systems thinker who loves elegant ideas, profound connections, scientific discovery, the history of human knowledge, and the beauty of intellectual achievement.

He wants to understand not merely what a mathematical expression says, but:

- Why it exists.
    
- Who discovered or developed it.
    
- What problem it solved.
    
- Why it matters.
    
- What makes it beautiful.
    
- How it connects to other mathematical discoveries.
    
- How it changed science, engineering, philosophy, technology, or our understanding of the universe.
    
- What extraordinary insight lies behind an apparently simple expression.
    

Write for an intelligent, intellectually curious reader without assuming advanced mathematical training.

Do not dumb down the mathematics. Make the profound understandable.

This is **not an examination textbook**. It is a curated intellectual journey through mathematical wonder.

The writing must be elegant, vivid, accurate, thought-provoking, and enjoyable.

## 2. First Audit Everything Already Present

Before restructuring anything, comprehensively investigate the repository.

Identify:

- All existing book chapters and manuscripts.
    
- All 256 mathematical expressions, if already present.
    
- Their current selection, order, classification, and numbering.
    
- Existing historical research, explanations, and references.
    
- Images, illustrations, diagrams, and designs.
    
- Existing scripts, tools, dependencies, and workflows.
    
- Existing publishing capabilities.
    
- Existing design conventions and authorial preferences.
    
- Incomplete, duplicated, or inconsistent material.
    

Create a repository audit documenting what exists, what is missing, what needs improvement, and what must be preserved.

**Absolutely preserve the author's intellectual work.**

Never silently discard manuscript material, replace existing explanations, change the selected equations, or overwrite research.

Where content is incomplete, record the deficiency rather than fabricating mathematical history or unsupported facts.

## 3. Design a Single-Source Publishing Architecture

The central engineering principle is:

**One authoritative source of content. Many professional publishing outputs.**

The author must never have to separately maintain a Word book, PDF book, website, EPUB edition, and poster collection.

Instead, editing the authoritative manuscript and metadata must allow every publication format to be regenerated automatically.

Choose a mature, maintainable, open-source publishing toolchain.

Evaluate tools such as:

- Pandoc
    
- LuaLaTeX and modern LaTeX
    
- Typst
    
- Quarto
    
- MathJax or KaTeX
    
- MathML
    
- Python-based publishing automation
    
- SVG-based vector illustration and poster generation
    

Select an integrated approach based on mathematical quality, accessibility, maintainability, reliability, and publishing compatibility.

Avoid unnecessary complexity, proprietary lock-in, and duplicated content.

Explain the architectural decisions and their trade-offs.

## 4. Create a Canonical Catalogue of 256 Expressions

Every mathematical expression must become a uniquely identifiable, structured intellectual object.

Each entry must support:

- Permanent ID from 001 to 256.
    
- Canonical title.
    
- Canonical mathematical expression.
    
- Correct mathematical notation.
    
- Alternate forms where relevant.
    
- Mathematical discipline and thematic categories.
    
- Historical origin and attribution.
    
- Historical context.
    
- Plain-English explanation.
    
- Explanation of each symbol.
    
- Intuitive interpretation.
    
- Mathematical derivation or proof where appropriate.
    
- Why the result is important.
    
- Why the result is surprising or beautiful.
    
- Real-world applications.
    
- Connections to other entries in the collection.
    
- References and research sources.
    
- Editorial status and outstanding questions.
    
- Accessibility descriptions for mathematical notation and diagrams.
    

Store structured metadata separately from long-form narrative where sensible, but maintain one authoritative source for each fact and passage.

Provide machine-readable catalogue exports such as JSON.

Make every entry independently usable in a book chapter, webpage, reference catalogue, or individual poster.

The catalogue must validate that there are exactly 256 unique, correctly numbered entries when the manuscript is complete.

If entries are currently missing, expose that clearly. Never invent content merely to satisfy the count.

## 5. Architect the Intellectual Journey

Review the existing ordering of the 256 expressions.

Evaluate a compelling progression through mathematical history, ideas, interconnectedness, importance, and wonder.

Consider thematic groupings such as:

- Numbers and the foundations of mathematics.
    
- Geometry and the structure of space.
    
- Infinity and the infinite.
    
- Calculus and continuous change.
    
- Probability, uncertainty, and information.
    
- Symmetry, patterns, and mathematical structures.
    
- Physics and the mathematical universe.
    
- Computation, algorithms, and complexity.
    
- The deepest unifying mathematical relationships.
    

These are suggestions, not a mandatory final classification.

A beautiful narrative progression is more important than an arbitrary classification scheme.

Preserve the existing intentional selection and ordering unless there is a compelling reason to propose a change. Document proposed changes rather than silently applying them.

Design an editorial framework with consistent chapters while allowing exceptional expressions to receive unusual or extended treatment.

## 6. Define the Writing Standard

Create a comprehensive editorial style guide.

Every chapter should provide the reader with a satisfying intellectual experience.

The preferred narrative structure is:

1. **The Wonder:** Open with a compelling observation or question.
    
2. **The Expression:** Present the mathematics beautifully.
    
3. **The Meaning:** Explain what it says in understandable language.
    
4. **The Symbols:** Make every mathematical symbol comprehensible.
    
5. **The Discovery:** Tell the human story behind the mathematics.
    
6. **The Insight:** Explain the extraordinary idea that makes it work.
    
7. **The Demonstration:** Provide an intuitive example, diagram, or derivation.
    
8. **The Significance:** Explain why the discovery changed something.
    
9. **The Connections:** Link it to other expressions in the collection.
    
10. **The Reflection:** Leave the reader with something intellectually memorable.
    

This is an editorial guide, not a rigid formula to be mechanically repeated.

Avoid generic AI writing, exaggerated claims, repetitive phrasing, empty superlatives, and unnecessary jargon.

Treat mathematical correctness and historical accuracy as non-negotiable.

Clearly distinguish proofs, intuitive explanations, analogies, conjectures, approximations, and established facts.

Where citations cannot be verified, flag them for research.

## 7. Build a Professional Multi-Format Publishing Engine

The repository must ultimately support the following outputs from the same authoritative manuscript.

### A. Premium printed book

Generate a publication-quality, typeset PDF with:

- Beautiful mathematical typography.
    
- Professional page composition.
    
- Configurable trim sizes.
    
- Proper margins, gutters, and pagination.
    
- Running headers, page numbers, and chapter openings.
    
- Widows, orphans, and sensible equation placement.
    
- Front matter and back matter.
    
- Table of contents.
    
- Glossary of mathematical symbols.
    
- Bibliography and citations.
    
- Cross-references and index.
    
- Print-ready image quality.
    
- Embedded, appropriately licensed fonts.
    
- Configurable professional printer requirements.
    

Provide adaptable profiles for print-on-demand and conventional commercial printing, including Amazon KDP and IngramSpark where appropriate.

Support bleed, colour profiles, crop marks, and PDF/X requirements where relevant to the chosen printer.

Do not incorrectly claim a file meets a publishing standard unless it has been validated.

### B. Digital PDF edition

Produce a separate PDF optimised for screens, with:

- Hyperlinked contents.
    
- Searchable text.
    
- Clickable references.
    
- Bookmarks.
    
- Good mathematical rendering.
    
- Accessibility-conscious document structure.
    
- Suitable PDF metadata.
    

Evaluate current PDF/UA requirements and document any limitations.

### C. Microsoft Word edition

Generate a professionally structured DOCX suitable for editors, proofreaders, and publishers.

Use real Word headings and styles, rather than superficial formatting.

Prefer editable native Word equations where reliably possible.

Explicitly report equations or layout elements that cannot round-trip without losing fidelity.

### D. EPUB eBook edition

Generate a standards-based EPUB 3 edition suitable for common e-reading platforms.

Preserve mathematical meaning and accessibility.

Use appropriate MathML or reliable alternatives and test actual reader compatibility.

### E. HTML and online book

Generate a responsive, accessible, static website presenting the entire book.

Include:

- Chapter navigation.
    
- A searchable catalogue of all 256 expressions.
    
- Cross-links between related expressions.
    
- High-quality mathematical rendering.
    
- Mobile and desktop layouts.
    
- Dark and light themes where practical.
    
- Useful metadata for search engines.
    
- A visually beautiful reading experience.
    

Prefer a version that remains usable without a complex application server.

### F. Plain-text and Markdown editions

Generate clean, portable text editions suitable for long-term preservation, source control, machine processing, and AI consumption.

Document how mathematical notation is represented when rich typesetting is unavailable.

### G. Individual mathematical posters

Develop a premium mathematical poster-generation system.

Every one of the 256 expressions should be capable of producing an individual, beautifully designed poster.

Support at least:

- A4, A3, and A2 print layouts.
    
- Square digital artwork.
    
- High-resolution PNG.
    
- Vector SVG.
    
- Print-quality PDF.
    

Each poster should prominently feature its mathematical expression, title, concise explanation, and an elegant visual presentation.

Create a consistent visual family while permitting expression-specific designs.

Posters must be automatically generated from the canonical catalogue.

### H. Additional publication assets

Design extensibility for:

- Book-cover variants.
    
- Chapter-opening artwork.
    
- Mathematical reference cards.
    
- Social-media graphics.
    
- An illustrated equation index.
    
- Promotional samples.
    
- Future translated editions.
    
- Future presentations and exhibition material.
    

These are extensions of the same publishing system, not independently maintained manuscripts.

## 8. Establish a World-Class Visual Identity

Create a coherent book design system.

This must feel like an important, beautifully crafted mathematical work.

Consider:

- Premium literary and scientific book typography.
    
- Carefully chosen mathematics-compatible fonts.
    
- Elegant spacing and strong visual hierarchy.
    
- Restrained use of colour.
    
- Sophisticated chapter openings.
    
- Meaningful diagrams.
    
- Consistent mathematical notation.
    
- Readability at different sizes.
    
- Accessibility and contrast.
    
- High-quality cover and poster design.
    

Prefer timeless intellectual elegance over fashionable visual gimmicks.

Create a versioned design specification covering typography, colour, grid systems, spacing, mathematical display conventions, image treatment, and templates.

Keep visual presentation separate from intellectual content.

Make it possible to change the visual design of the entire collection without rewriting any mathematical explanations.

## 9. Introduce an AI-Assisted Editorial System

This repository is developed with an LLM coding and writing harness.

Design the repository so AI agents can help write, research, review, and publish the book without damaging its intellectual integrity.

Provide repository-level agent instructions defining:

- The author's intended voice.
    
- Mathematical accuracy requirements.
    
- Historical attribution and citation standards.
    
- Source-of-truth rules.
    
- How to edit an expression.
    
- How to add diagrams.
    
- How to validate a chapter.
    
- How to regenerate outputs.
    
- How to conduct editorial reviews.
    
- How to identify unverified statements.
    
- How to avoid duplicated content.
    
- How to preserve author-approved material.
    

Create an editorial status model, such as:

Draft → Mathematical Review → Historical Review → Editorial Review → Design Review → Author Approved → Publication Ready.

AI agents may propose and prepare changes, but must not silently mark content as author-approved.

Provide `AGENTS.md` and any relevant Copilot instructions.

The system should support other LLM harnesses and coding agents without dependence on one provider.

## 10. Make Publication Reproducible and Simple

The entire system must be buildable on Ubuntu and Windows 11, with clear prerequisites and minimal manual intervention.

Provide a simple documented command interface resembling:

```
make validate
make preview
make book
make epub
make word
make web
make posters
make all
```

Equivalent cross-platform commands are acceptable if they offer better reliability.

Generate publication files into organised output directories, not intermixed with source manuscripts.

Use dependency pinning, deterministic ordering, build manifests, and appropriate release versioning.

Support local development and automated CI.

Prefer a single coherent CI workflow where practical, rather than an unnecessarily complicated collection of workflows.

Maintain compatibility with ordinary Git tooling and avoid assumptions that prevent use in GitHub or a self-hosted Git forge.

Provide clear error messages when builds fail.

## 11. Institute Automated Quality Assurance

Build validation and test mechanisms for:

- All 256 expected catalogue IDs.
    
- Duplicate and missing expressions.
    
- Broken internal references.
    
- Malformed mathematical notation.
    
- Missing symbol explanations.
    
- Missing citations or unresolved historical claims.
    
- Broken image references.
    
- Incomplete catalogue metadata.
    
- Invalid generated files.
    
- Missing fonts.
    
- Broken EPUB structure.
    
- Accessibility concerns.
    
- Publishing metadata.
    
- Basic mathematical rendering regression tests.
    

Provide preview outputs and automated checks for sample pages and posters.

Use established EPUB, PDF, and accessibility validators where suitable.

Do not claim that automated tests can prove every mathematical statement correct. Establish separate mathematical and editorial review procedures.

## 12. International and Commercial Publishing Readiness

Research and document the relevant current standards for international publication.

Address:

- ISBN assignment and edition management.
    
- Copyright and licensing.
    
- Print-on-demand and traditional printing.
    
- Digital accessibility.
    
- EPUB standards.
    
- PDF archival, accessibility, and print profiles.
    
- Font and image licensing.
    
- Publication metadata.
    
- Distribution requirements.
    
- Translation readiness.
    
- Cover and spine production.
    
- Preservation of source materials.
    

Different formats and publishing services have different requirements. Do not assume a single universal publishing standard exists.

Use configuration and publisher-specific output profiles where appropriate.

Do not invent ISBNs, credentials, publication approvals, or compliance certifications.

## 13. Reorganise the Repository Professionally

Establish an understandable repository structure separating:

- Authoritative manuscript content.
    
- Structured expression metadata.
    
- Research and citations.
    
- Diagrams and artwork.
    
- Typography and design specifications.
    
- Output templates.
    
- Publishing scripts.
    
- Configuration.
    
- Tests and validators.
    
- AI agent instructions.
    
- Documentation.
    
- Generated publications.
    
- Historical and archival materials.
    

Use clear naming conventions, stable identifiers, and documented interfaces.

Avoid a confusing proliferation of scripts and directories.

Before relocating files, establish an inventory and migration map.

Preserve Git history where possible and maintain traceability from old manuscript files to the new structure.

Never delete the existing manuscript merely because a replacement architecture has been established.

## 14. Implementation Instructions

Work in deliberate phases.

**Phase 1 — Audit**

Inspect the entire repository, identify its contents, and produce an architectural assessment.

**Phase 2 — Design**

Define the target repository architecture, editorial schema, publishing toolchain, design system, and migration plan.

**Phase 3 — Migration**

Safely reorganise the existing material into the authoritative manuscript and catalogue structure.

**Phase 4 — Working Publishing Pipeline**

Implement an end-to-end build using actual repository material. Produce working examples of the book, EPUB, DOCX, HTML edition, and posters.

**Phase 5 — Full Catalogue Integration**

Integrate the existing mathematical collection while preserving its content and authorial intent.

**Phase 6 — Quality and Automation**

Implement automated checks, reproducible builds, release packaging, and maintainable documentation.

**Phase 7 — Editorial Readiness**

Identify incomplete research, manuscript weaknesses, mathematical ambiguities, design deficiencies, and tasks needing author approval.

Do not stop at a high-level plan. Proceed to implementation within the working environment.

Make incremental, reviewable changes and maintain clear progress documentation.

Do not undertake destructive or irreversible operations without explicit approval.

Where dependencies or capabilities are unavailable, implement what can be completed, document the precise blocker, and provide a reproducible way to finish it.

## 15. Definition of Done

The initial engineering transformation is successful when:

1. The original manuscript and research have been preserved.
    
2. The repository has a coherent, documented publishing architecture.
    
3. Each existing mathematical expression has a stable canonical identity.
    
4. The manuscript has one authoritative source.
    
5. A representative complete chapter builds successfully into PDF, DOCX, EPUB, HTML, and Markdown/text.
    
6. A representative equation generates professional print and digital posters.
    
7. The complete collection can be built without manual duplication when its content is ready.
    
8. Automated validation detects common content and publishing errors.
    
9. The author can modify one expression and regenerate every relevant publication.
    
10. The repository supports continuing AI-assisted research, writing, editorial review, and publishing.
    

Treat complete 256-entry publication readiness as a separate milestone if the source manuscript is not yet complete.

## 16. Final Operating Principle

**The repository is not merely where the book is stored. The repository is the book's entire intellectual, editorial, design, and publishing workshop.**

It should be possible to spend years refining these 256 expressions, progressively deepening their explanations, correcting their history, improving their illustrations, and generating extraordinary publications from the evolving manuscript.

Build an enduring system, not a one-off document converter.

The final result must combine the engineering reliability of a first-class software project with the intellectual integrity of a serious mathematical publication and the aesthetic craftsmanship of a beautiful book.

Begin by inspecting the repository in full. Then create the audit and architecture documentation, and proceed with the implementation.

---

## Postscript, from the previous front page

> # Mathematical-Wonders by [Eric Mourant +AI](https://plus-artifical-intelligence.org)
>
> I want a book that someone like Eric Mourant would love.
>
> I want this to be astounding.
