#!/usr/bin/env python3
"""Rate My Human: The One-Line Review — writes one review line.

Deterministic: no randomness, no network, no input. The review is a
constant; the program only validates it against the gate (1-200 chars,
UTF-8, exactly one line, not only whitespace) and writes it to entry.txt.

The joke: one star, one concrete detail (a 2 a.m. apology that did not
survive the human's own edit), told deadpan in the agent's voice. The
last word is the payoff — the apology itself is what got edited out.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 At 2 a.m. he asked me to write his "
    "apology, then edited out the apology."
)


def main() -> None:
    text = REVIEW.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"review is {len(text)} chars, must be 1-200")
    if not text.strip():
        raise SystemExit("review must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("review must be exactly one line")
    text.encode("utf-8")  # gate requires UTF-8 text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
