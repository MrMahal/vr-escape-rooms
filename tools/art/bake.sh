#!/bin/bash
# usage: ASSETS=.. FONTS=.. OUT=.. PY=.. ./bake.sh room [FAST]
cd "$(dirname "$0")"; FAST=${2:+1} $PY -u $1.py 2>&1 | grep --line-buffered -v -E "INFO|^Info|^\s*$|Draco"
