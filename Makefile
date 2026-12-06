# 256 Mathematical Wonders — publishing workbench.
#
# One authoritative manuscript in, every publication out. On Windows run these
# from git-bash, where GNU make behaves as it does on Linux.
#
#   make setup      install the toolchain's Python side (once)
#   make test       run the unit tests
#   make proof      render one wonder only (ID=001) in seconds
#   make watch      rebuild that wonder whenever you save it
#   make validate   run every automated check
#   make book       print-ready PDF + digital PDF + print cover
#   make epub       the EPUB 3 package
#   make word       the Word edition (with every mark drawn in)
#   make text       the plain-text edition
#   make web        the HTML book, catalogue and every view
#   make qr         the 256 printed QR codes
#   make catalogue  the catalogue export (catalogue/export/catalogue.json)
#   make records    rebuild the record layer; make record-check audits it
#   make views      rebuild the view layer; make views-check verifies it
#   make all        every format
#   make posters    posters for one wonder (ID=067)
#   make posters-all  posters for all 256 wonders (slow)
#   make editions   the art editions: one PDF per trim in book.yaml (build/editions/)
#   make status     what exists, and its size
#   make clean      remove generated artefacts (content and catalogue untouched)

PY := $(shell command -v python3 2>/dev/null || command -v python)
VENV_PY := $(shell if [ -x .venv/Scripts/python.exe ]; then echo .venv/Scripts/python.exe; else echo .venv/bin/python; fi)
WONDERS := $(VENV_PY) wonders.py

ID ?= 067
SIZES ?= A4,A3,A2,square
FORMATS ?= pdf,svg,png

# Every poster, every size. PDF by default: the SVG set at four sizes is ~276 MB
# on a disk that is already tight. Add SVG when you want it:
#   make posters-all POSTER_FORMATS=pdf,svg
POSTER_SIZES ?= A4,A3,A2,square
POSTER_FORMATS ?= pdf

.PHONY: help setup test reference status validate catalogue migrate build \
        book preview epub word web text pdf proof watch posters posters-all clean all \
        records record-check views views-check app-check qr editions editions-sheet audit

help:
	@sed -n 's/^#   //p' Makefile

setup:
	@echo "python: $(PY)"
	@if [ ! -x "$(VENV_PY)" ]; then uv venv .venv --python "$(PY)" 2>/dev/null || $(PY) -m venv .venv; fi
	@if command -v uv >/dev/null 2>&1; then \
		uv pip install --python "$(VENV_PY)" -q -e ".[qa]"; \
	else \
		$(VENV_PY) -m pip --version >/dev/null 2>&1 || $(VENV_PY) -m ensurepip --upgrade; \
		$(VENV_PY) -m pip install --quiet --upgrade pip; \
		$(VENV_PY) -m pip install --quiet -e ".[qa]"; \
	fi
	@$(VENV_PY) tools/make_reference_docx.py --force
	@echo "ready. try: make status"

test:
	@$(VENV_PY) -m unittest discover -s tests

reference:
	@$(VENV_PY) tools/make_reference_docx.py --force

status:
	@$(WONDERS) status

validate:
	@$(WONDERS) validate

audit:
	@$(WONDERS) audit

records:
	@$(WONDERS) records

record-check:
	@$(WONDERS) record-check

views:
	@$(WONDERS) build web
	@$(WONDERS) views

views-check:
	@$(WONDERS) views --check

catalogue:
	@$(WONDERS) catalogue

migrate:
	@$(WONDERS) migrate --force

build: all

book: pdf

pdf:
	@$(WONDERS) build pdf

proof:
	@$(WONDERS) proof $(ID) --formats pdf,html

watch:
	@$(WONDERS) proof $(ID) --formats pdf,html --watch

preview:
	@$(WONDERS) build book epub web
	@echo "open build/pdf/256-mathematical-wonders-digital.pdf or build/html/index.html"

epub:
	@$(WONDERS) build epub

word:
	@$(WONDERS) build word

text:
	@$(WONDERS) build text

web:
	@$(WONDERS) build web
	@$(WONDERS) views

posters:
	@$(WONDERS) posters --ids $(ID) --sizes $(SIZES) --formats $(FORMATS)

posters-all:
	@$(WONDERS) posters --all --sizes $(POSTER_SIZES) --formats $(POSTER_FORMATS)

qr:
	@$(WONDERS) qr $(if $(filter command line,$(origin ID)),--ids $(ID),)

editions:
	@$(WONDERS) edition $(if $(EDITIONS),--sizes $(EDITIONS),) $(if $(PER_PART),--per-part,)

editions-sheet:
	@$(VENV_PY) tools/make_edition_sheet.py

app-check:
	@$(VENV_PY) tools/check_app.py

all:
	@$(WONDERS) build all $(if $(POSTERS),--posters,)
	@$(WONDERS) views

clean:
	@rm -rf build/pdf build/docx build/epub build/html build/text build/posters \
	        build/typst build/reports build/probe build/proof \
	        build/editions build/fit
	@echo "removed generated artefacts (content and catalogue untouched)"
