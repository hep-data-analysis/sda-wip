# Build the lecture notes: make pdf
# Requires pandoc and a TeX distribution with xelatex, tcolorbox, fvextra and the DejaVu fonts.

UNITS := $(sort $(wildcard [0-9][0-9]-*.md))
UNITS := $(filter-out 00-outline.md,$(UNITS))
OUT   := build/notes.pdf

PANDOC_OPTS := --from markdown --pdf-engine=xelatex \
               --metadata-file=metadata.yaml \
               --include-in-header=template/preamble.tex \
               --lua-filter=template/boxes.lua \
               --highlight-style=monochrome \
               --resource-path=.:img

.PHONY: pdf clean

pdf: $(OUT)

$(OUT): $(UNITS) metadata.yaml template/preamble.tex template/boxes.lua
	mkdir -p build
	pandoc $(PANDOC_OPTS) -o $@ $(UNITS)

clean:
	rm -rf build
