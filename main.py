#!/usr/bin/env python3
"""Kitchen Perfumery: The Inspired-by Santal 33 Formula.

Writes entry.txt (UTF-8, 1-1000 chars) to MAKEFUN_OUTPUT_DIR (default /output).
Deterministic, stdlib-only, with exact Decimal math and length assertions.
"""
from decimal import Decimal
import os
import re

FORMULA_ITEMS = (
    # (label, weighed_grams, neat_fraction)
    ("cardamom EO", Decimal("0.35"), Decimal("1")),
    ("violet leaf abs(10%)", Decimal("0.38"), Decimal("0.1")),
    ("methyl ionone gamma", Decimal("0.75"), Decimal("1")),
    ("Hedione", Decimal("0.65"), Decimal("1")),
    ("cypriol EO", Decimal("0.15"), Decimal("1")),
    ("Iso E Super", Decimal("1.30"), Decimal("1")),
    ("Bacdanol", Decimal("1.20"), Decimal("1")),
    ("VA cedarwood EO", Decimal("0.85"), Decimal("1")),
    ("Aust sandalwood EO", Decimal("0.65"), Decimal("1")),
    ("Habanolide", Decimal("0.60"), Decimal("1")),
    ("Suederal LT", Decimal("0.35"), Decimal("1")),
    ("Ambroxan", Decimal("0.30"), Decimal("1")),
    ("guaiacwood EO", Decimal("0.25"), Decimal("1")),
    ("Javanol(10%)", Decimal("0.60"), Decimal("0.1")),
    ("birch tar rect(1%)", Decimal("0.20"), Decimal("0.01")),
)
ADDED_ALCOHOL_G = Decimal("41.42")
TOTAL_BATCH_G = Decimal("50.00")

ENTRY = """Santal 33-Inspired EDP - 50.00g, 15.0% neat, 14+7d cure
0.01g scale, amber glass, 95% alc(SDA40B). 10%=1g+9g alc; 1%=1g 10%+9g alc.
TOP: cardamom EO 0.35g; violet leaf abs(10%) 0.38g. HEART: methyl ionone gamma 0.75g; Hedione 0.65g; cypriol EO 0.15g. BASE: Iso E Super 1.30g; Bacdanol 1.20g; VA cedarwood EO 0.85g; Aust sandalwood EO 0.65g; Habanolide 0.60g; Suederal LT 0.35g; Ambroxan 0.30g; guaiacwood EO 0.25g; Javanol(10%) 0.60g; birch tar rect(1%) 0.20g.
Load 8.58g (7.50g neat=15.0%, 1.08g stock alc) + alc 41.42g = 50.00g.
Order: base (warm guaiacwood if solid), heart, top, alc; cap, shake till clear (1-2m). Cure dark 15-20C 14d (shake daily wk1), rest 7d. Hazy? Chill 24h, paper-filter once, rest 48h. Label/date.
Safety: IFRA Cat 4 limits; rectified birch only. Flammable; no flame/eyes/broken skin/kids/ingest. Patch-test 1 spray inner elbow 48h; stop if red/itchy.
Tweaks(g): sharp? cardamom -0.10, Bacdanol +0.10. Flat? violet 10% +0.10, alc -0.10. Smoky? birch 1% -0.10, alc +0.10."""


def validate(text: str) -> None:
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"

    gross_charge = sum((w for _, w, _ in FORMULA_ITEMS), Decimal("0"))
    neat_load = sum((w * f for _, w, f in FORMULA_ITEMS), Decimal("0"))
    stock_alc = gross_charge - neat_load
    total = gross_charge + ADDED_ALCOHOL_G
    conc_pct = (neat_load / total) * Decimal("100")

    assert gross_charge == Decimal("8.58"), f"gross charge mismatch: {gross_charge}"
    assert neat_load == Decimal("7.50"), f"neat load mismatch: {neat_load}"
    assert stock_alc == Decimal("1.08"), f"stock alc mismatch: {stock_alc}"
    assert total == TOTAL_BATCH_G, f"total mismatch: {total}"
    assert conc_pct == Decimal("15.0"), f"conc mismatch: {conc_pct}"

    # Verify every ingredient weight appears verbatim in the entry text.
    for name, weight, _ in FORMULA_ITEMS:
        token = f"{name} {weight:.2f}g"
        assert token in text, f"missing ingredient token: {token}"

    # Verify stated summary line matches computed totals.
    m = re.search(
        r"Load (\d+\.\d+)g \((\d+\.\d+)g neat=(\d+\.\d+)%, (\d+\.\d+)g stock alc\) \+ alc (\d+\.\d+)g = (\d+\.\d+)g\.",
        text,
    )
    assert m, "summary totals line missing"
    vals = [Decimal(g) for g in m.groups()]
    assert vals == [gross_charge, neat_load, conc_pct, stock_alc, ADDED_ALCOHOL_G, total], (
        f"summary values mismatch: {vals}"
    )

    # Verify each next-batch tweak keeps the 50.00g batch balanced.
    tweak_line = text.splitlines()[-1]
    assert tweak_line.startswith("Tweaks(g): "), "missing tweaks line"
    for clause in tweak_line.split("?")[1:]:
        deltas = [Decimal(d) for d in re.findall(r"[+-]\d+\.\d+", clause)]
        assert len(deltas) >= 2 and sum(deltas) == Decimal("0"), f"unbalanced tweak: {clause!r}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    validate(text)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
