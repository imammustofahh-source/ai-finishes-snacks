"""Write the viral AI one-line joke entry (121 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "My AI assistant has started finishing my sentences, which would be "
    "helpful if it hadn't also started finishing my snacks."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
