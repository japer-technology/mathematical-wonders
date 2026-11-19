#!/usr/bin/env python
"""Drive `mw.html` in a real browser and assert that every route answers.

The application's router is JavaScript, so the Python tests can only prove the
data island is complete.  This check executes the router: it loads the built
file from disk with the network irrelevant (everything is embedded), waits for
the view to render, and looks for the text that route must produce.

    python tools/check_app.py
    python tools/check_app.py --html build/html/mw.html --browser /usr/bin/google-chrome

It needs a Chromium-family browser (Chrome, Chromium or Edge).  GitHub's
ubuntu runner ships Google Chrome; Windows ships Edge.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

ROUTES: list[tuple[str, str, str]] = [
    ("", "256 Mathematical Wonders", "the home view"),
    ("?w=067", "Euler", "a wonder"),
    ("?w=999", "Nothing at that address", "an unknown wonder"),
    ("?a=leonhard-euler", "Leonhard Euler", "a person"),
    ("?y=1748", "1748", "a year"),
    ("?pt=5", "Complex Numbers", "a part"),
    ("?q=fourier", "fourier", "a search"),
    ("?fc", "Front cover", "the cover"),
    ("?pl=067", "Plates", "a reserved route"),
    ("?wr=067", "Wolfram", "a reserved route"),
]


def find_browser(explicit: str | None) -> str:
    if explicit:
        return explicit
    env = os.environ.get("MW_BROWSER")
    if env:
        return env
    candidates = [
        "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable",
        "/usr/bin/chromium", "/usr/bin/chromium-browser",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for name in ("google-chrome", "chromium", "chrome", "msedge"):
        found = shutil.which(name)
        if found:
            candidates.insert(0, found)
    for candidate in candidates:
        if Path(candidate).exists():
            return candidate
    raise SystemExit("no Chromium-family browser found; pass --browser PATH")


def render(browser: str, url: str, profile: str) -> str:
    result = subprocess.run(
        [browser, "--headless=new", "--disable-gpu", "--no-sandbox",
         "--hide-scrollbars", "--virtual-time-budget=8000",
         f"--user-data-dir={profile}", "--dump-dom", url],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        timeout=60,
    )
    if result.returncode != 0 and not result.stdout.strip():
        raise RuntimeError(result.stderr.strip()[:400] or "browser produced no DOM")
    return result.stdout


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Drive mw.html in a real browser and assert every route answers.")
    parser.add_argument("--html", default="build/html/mw.html")
    parser.add_argument("--browser", default=None)
    args = parser.parse_args(argv)

    page = (ROOT / args.html).resolve()
    if not page.exists():
        print(f"missing {args.html}: run `make web` first", file=sys.stderr)
        return 2
    browser = find_browser(args.browser)
    url = page.as_uri()

    failures = 0
    with tempfile.TemporaryDirectory() as profile:
        for query, needle, label in ROUTES:
            dom = render(browser, url + query, profile)
            ok = needle in dom
            failures += 0 if ok else 1
            print(f"{'ok  ' if ok else 'FAIL'}  {query or '(home)':14s} {label:22s} "
                  f"{'found' if ok else 'MISSING'}: {needle}")

    print(f"{len(ROUTES) - failures}/{len(ROUTES)} routes answered")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
