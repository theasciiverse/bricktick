#!/bin/sh
# Builds Bricktick into out/bricktick from its five C files, as upstream's
# src/Makefile does (gnu89), without the debug flags.
#
#   asciiverse/build.sh                # Linux (ncursesw)
#   STATIC=1 asciiverse/build.sh       # Alpine: static musl binary
#   CURSES=ncurses asciiverse/build.sh # macOS (the system's ncurses)
set -eu
cd "$(dirname "$0")/.."
CC=${CC:-cc}
libs="-l${CURSES:-ncursesw}"
[ -n "${STATIC:-}" ] && libs="-static -s $libs"
rm -rf out && mkdir -p out
$CC -std=gnu89 -O2 -Wall -Wno-unused-result -o out/bricktick \
  src/ball.c src/paddle.c src/bricks.c src/charms.c src/main.c $libs
echo "built bricktick"
