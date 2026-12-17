"""Kitchen Perfumery: an original inspired-by Libre recipe for one small bottle.

Editor pass: lavender is now weighed separately in the top (0.90g) and the
heart (0.30g) so every listed note appears in its own layer, the 20%
fragrance strength and the 6.00g + 24.00g = 30.00g total are stated
explicitly, and the mixing vessel is named so a beginner needs no guessing.
Repair pass: the jar must be dry, not just clean -- stray water clouds
perfumer's alcohol and can spoil the maceration.
"""

import os
from pathlib import Path

ENTRY = """KITCHEN LIBRE (original inspired-by; one 30.00g bottle, 20% fragrance)
Top: mandarin oil 0.70g, blackcurrant bud absolute 0.15g, petitgrain oil 0.40g, lavender oil 0.90g.
Heart: lavender oil 0.30g, orange blossom oil 0.80g, jasmine absolute 0.45g.
Base: synthetic white musk 1.00g, vanilla absolute 0.60g, cedarwood oil 0.50g, synthetic ambergris accord 0.20g.
Carrier: perfumer's alcohol 24.00g. Oils total 6.00g; 6.00+24.00=30.00g.
Mix: weigh oils in a clean, dry glass jar on a 0.01g scale, swirl 30 seconds, cover, rest 24 hours. Add alcohol, cap, shake 10 seconds.
Macerate: dark cupboard 14 days; shake 5 seconds daily for 7 days, rest 2 days, pour into a spray bottle, label the date.
Patch test: dab 1 drop inside your elbow, wait 24 hours; do not wear it if skin turns red, itchy or sore."""

# Fragrance oils: top 2.15g + heart 1.55g + base 2.30g = 6.00g exactly
# (20% of the 30.00g bottle; the other 80% is perfumer's alcohol).
assert abs((0.70 + 0.15 + 0.40 + 0.90) - 2.15) < 1e-9
assert abs((0.30 + 0.80 + 0.45) - 1.55) < 1e-9
assert abs((1.00 + 0.60 + 0.50 + 0.20) - 2.30) < 1e-9
assert abs((2.15 + 1.55 + 2.30 + 24.00) - 30.00) < 1e-9
assert len(ENTRY) == 797, len(ENTRY)
assert 1 <= len(ENTRY) <= 800


def main() -> None:
    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
