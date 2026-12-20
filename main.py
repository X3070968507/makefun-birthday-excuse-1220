#!/usr/bin/env python3
"""Write the funniest one-line excuse for forgetting a birthday."""
import os
import sys
from pathlib import Path

LINE = (
    "I didn't forget your birthday — I remembered it so hard last Tuesday "
    "that I celebrated early, ate cake alone, and now my brain thinks we're done."
)
MAX_CHARS = 200


def validate(line: str) -> None:
    if not line or line != line.strip():
        raise ValueError("entry must be one non-empty line with no outer whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def output_dir() -> Path:
    override = os.environ.get("ENTRY_OUTPUT_DIR")
    if override:
        return Path(override)
    root = Path("/output")
    return root if root.parent.exists() and os.access(root.parent, os.W_OK) else Path("output")


def main() -> int:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    payload = (LINE + "\n").encode("utf-8")
    tmp = out / ".entry.txt.tmp"
    tmp.write_bytes(payload)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    if target.read_bytes() != payload:
        raise RuntimeError("read-back verification failed: bytes differ")
    if target.stat().st_mode & 0o777 != 0o644:
        raise RuntimeError("read-back verification failed: mode is not 0644")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
