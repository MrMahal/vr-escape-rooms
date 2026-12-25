#!/bin/bash
# Bake and pack rooms one after another. usage: all.sh "<ktx binary>" [f] room=output ...
KTX=$1; shift; F=; [ "$1" = f ] && F=f && shift
cd "$(dirname "$0")/../.."
for r in "$@"; do n=${r%%=*}; o=${r##*=}; tools/art/bake.sh $n $F 2>&1 | grep --line-buffered -v WARN; node tools/pack.mjs "$OUT" "$KTX" $o 2>&1 | grep -v quantize; done; echo ALLDONE
