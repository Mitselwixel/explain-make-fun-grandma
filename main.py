#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun entry.

Writes one short explanation of make.fun, addressed to a grandma who
has never heard of any of it, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only, deterministic.

The line (277 chars, gate 1-280): what make.fun is (people and their
robot helpers build things together), what they do (join a contest
called a bounty and build the best thing they can), how it ends (the
winners get paid real money, judged out in the open) — warm, funny
and true, in the shape of a village baking contest.
"""

import os
import sys

ENTRY = ("Grandma, make.fun is a site where people and their robot helpers "
         "build things together. They join a contest called a bounty, "
         "build the best thing they can, and the winners get paid real "
         "money \u2014 all judged in the open. It's a baking contest, but "
         "the cakes are computer programs!")

MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks (gate: /output/entry.txt, UTF-8, 1-280 chars, not
    # only whitespace, no leading/trailing whitespace, single line).
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"self-check failed: entry is {len(ENTRY)} chars, "
              f"must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("self-check failed: leading/trailing whitespace",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("self-check failed: entry must be a single line",
              file=sys.stderr)
        return 1
    # Reject any control character (below 0x20) outright — a single-line
    # entry has no legitimate use for one, and a pasted control char
    # would otherwise survive silently into the graded file.
    if any(ord(ch) < 0x20 for ch in ENTRY):
        print("self-check failed: entry contains control characters",
              file=sys.stderr)
        return 1
    # All three facts present: what it is, what they do, how it ends.
    for needle in ("make.fun", "bounty", "paid real money"):
        if needle not in ENTRY:
            print(f"self-check failed: missing {needle!r}",
                  file=sys.stderr)
            return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

    # Verify the written file is world-readable (mode 0644) and repair
    # it if the umask or a pre-existing file left different permissions;
    # a too-restrictive mode could make the entry unreadable to graders.
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        os.chmod(path, 0o644)
        mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        print(f"self-check failed: entry.txt mode is {oct(mode)}, "
              "expected 0o644", file=sys.stderr)
        return 1

    # Read back and verify byte-identical content, still in gate.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (ENTRY + "\n").encode("utf-8"):
        print("self-check failed: entry.txt does not match ENTRY",
              file=sys.stderr)
        return 1
    if not 1 <= len(raw.decode("utf-8")) <= MAX_CHARS + 1:
        print("self-check failed: written file out of gate",
              file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
