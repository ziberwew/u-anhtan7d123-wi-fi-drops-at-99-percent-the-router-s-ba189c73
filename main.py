#!/usr/bin/env python3
"""Wi-Fi drops at 99% — one-line entry. Stdlib only."""
import os
import sys
from pathlib import Path

LINE = "I dropped you at 99%; commitment issues look better with a progress bar."


def validate(line: str) -> None:
    if not (1 <= len(line) <= 180):
        raise ValueError(f"length {len(line)} not in 1..180")
    if "\n" in line or "\r" in line:
        raise ValueError("must be single-line")
    if line != line.strip():
        raise ValueError("no leading/trailing whitespace")
    line.encode("utf-8")  # raises if not encodable


def output_path() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./entry.txt")


def main() -> int:
    validate(LINE)
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    raw = out.read_bytes()
    if raw != (LINE + "\n").encode("utf-8"):
        raise RuntimeError("byte-exact read-back mismatch")
    back = raw.decode("utf-8").rstrip("\n")
    validate(back)
    if back != LINE:
        raise RuntimeError("read-back mismatch")
    print(f"OK {len(LINE)}/180 -> {out}")
    print(back)
    return 0


if __name__ == "__main__":
    sys.exit(main())
