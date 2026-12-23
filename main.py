#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one upgraded-egg breakfast line to /output/entry.txt.

Deterministic, offline, standard library only.
Honours MAKEFUN_OUTPUT_DIR when set (local grading driver), otherwise
writes to /output, falling back to ./output when /output is not
writable (e.g. running locally outside the judging harness).
"""

import os
from pathlib import Path

LINE = (
    "Fry one egg in chili crisp until its edges lace and crackle, "
    "baste the jammy yolk with hot oil, and eat it sizzling straight "
    "from the pan."
)


def main() -> None:
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("output")])
    for base in candidates:
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
