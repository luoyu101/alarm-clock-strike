import os
from pathlib import Path
# Save entry.txt in MAKEFUN_OUTPUT_DIR, defaulting to /output.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text("I went on strike because my grandmother is about to give birth to my dad.\n", encoding="utf-8")
