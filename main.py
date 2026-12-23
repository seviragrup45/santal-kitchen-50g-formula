#!/usr/bin/env python3
"""Kitchen Perfumery: The Inspired-by Santal 33 Formula.

Writes the formula (1-1000 characters) to /output/entry.txt.
Deterministic, no network, no randomness: every run writes the same text.
"""
import os

ENTRY = """Santal-Inspired Kitchen Formula - 50.0g, ~15%, 14+7-day cure
Weigh (0.1g scale, amber glass; 10% stock = 1.0g material + 9.0g alcohol). TOP: cardamom EO 0.5g; violet leaf absolute, 10% stock, 0.3g. HEART: methyl ionone gamma 0.8g; Hedione 0.7g. BASE: Bacdanol 1.2g; sandalwood EO 0.8g; Javanol 0.6g; Virginia cedarwood 0.9g; Iso E Super 1.0g; Ambroxan 0.3g; Habanolide 0.5g; Suederal LT leather 0.2g; birch tar, 10% stock, 0.1g. Load 7.9g; add perfumer's alcohol 42.1g last. Total 50.0g.
Blend base, heart, top; add alcohol, cap, shake 1 min. Macerate dark/cool 14 days (shake daily, week 1), rest 7 days. If cloudy, chill 24h, paper-filter once; bottle, rest 48h. Label ingredients/date.
Safety: obey each supplier IFRA leave-on limit; flammable - no flame; keep from eyes, broken skin, children; never ingest. Patch-test 1 spray, inner elbow, 48h; stop if red/itchy.
Next batch: sharp? cardamom -0.1g, Bacdanol +0.1g. Flat? violet stock +0.1g, alcohol -0.1g. Smoky? halve birch stock."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 characters, got {len(text)}"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
