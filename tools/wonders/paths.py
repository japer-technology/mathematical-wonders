"""Repository paths, resolved from this file's location."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

CONTENT = ROOT / "content"
ENTRIES = CONTENT / "entries"
RESOURCES = CONTENT / "resources"
VOCAB = CONTENT / "vocab"
FRONT_MATTER = CONTENT / "front-matter"
BACK_MATTER = CONTENT / "back-matter"
PARTS_FILE = CONTENT / "parts.yaml"

CATALOGUE = ROOT / "catalogue"
SCHEMA = CATALOGUE / "schema"
EXPORT = CATALOGUE / "export"

DESIGN = ROOT / "design"
TEMPLATES = ROOT / "templates"
RESEARCH = ROOT / "research"

BUILD = ROOT / "build"
OUT = {
    "pdf": BUILD / "pdf",
    "docx": BUILD / "docx",
    "epub": BUILD / "epub",
    "html": BUILD / "html",
    "text": BUILD / "text",
    "posters": BUILD / "posters",
    "machine": BUILD / "machine",
    "typst": BUILD / "typst",
    "proof": BUILD / "proof",
    "qr": BUILD / "qr",
}

ARCHIVE = ROOT / "archive" / "original-import"
MANUSCRIPT_SOURCE = ARCHIVE / "256_Mathematical_Wonders.md"
BOOK_CONFIG = ROOT / "book.yaml"
