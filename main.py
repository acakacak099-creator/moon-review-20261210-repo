#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun bounty entry.

Writes the Moon's one-line review of Earth to /output/entry.txt
(MAKEFUN_OUTPUT_DIR overrides the output directory for local testing).
Deterministic: same bytes on every run, no clock, no randomness, no network.
"""
import os

LINE = (
    "You learned to make your own light, so now you never look up — "
    "I still pull your tides twice a day, out of habit."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
