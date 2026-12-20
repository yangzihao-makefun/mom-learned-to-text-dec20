#!/usr/bin/env python3
"""A mom's first text: all caps, asking if this is the
Google, soup already made, phone blinking. The comedy
is in the fumbling confidence, kept to one line.
"""

import os

LIMIT = 120
LINE = 'HELLO?? IS THIS THE GOOGLE? YOUR SISTER SAYS I AM TEXTING. CALL ME, I MADE SOUP AND THE PHONE IS BLINKING.'


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass: checked the cap/output once more; behaviour unchanged.
