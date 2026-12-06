#!/usr/bin/env python3
"""Write the single-line entry for the last-$100 competition."""

import os
from pathlib import Path

ENTRY = (
    "I'd spend $55 on rent, $25 on groceries, $12 on phone data to apply "
    "for jobs, and $8 on a haircut — my last $100 buys shelter, food, "
    "signal, and looking employable, not desperate."
)


SPENDING = (55, 25, 12, 8)  # rent, groceries, phone data, haircut


def validate(entry: str) -> str:
    """Return the entry with its newline, rejecting anything off-spec."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty without outer whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if sum(SPENDING) != 100:
        raise ValueError("the spending breakdown must total $100")
    text = entry + "\n"
    if len(text) > 280:
        raise ValueError("entry exceeds 280 characters including newline")
    return text


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_OUTPUT"):
        value = os.environ.get(name, "").strip()
        if value:
            return Path(value).expanduser()
    if Path("/output").exists():
        return Path("/output")
    return Path("./output")


def main() -> int:
    text = validate(ENTRY)
    payload = text.encode("utf-8")

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_bytes(payload)
    os.chmod(target, 0o644)

    # Verify the exact bytes and permissions that a judge would read.
    if target.read_bytes() != payload:
        raise RuntimeError("read-back verification failed")
    if target.stat().st_mode & 0o777 != 0o644:
        raise RuntimeError("entry.txt must have mode 0644")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
