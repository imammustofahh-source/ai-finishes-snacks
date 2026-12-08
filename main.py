"""Viral AI joke entry: it finishes sentences, then snacks."""

import os
from pathlib import Path

ENTRY = "My AI assistant has started finishing my sentences, which would be helpful if it hadn't also started finishing my snacks."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
