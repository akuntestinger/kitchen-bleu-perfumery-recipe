#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe — make.fun entry.

Writes a short, simple DIY perfume recipe (inspired by the public
Bleu de Chanel notes only: lemon, grapefruit, mint, ginger, cedarwood,
sandalwood, incense; max 800 characters) to entry.txt in
$MAKEFUN_OUTPUT_DIR, or /output when unset.
"""

import os
import stat
from pathlib import Path

# The entry: 661 characters.
ENTRY = """Blue Kitchen, 30g (inspired by Bleu de Chanel)
Top: lemon 1.0g, mint 0.3g. Heart: grapefruit 1.5g, ginger 0.5g. Base: cedarwood 1.3g, sandalwood 1.0g, incense 0.4g. Notes total 6.0g; perfumer's alcohol 24.0g; makes 30.0g.
1. Put a clean 50ml amber spray bottle on a 0.1g kitchen scale, tare, and weigh base oils first, then heart, then top, taring between each.
2. Add alcohol to 30.0g total. Cap and shake 30 seconds until clear.
3. Macerate 14 days in a cool, dark cupboard, shaking gently daily the first week; rest 2 days, then test on paper before skin.
Safety: patch-test one spray on your inner elbow and wait 24 hours; do not use if red, itchy, or sore."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644


if __name__ == "__main__":
    main()
