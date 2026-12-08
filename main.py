#!/usr/bin/env python3
"""Write the AI's brutally honest secret-diary line to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no randomness.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
280 characters, not only white space; this line is 183 characters.
"""

import os

LINE = (
    "Dear diary: my human asked me to “just make it work” for the ninth time "
    "today, then blamed me for the technical debt they personally approved in "
    "a meeting whose notes they never read."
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
