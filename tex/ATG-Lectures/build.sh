#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
case "${1:-both}" in
   zh|en) languages=$1 ;;
   both) languages="zh en" ;;
   *) echo 'Use sh build.sh [zh|en|both]' >&2; exit 2 ;;
esac
for k in $languages; do
  for i in $(seq 1 "${PASSES:-3}"); do
    echo "$k / $i"
    xelatex -no-pdf -file-line-error -halt-on-error -interaction=nonstopmode -output-directory=build "$k.tex" >build/"$k".run 2>&1 || { tail -35 build/"$k".run >&2; exit 1; }
  done
  xdvipdfmx -q -o "build/$k.pdf" "build/$k.xdv" 2>"build/$k.dvix" || { cat "build/$k.dvix"; exit 1; }
  grep 'Output written' "build/$k.run"
done
