"""Write one funny, realistic prediction about ordinary life in 2030."""

import os
from pathlib import Path

LINE = (
    "In 2030, my fridge will order the milk by itself, "
    "then quietly judge me for the cake it saw me eat at midnight."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check(line: str) -> None:
    # Mirror the gate: one line of UTF-8 text, 1 to 160 characters.
    if not 1 <= len(line) <= 160:
        raise ValueError("prediction must be 1-160 characters")
    if "\n" in line or not line.strip():
        raise ValueError("prediction must be a single non-empty line")
    line.encode("utf-8")


def main() -> None:
    check(LINE)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_suffix(".tmp")
    staging.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    # Verify what landed on disk is exactly the line we checked.
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != LINE:
        raise RuntimeError("written entry does not match the prediction")


if __name__ == "__main__":
    main()
