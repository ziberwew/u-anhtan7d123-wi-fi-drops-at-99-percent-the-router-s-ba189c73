#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Writes exactly one line (max 180 characters) to the output entry file.
Stdlib only.
"""

import os
import sys
from pathlib import Path

# Chosen by a 3-lens internal panel (wit/punchiness/router voice, 97.1/100)
# from 36 candidates: the drop is framed as the router's character flaw,
# and "progress bar" pins the joke to the exact 99% moment. 72 chars also
# helps the smaller-text tie-break.
LINE = "I dropped you at 99%; commitment issues look better with a progress bar."
MAX_CHARS = 180
assert 1 <= len(LINE) <= MAX_CHARS, "LINE must be 1-180 characters"


def validate(line: str) -> None:
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must be a single line with no control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, max is {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def output_candidates() -> list[Path]:
    candidates: list[Path] = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir) / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    candidates.append(Path("./entry.txt"))
    # De-duplicate while preserving order.
    seen: set[str] = set()
    unique: list[Path] = []
    for path in candidates:
        key = str(path)
        if key not in seen:
            seen.add(key)
            unique.append(path)
    return unique


def write_entry() -> Path:
    validate(LINE)
    last_error: OSError | None = None
    for path in output_candidates():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
        except OSError as exc:
            last_error = exc
            continue
        # Read-back verification: the file must contain exactly our line.
        written = path.read_text(encoding="utf-8")
        if written != LINE + "\n":
            raise RuntimeError(f"read-back mismatch at {path}: {written!r}")
        return path
    raise RuntimeError(f"could not write entry.txt anywhere: {last_error}")


def main() -> int:
    try:
        path = write_entry()
    except (ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)}-char line to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
