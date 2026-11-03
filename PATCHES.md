# Asciiverse changes

Upstream: Subsentient's Bricktick, github.com/Subsentient/bricktick
(Unlicense, public domain), remote `upstream`, branch `master` at the 0.9
release (`d462e38`, 2020-02-08). Our work is on the `asciiverse` branch.

## Changes

- **Centred on the screen** (`src/main.c`, `src/bricktick.h`, and every
  drawing call in `src/*.c`): the game drew its 80x24 field from the top
  left corner, with a line on the right and at the bottom when the
  terminal was bigger. It now draws into an 80x24 window in the middle of
  the terminal, framed all round in its own `|`, `-` and `+` when there is
  room, and `DrawBorders()`, already called every tick to redraw those
  lines after a resize, puts the window back in the middle when the
  terminal changes size.
- **Save path buffer** (`SaveGame`): the save folder's path was written
  into a 1024-byte buffer with the size of the 2048-byte one beside it,
  so a long home path could overrun it.

Saves stay where upstream keeps them, `~/.bricktick/savegame.bin`.

## Building

`asciiverse/build.sh` (`STATIC=1` in Alpine for the static musl binary,
`CURSES=ncurses` on macOS) builds `out/bricktick`;
`asciiverse/package.sh <target>` makes the av archive;
`.github/workflows/release.yml` builds Linux x86_64 and aarch64 and macOS
on a `v<version>-av.<n>` tag, with .deb, .rpm, .apk and Arch packages
(`asciiverse/nfpm.yaml`).
