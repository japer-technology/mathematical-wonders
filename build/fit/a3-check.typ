#import "/design/edition.typ": edition
#let p = json("/build/fit/a3-check.json")
#edition(p.data, p.spec)
