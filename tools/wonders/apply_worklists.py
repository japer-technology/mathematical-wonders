"""One-shot application of the editorial-audit closure programme (2a, 2b, 2c).

Surgical text edits only: inserts chronology notes, replaces chronology blocks
for the five undated entries, and keys the `also` items whose sources exist in
references.bib.  Prints a change log; refuses anything it cannot match exactly.
"""
import re, sys
from pathlib import Path

RES = Path("content/resources")

NOTE_INSERT = {
    "025": "the basis is a secondary history; the primary source for the 1772 memoir is not yet in the bibliography",
    "050": "1669 is the composition date; the basis is the 1711 publication",
    "055": "1669 is the composition date; the basis is the 1711 publication",
    "059": "1854 is the lecture; the basis is the posthumous 1867 publication",
    "064": "1735 is the date of the solution; the basis is the 1740 publication",
    "068": "1797 is the year the memoir was presented; the basis is the 1799 publication",
    "095": "the display year records the origin of the conjecture; the basis is a later memoir",
    "124": "1831 is the year the memoir was written; the basis is the 1846 publication",
    "130": "1827 is the year of the result; the basis is the 1828 publication",
    "131": "1827 is the year of the result; the basis is the 1828 publication",
    "135": "1926 is the submission; the basis is the 1927 publication",
    "138": "the basis is a secondary history; the primary source is not yet in the bibliography",
    "140": "the duality is stated in the 1893 and 1895 memoirs; the basis is the 1895 publication",
    "141": "the basis is a secondary history; the primary source is not yet in the bibliography",
    "167": "1807 is the year the memoir was presented; the basis is the 1822 publication",
    "183": "1807 is the year the memoir was presented; the basis is the 1822 publication",
    "201": "1833 is the presentation to the British Association; the basis is the 1834 paper",
    "205": "1831 is the year of the experiments; the basis is the 1832 publication",
    "223": "the proposal spans 1972 and 1973; the basis is the 1973 paper",
    "256": "1997 is the preprint; the basis is the 1998 publication",
    "016": "the basis is a secondary history; the primary source for the Dirichlet application is not yet in the bibliography",
    "185": "the span runs from the inviscid form (Euler, 1757) to the modern form (Stokes, 1845); the basis is the Navier memoir of 1822",
    "210": "the span runs from the observation of the invariance in 1905 to the geometric treatment of 1908; the basis is the 1909 publication of the lecture",
    "233": "the span runs from the 1931 Ehrenfest–Oppenheimer argument to the 1940 proof; the basis is the proof",
    "239": "the span runs from the 1963 condensed-matter precursor to the 2013 discovery of the boson; the basis is the 1964 paper",
}

ALSO_ADD = {
    "185": [("1757", "Leonhard Euler", "unverified", "attributed",
             "the inviscid momentum balance with pressure alone"),
            ("1845", "George Gabriel Stokes", "stokes1845", "attested",
             "the modern form from a continuum assumption about stress")],
    "210": [("1905", "Henri Poincaré", "unverified", "attributed",
             "observed the invariance in his work on the electron")],
    "233": [("1931", "Ehrenfest and Oppenheimer", "unverified", "attributed",
             "argued that exchange symmetry of a molecular wavefunction is tied to nuclear spin")],
}

ALSO_BASIS = {
    "053": ("Cauchy", "cauchy1823"),
    "092": ("Adrien-Marie Legendre", "legendre1798"),
    "175": ("Ray Solomonoff", "solomonoff1964"),
    "193": ("Leonhard Euler", "euler1736"),
    "248": ("Harry Nyquist", "nyquist1928"),
}

UNDATED = {
    "008": """chronology:
  first: 0
  last: 0
  precision: century
  display: '1st century CE'
  status: attributed
  basis: ninechapters100
  region: null
  also: []
  note: "the body declines a discovery date; the earliest problem text in the bibliography is the Nine Chapters, c. 100 CE"
""",
    "077": """chronology:
  first: 1800
  last: 1800
  precision: century
  display: '19th century'
  status: attributed
  basis: cauchy1831
  region: null
  note: "the principle is read off the residue calculus of 1831; the memoir that states it explicitly (1855) is not yet in the bibliography"
  also:
    - first: 1862
      who: Eugène Rouché
      basis: unverified
      status: attributed
      note: the 1860s test for counting zeros on a contour
""",
    "116": """chronology:
  first: 1897
  last: 1897
  precision: year
  display: '1897'
  status: attributed
  basis: burnside1897
  region: null
  also: []
  note: "the body declines a discovery event; the Burnside textbook of 1897 presents the theorem in recognisable form"
""",
    "147": """chronology:
  first: 1700
  last: 1700
  precision: century
  display: '18th century'
  status: attributed
  basis: laplace1812
  region: null
  note: "the body names no single date: seventeenth-century games of chance, eighteenth-century inverse probability, routine use by Laplace; the label is a twentieth-century textbook convenience"
  also:
    - first: 1654
      who: Blaise Pascal and Pierre de Fermat
      basis: unverified
      status: attributed
      note: the correspondence on games of chance the body dates to the seventeenth century
""",
    "198": """chronology:
  first: 1600
  last: 1600
  precision: century
  display: '17th century'
  status: attributed
  basis: newton1687
  region: null
  note: "the body dates the law to the Principia without naming the year; 1687 is the year of the basis"
  also:
    - first: 1918
      who: Emmy Noether
      basis: noether1918
      status: attested
      note: showed that rotational invariance of the action yields the conserved quantity
""",
}


