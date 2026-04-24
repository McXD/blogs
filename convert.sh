#!/bin/bash

if [ -z "$1" ]; then
  echo "Usage: $0 <doc.md>"
  exit 1
fi

DOC="$1"
BASENAME="${DOC%.md}"

mkdir -p ./out

pandoc "$DOC" \
  --pdf-engine=xelatex \
  -H header.tex \
  -V fontsize=11pt \
  -V papersize=a4 \
  -V documentclass=article \
  -V classoption=oneside \
  -V colorlinks=true \
  -V urlcolor=link \
  -V linkcolor=link \
  -V citecolor=link \
  --highlight-style=tango \
  -o "./out/${BASENAME}.pdf"

echo "→ ./out/${BASENAME}.pdf"
