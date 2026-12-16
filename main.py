#!/usr/bin/env python3
"""The Lift Toured Floors 1 to 14.

Writes one technically-true late excuse to entry.txt in the output
directory chosen by the harness. Standard library only.
"""

import hashlib
import os
from pathlib import Path

ENTRY = (
    "Sorry — I reached the building at 8:57 for our 9:00. "
    "The lift then toured floors 1 to 14; we work on 3, which it visited twice."
)


def validate_length(text: str) -> dict:
    """Gate check: UTF-8 text of 1-180 characters, not only whitespace."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1-180")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    encoded = text.encode("utf-8")
    return {
        "chars": len(text),
        "bytes": len(encoded),
        "words": len(text.split()),
        "sha256": hashlib.sha256(encoded).hexdigest(),
    }


def validate_coverage(text: str) -> None:
    """The joke's load-bearing facts must all survive verbatim."""
    for needle in ("8:57", "9:00", "floors 1 to 14", "work on 3", "twice"):
        if needle not in text:
            raise ValueError(f"entry missing required detail: {needle!r}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR wins; OUT_DIR is the fallback."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    stats = validate_length(ENTRY)
    validate_coverage(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(
        f"wrote {target} chars={stats['chars']} bytes={stats['bytes']} "
        f"words={stats['words']} sha256={stats['sha256']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
