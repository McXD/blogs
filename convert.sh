#!/bin/bash

if [ -z "$1" ]; then
  echo "Usage: $0 <doc-name>"
  exit 1
fi

DOC="$1"
BASENAME="${DOC%.md}"

mkdir -p ./out

pandoc "$DOC" \
  --pdf-engine=xelatex \
  -H header-cn.tex \
  -V fontsize=10pt \
  -V smart \
  -o "./out/${BASENAME}.pdf"
