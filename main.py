"""It works on my machine excuse, one line, 135 characters.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset), with no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "Closing as won't fix: the build trusts an expired 2021 root cert "
    "cached in my keychain, and prod refusing legacy trust is an ops issue."
)

if not 1 <= len(LINE) <= 200:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-200")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
