#!/bin/sh
# Packs Bricktick into its archive for av: dist/bricktick-<target>.tar.gz,
# with the binary, the README, the licence and PATCHES.md.
#
#   asciiverse/package.sh x86_64-unknown-linux-musl
set -eu
cd "$(dirname "$0")/.."
target="$1"
stage="stage/bricktick"
rm -rf "$stage" && mkdir -p "$stage" dist
cp out/bricktick README.txt UNLICENSE.txt PATCHES.md "$stage/"
tar --owner=0 --group=0 --numeric-owner -czf "dist/bricktick-$target.tar.gz" -C "$stage" . 2>/dev/null \
  || tar -czf "dist/bricktick-$target.tar.gz" -C "$stage" .
ls -l dist
