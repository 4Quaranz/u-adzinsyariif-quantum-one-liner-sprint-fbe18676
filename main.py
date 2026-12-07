#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun
u-adzinsyariif-quantum-one-liner-sprint-fbe18676.

Writes one line, at most 280 characters: something a quantum computer
would say. The line is written to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line, spoken by a quantum computer in the first person: it did the
# impossible part — solving the problem in every universe at once — and
# still lost to the most human failure of all, forgetting to save. The
# joke turns superposition into a customer-service complaint: infinite
# parallel effort, zero saved work. Many-worlds is the setup, the
# unsaved document is the punchline, and the computer is the one
# apologizing for a failure that was never its fault.
LINE = (
    "I'm a quantum computer: I solved your problem in every universe "
    "at once, and in all of them, you still forgot to save your work."
)


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(f"error: line is {len(LINE)} characters, must be 1-280",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        print("error: line must not contain control characters",
              file=sys.stderr)
        return 1
    if not any(word in LINE.lower() for word in
               ("quantum", "superposition", "entanglement",
                "schrödinger", "qubit")):
        print("error: line must be about quantum computing",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
