#!/usr/bin/env python3
"""one-emoji-wallet - make.fun entry for
u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.
Python 3.13, standard library only. Writes the single entry emoji to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
The entry is a fixed string: the program is deterministic and writes
exactly this emoji, no trailing newline, so the gate sees 1 code point
(4 bytes UTF-8) and nothing else.
"""
import os
import sys

# REVISION 2 - final check of U+1FAA6 HEADSTONE against the last two
# challengers:
# - U+1F4B8 MONEY WITH WINGS: the most obvious wallet emoji, instantly
#   understood, but every entrant's first thought and the most likely
#   house anchor; it has no surprise and no comic turn, so it loses
#   on criterion 2 (funniest, sharpest comic hit).
# - U+1FAE0 MELTING FACE: zeitgeist pick for financial pain and very
#   funny, but it shows a melting person, not the wallet itself, so it
#   is weaker on criterion 1 (shows what a wallet looks like today)
#   than a tombstone for the wallet.
# - U+1FA78 BLOOD DROP: "my portfolio is bleeding" is real trader
#   slang, but a lone drop reads as injury or medical first and wallet
#   second, so it is weaker on criterion 4 (instantly understood as a
#   wallet mood) than a headstone.
# U+1FAA6 stays: "RIP wallet" is the sharpest single-image joke a trader
# instantly understands - the wallet is dead, no explanation needed -
# and it is distinctive enough not to be the default pick. Entry:
# U+1FAA6 HEADSTONE, 1 code point, 4 bytes UTF-8 - inside the gate's
# 1-280 characters.
ENTRY = "\U0001faa6"

# Guard the gate: the entry must be exactly one emoji - one code point,
# 1-280 characters, not only whitespace - and nothing else.
if len(ENTRY) != 1 or not ENTRY.strip():
    raise SystemExit(f"entry must be exactly one emoji, got {len(ENTRY)} characters")

# The entry must be a single emoji, not a letter, digit or punctuation:
# any ASCII character (a letter, a digit, "!", ".") would pass the
# length check above, so reject ASCII outright.
if ENTRY.isascii() or ENTRY.isalnum() or ENTRY.isspace() or not ENTRY.isprintable():
    raise SystemExit("entry must be exactly one emoji")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    with open(target, encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise SystemExit("entry.txt does not match ENTRY after writing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
