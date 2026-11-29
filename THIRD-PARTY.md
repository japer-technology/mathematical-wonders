# Third-party components

Nothing third-party is vendored in this repository. The components below are
installed by the build, used as build tools, or embedded in the built PDFs.
Each licence was checked against the upstream project's published licence on
2026-11-29.

## Python dependencies (`pyproject.toml`, pinned)

| Package | Version | Licence |
|:--|:--|:--|
| PyYAML | 6.0.3 | MIT |
| jsonschema | 4.26.0 | MIT |
| pypdf | 6.21.4 | BSD-3-Clause |
| python-docx | 1.2.0 | MIT |
| resvg-py | 0.5.0 | MIT |
| segno | 1.6.6 | BSD-3-Clause |
| pypdfium2 | 5.14.0 | BSD-3-Clause or Apache-2.0 |
| Pillow (QA extra only) | 13.0.0 | MIT-CMU |

## Build tools

| Tool | Version | Licence |
|:--|:--|:--|
| Typst | 0.15.1 | Apache-2.0 |
| Pandoc | 3.13 | GPL-2.0-or-later |
| uv | any | MIT or Apache-2.0 |
| EPUBCheck | 5.2.1 | BSD-3-Clause |
| GNU make | any | GPL-3.0-or-later |

## Fonts embedded in the built PDFs

Typst bundles these fonts; the PDFs subset and embed them. All permit
embedding and redistribution of documents containing them.

| Font | Licence |
|:--|:--|
| Libertinus Serif | SIL Open Font License 1.1 |
| New Computer Modern (incl. Math) | GUST Font License; some files under GPL-3 with the font exception |
| DejaVu Sans Mono | Bitstream Vera licence, with public-domain additions |

Licence texts: OFL 1.1 — <https://openfontlicense.org>; GUST Font License —
<https://ctan.org/license/gfl>; Bitstream Vera / DejaVu —
<https://dejavu-fonts.github.io/License.html>.

No third-party images, fonts or code appear in `design/`, `templates/` or the
entry corpus. If a future figure or font is added, record its licence beside
it (`docs/03-publishing.md` §7).
