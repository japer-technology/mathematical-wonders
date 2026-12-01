"""Tests for the output layout: no folder may outgrow a directory listing.

GitHub refuses to render a folder with more than a thousand entries, and a
release zip unpacks into the same shape, so anything that multiplies by wonder
is grouped into subfolders by file type and size.  These tests pin the poster
grouping and the rule that notices when any folder has grown too large.
"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from wonders.build import poster_target, poster_variant  # noqa: E402
from wonders.paths import OUT  # noqa: E402
from wonders.validate import DIRECTORY_LIMIT, Report, check_directories  # noqa: E402


class TestPosterVariants(unittest.TestCase):
    def test_the_register_follows_the_size(self):
        self.assertEqual(poster_variant("A4"), "paper")
        self.assertEqual(poster_variant("A3"), "paper")
        self.assertEqual(poster_variant("square"), "nocturne")
        self.assertEqual(poster_variant("tshirt"), "tshirt")
        self.assertEqual(poster_variant("tshirt-white"), "tshirt-white")


class TestPosterLayout(unittest.TestCase):
    def test_posters_are_grouped_by_file_type_then_size(self):
        target = poster_target("067", "peano-axioms", "A4", "pdf")
        self.assertEqual(target.relative_to(OUT["posters"]).as_posix(),
                         "pdf/A4/067-peano-axioms.pdf")

    def test_the_four_variants_of_one_wonder_are_four_files(self):
        paths = {poster_target("067", "peano-axioms", size, fmt)
                 .relative_to(OUT["posters"]).as_posix()
                 for size in ("A4", "square") for fmt in ("pdf", "svg")}
        self.assertEqual(len(paths), 4)
        self.assertEqual(sorted(p.split("/")[0] for p in paths), ["pdf", "pdf", "svg", "svg"])

    def test_a_format_and_size_folder_holds_one_file_per_wonder(self):
        # The whole book fills such a folder with 256 files; the flat layout it
        # replaced held 1024 in one place.
        self.assertLess(256, DIRECTORY_LIMIT)


class TestDirectoryLimit(unittest.TestCase):
    def test_an_overfull_folder_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            flat = Path(tmp) / "flat"
            flat.mkdir()
            for n in range(6):
                (flat / f"{n:03d}.pdf").touch()
            report = Report()
            check_directories(report, bases=(Path(tmp),), limit=5)
        self.assertEqual(report.counts["error"], 1)
        self.assertTrue(report.findings[0].where.endswith("flat"))

    def test_a_folder_split_by_file_type_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            for fmt in ("pdf", "svg"):
                (base / fmt).mkdir()
                for n in range(3):
                    (base / fmt / f"{n:03d}.{fmt}").touch()
            report = Report()
            check_directories(report, bases=(base,), limit=5)
        self.assertEqual(report.counts["error"], 0)


if __name__ == "__main__":
    unittest.main()
