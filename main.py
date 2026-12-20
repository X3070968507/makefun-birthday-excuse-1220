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
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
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
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
