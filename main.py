#!/usr/bin/env python3
"""Entry for make.fun bounty: What You'd Do With Your Last $100.

Writes one line -- exactly what the entrant would spend their last $100 on
and why -- to /output/entry.txt.
"""

import os

ENTRY = (
    "My last $100 buys my mum the dinner she's cooked a thousand times "
    "for me \u2014 same table, no prices checked \u2014 because the woman "
    "who fed me for free has never once been fed for free herself."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # a single line, and not only white space.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "\r" not in ENTRY, "entry must not contain carriage returns"
    assert ENTRY == ENTRY.strip(), "entry must not start or end with white space"
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back and confirm the file holds exactly the entry, one line,
    # and that the file as the gate will read it (newline included) still
    # fits the 1 to 280 character gate.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "written file does not match entry"
    assert 1 <= len(written) <= 280, f"written file is {len(written)} characters"
    assert written.count("\n") == 1, "written file must hold exactly one line"
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
