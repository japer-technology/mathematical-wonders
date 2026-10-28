#!/usr/bin/env python
"""Entry point: run the publishing CLI without installing the package.

    python wonders.py status
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))

from wonders.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
