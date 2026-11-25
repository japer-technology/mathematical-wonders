#import "/design/edition.typ": edition
#let p = json("/build/fit/royal-check.json")
#edition(p.data, p.spec)
