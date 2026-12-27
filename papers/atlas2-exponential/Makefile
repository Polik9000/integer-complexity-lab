# Two independent LaTeX files, both with embedded references.
export SOURCE_DATE_EPOCH ?= 1798329600
export FORCE_SOURCE_DATE = 1
export TZ = UTC
export LC_ALL = C
PYTHON ?= python3
NODE ?= node
TEXFLAGS = -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode -output-directory=build
.PHONY: all check render clean
all: main.pdf brief.pdf

# Keep auxiliary files out of the source tree. Build the first two passes
# unconditionally, with a final pass for links and PDF outlines.
%.pdf: %.tex
	mkdir -p build
	@for pass in 1 2 3; do \
	  pdflatex $(TEXFLAGS) "$<" > "build/$*.stdout" || \
	  { tail -n 40 "build/$*.stdout"; exit 1; }; \
	done
	cp "build/$@" "$@"

check:
	$(MAKE) -B all
	$(PYTHON) check.py
	$(NODE) check-guide.cjs

render: all
	mkdir -p build/pages
	pdftoppm -r 120 -png main.pdf build/pages/main
	pdftoppm -r 120 -png brief.pdf build/pages/brief

clean:
	rm -rf build

