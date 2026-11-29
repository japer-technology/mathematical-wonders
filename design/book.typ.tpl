// Pandoc template: markdown -> typst -> PDF.
// The paths are relative to the generated file in build/typst/, which is why
// the import climbs two directories to reach design/theme.typ.
#import "../../design/theme.typ": book

#book(
  (
    title: "$title$",
    subtitle: "$subtitle$",
    short-title: "$short_title$",
    author: "$author$",
    edition: "$edition$",
    year: "$year$",
    rights: "$rights$",
    status-note: "$status_note$",
    isbn: "$isbn$",
    publisher: "$publisher$",
    language: "$lang$",
    description: "$description$",
    paper: (width: $page_width$, height: $page_height$),
    margin: (
      inside: $margin_inside$,
      outside: $margin_outside$,
      top: $margin_top$,
      bottom: $margin_bottom$,
    ),
    font-size: $font_size$,
    leading: $leading$,
  ),
  [
$body$
],
)
