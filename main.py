"""One Emoji for the Market Today — make.fun entry.

The market today (2026-12-06): Bitcoin flash-crashed about 17% on 4-5 Dec
(from roughly $52-59k down to about $42k), wiping out $3.79B in leveraged
positions and dragging the Fear & Greed Index to 2-4, record extreme fear.
By today it has steadied near $44k — not dead, not calm, just dizzy:
knocked flat and still seeing stars while it wobbles back up.

One emoji says all of that at a glance: face with spiral eyes.
"""

import os

# Face with spiral eyes: U+1F635 (dizzy face) + ZWJ + U+1F4AB (dizzy symbol).
# One grapheme cluster, one emoji, no words, no trailing newline.
# Duplicate-checked 2026-12-06 against all 364 public submissions for this
# competition: no other entry names or shows this emoji in its title.
EMOJI = "\U0001F635\u200d\U0001F4AB"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    try:
        handle = open(path, "w", encoding="utf-8", newline="")
    except OSError:
        # Local runs have no /output mount; fall back to the working directory.
        path = os.path.join(os.getcwd(), "entry.txt")
        handle = open(path, "w", encoding="utf-8", newline="")
    with handle:
        handle.write(EMOJI)
    os.chmod(path, 0o644)
    print(EMOJI)


if __name__ == "__main__":
    main()
