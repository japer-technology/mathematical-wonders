# Contributing

This repository is a book first and a build system second. The rules that
govern editing it are in [AGENTS.md](AGENTS.md) — they apply to humans and
machines alike. Read that file before opening a pull request.

What makes a good contribution:

- **Corrections**: a factual, historical or mathematical error, with the source
  that proves it (add the source to `research/references.bib` first).
- **Pipeline fixes**: a reproducible bug in `tools/`, with the test that
  catches it and `make validate` + `make test` passing.
- **Small design fixes**: a defect in `design/` or `templates/`, demonstrated
  with a before/after proof page.

What does not belong in a pull request:

- **Rewriting entries.** The prose is the author's; substantial changes are
  authorial decisions. Propose them in an issue instead.
- **Renumbering or reordering wonders.** IDs are permanent.
- **Regenerated build outputs.** `build/` artefacts are rebuilt with
  `make all`; a pull request that only updates them will be asked to drop that
  change.

Licences: the tooling is MIT; the book content is CC BY-NC-ND 4.0. A
contribution to `tools/` is accepted under MIT; a contribution of book prose is
only possible if you hold the rights to it and agree to the CC terms — which,
for a personal book, means corrections to facts and metadata, not new prose.