def find_chron_basis(text: str) -> tuple[int, str]:
    m = re.search(r"^chronology:\r?\n((?:  .*\r?\n)*)", text, re.M)
    block = m.group(1)
    b = re.search(r"^  basis: (.+)\r?$", block, re.M)
    return m.start(), b.group(1).strip()


def insert_note(text: str, note: str) -> str:
    m = re.search(r"^chronology:\r?\n((?:  .*\r?\n)*)", text, re.M)
    if not m:
        raise ValueError("chronology block not found")
    block = m.group(1)
    if re.search(r"^  note:", block, re.M):
        raise ValueError("chronology note already present")
    b = re.search(r"^  basis: [^\n]*\r?\n", block, re.M)
    if not b:
        raise ValueError("basis line not found in chronology")
    line = b.group(0)
    return text[:m.start(1)] + block.replace(line, line + f'  note: "{note}"\n', 1) + text[m.end(1):]


def replace_chronology(text: str, newblock: str) -> str:
    m = re.search(r"^chronology:\r?\n((?:  .*\r?\n)*)", text, re.M)
    if not m:
        raise ValueError("chronology block not found")
    return text[:m.start()] + newblock + text[m.end(1):]


def add_also_items(text: str, items: list[tuple]) -> str:
    m = re.search(r"^  also: \[\]\r?\n", text, re.M)
    if m:
        lines = ["  also:"]
        for first, who, basis, status, note in items:
            lines += [f"    - first: {first}", f"      who: {who}",
                      f"      basis: {basis}", f"      status: {status}",
                      f"      note: {note}"]
        return text[:m.start()] + "\n".join(lines) + "\n" + text[m.end():]
    # non-empty also list: append items at the end of the block
    m = re.search(r"^  also:\r?\n((?:    - .*\r?\n(?:      .*\r?\n)*)*)", text, re.M)
    if not m:
        raise ValueError("also block not found")
    block = m.group(1)
    tail = block.rstrip("\n")
    lines = []
    for first, who, basis, status, note in items:
        lines += [f"    - first: {first}", f"      who: {who}",
                  f"      basis: {basis}", f"      status: {status}",
                  f"      note: {note}"]
    return text[:m.start()] + "  also:\n" + tail + "\n" + "\n".join(lines) + "\n" + text[m.end(1):]


def fix_also_basis(text: str, who: str, key: str) -> str:
    # find the also item whose who line mentions `who`, then its basis line
    m = re.search(r"^    - first: [^\n]*\r?\n      who: [^\n]*" + re.escape(who) + r"[^\n]*\r?\n      basis: unverified\r?\n", text, re.M)
    if not m:
        raise ValueError(f"also item for {who} with unverified basis not found")
    return text.replace(m.group(0), m.group(0).replace("basis: unverified", f"basis: {key}"), 1)


def main_basis(text: str) -> str:
    _, b = find_chron_basis(text)
    return b


def path_for(ident: str) -> Path:
    hits = list(RES.glob(f"{ident}-*.yaml"))
    if len(hits) != 1:
        raise ValueError(f"record for {ident}: {hits}")
    return hits[0]


def has_chron_note(text: str) -> bool:
    m = re.search(r"^chronology:\r?\n", text, re.M)
    if not m:
        return False
    rest = text[m.end():]
    end = re.search(r"^(people|places|claims|facets|licence):", rest, re.M)
    block = rest[:end.start()] if end else rest
    return bool(re.search(r"^  note:", block, re.M))


def main() -> None:
    for ident, note in NOTE_INSERT.items():
        p = path_for(ident)
        text = p.read_text(encoding="utf-8")
        if has_chron_note(text):
            print(f"skip    {ident}: chronology note already present")
            continue
        text = insert_note(text, note)
        p.write_text(text, encoding="utf-8", newline="\n")
        print(f"note    {ident}")
    for ident, items in ALSO_ADD.items():
        p = path_for(ident)
        text = p.read_text(encoding="utf-8")
        text = add_also_items(text, items)
        p.write_text(text, encoding="utf-8", newline="\n")
        print(f"also+   {ident} ({len(items)} items)")
    for ident, (who, key) in ALSO_BASIS.items():
        p = path_for(ident)
        text = p.read_text(encoding="utf-8")
        if main_basis(text) == key:
            print(f"skip    {ident}/{who}: main basis already {key}")
            continue
        text = fix_also_basis(text, who, key)
        p.write_text(text, encoding="utf-8", newline="\n")
        print(f"basis   {ident}/{who} -> {key}")
    for ident, block in UNDATED.items():
        p = path_for(ident)
        text = p.read_text(encoding="utf-8")
        text = replace_chronology(text, block)
        p.write_text(text, encoding="utf-8", newline="\n")
        print(f"undated {ident}")


if __name__ == "__main__":
    main()
