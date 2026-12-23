#!/usr/bin/env python3
"""Draft Santal-inspired formula (natural-EO concept, superseded)."""
import os

ENTRY = """Santal-Inspired Draft - 50.0g
TOP: cardamom EO 0.4g. HEART: violet leaf 10% stock 0.4g; orris butter 10% stock 0.8g.
BASE: sandalwood EO 3.0g; Atlas cedarwood 1.5g; ambrette seed 0.5g; vetiver 0.3g; benzoin 0.6g.
Add perfumer's alcohol to 50.0g total. Macerate 14 days dark, rest 7 days.
Patch-test on inner elbow for 48 hours before wearing."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
