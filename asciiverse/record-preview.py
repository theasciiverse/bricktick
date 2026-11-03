#!/usr/bin/env python3
"""Records the catalog preview, asciiverse/bricktick.cast, to
hub/RECORDING.md (100x30), the field centred: the greeting, then a game.

asciinema runs in a detached 100x30 tmux pane; the player is this script,
reading the ball (*) and the paddle (<...>) from tmux and keeping the
paddle under the ball, launching with L when asked. Plays the packaged
build (dist/bricktick-<target>.tar.gz) with a throwaway HOME.

    asciiverse/package.sh x86_64-unknown-linux-musl && asciiverse/record-preview.py
"""
import os, shutil, subprocess, tarfile, tempfile, time

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "asciiverse", "bricktick.cast")
S = "bricktick-rec"
OY, OX = 3, 10  # where the 80x24 field sits in a 100x30 terminal
LENGTH = 32


def tmux(*a):
    return subprocess.run(["tmux", *a], capture_output=True, text=True).stdout


def field():
    lines = tmux("capture-pane", "-p", "-t", S).splitlines() + [""] * 30
    return [(l + " " * 100)[OX:OX + 80] for l in lines[OY:OY + 24]]


def key(k):
    tmux("send-keys", "-t", S, k)


def play(start):
    while time.time() - start < LENGTH:
        f = field()
        text = "".join(f)
        if "Hit L to launch" in text:
            time.sleep(0.8)
            key("l")
            time.sleep(0.3)
            continue
        if "GAME OVER" in text:
            time.sleep(2)
            key("Space")
            continue
        row = next((f[y] for y in (23, 22, 21) if "<" in f[y] and ">" in f[y]), "")
        lo, hi = row.find("<"), row.rfind(">")
        ball = next(((y, x) for y in range(1, 23) for x in [f[y].find("*")] if x >= 0), None)
        if lo >= 0 and hi > lo and ball:
            mid = (lo + hi) / 2
            if ball[1] < mid - 2:
                key("Left")
            elif ball[1] > mid + 2:
                key("Right")
        time.sleep(0.08)


def main():
    tmp = tempfile.mkdtemp()
    try:
        game = os.path.join(tmp, "game")
        os.makedirs(game)
        os.makedirs(os.path.join(tmp, "home"))
        with tarfile.open(os.path.join(HERE, "dist", "bricktick-x86_64-unknown-linux-musl.tar.gz")) as t:
            t.extractall(game, filter="data")
        if os.path.exists(OUT):
            os.remove(OUT)
        cmd = (f"env -i PATH=/usr/bin:/bin HOME={tmp}/home USER=player LOGNAME=player "
               "TERM=xterm-256color COLORTERM=truecolor LANG=C.UTF-8 "
               "asciinema rec --window-size 100x30 --idle-time-limit 2 "
               f"--capture-env TERM,COLORTERM,LANG --command ./bricktick {OUT}")
        tmux("new-session", "-d", "-s", S, "-x", "100", "-y", "30", "-c", game, cmd)
        time.sleep(4)          # the greeting
        key("Space")
        start = time.time()
        play(start)
        key("Escape")          # "Really quit Bricktick? y/n"
        time.sleep(1.2)
        key("y")
        time.sleep(1.5)
    finally:
        tmux("kill-session", "-t", S)
        shutil.rmtree(tmp, ignore_errors=True)
    print(OUT, os.path.getsize(OUT) if os.path.exists(OUT) else "missing")


if __name__ == "__main__":
    main()
