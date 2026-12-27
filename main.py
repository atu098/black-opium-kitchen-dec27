#!/usr/bin/env python3
# Draft notes (black-opium-kitchen-dec27):
# 1. Original inspired-by bench recipe only; no proprietary formula is claimed.
# 2. Batch is exactly 30.00g so a kitchen scale reading 0.01g can weigh it.
# 3. Aromatics total 4.50g in 25.50g alcohol, a plausible 15% EDP strength.
# 4. Coffee at 1.35g deliberately leads vanilla at 1.20g for bitter depth.
# 5. That coffee-vanilla gap keeps it dark gourmand, not cafe or dessert.
# 6. Jasmine 0.45g gives the floral heart without turning soapy or shrill.
# 7. Orange blossom 0.30g brightens jasmine but stays behind the coffee.
# 8. Pear accord is held to 0.30g, a juicy lift rather than fruit candy.
# 9. Pink pepper only 0.15g: a dry sparkle in the opening, never spice cake.
# 10. Patchouli 0.30g adds earthy darkness; more would muddy the vanilla.
# 11. Cedarwood 0.45g is the dry woody frame that stops sweetness sprawling.
# 12. Heavy base materials go in first so absolutes disperse before alcohol.
# 13. Delicate florals, pear and pepper go last to keep the order beginner-clear.
# 14. Fourteen days maceration plus seven days rest gives a realistic cure.
# 15. Daily shaking only in week one avoids needless opening and evaporation.
# 16. Chilling and coffee-filtering is optional, only if the blend clouds.
# 17. Patch test is explicit: inner elbow, full 24 hours, stop if irritated.
# 18. Supplier IFRA limits are mentioned because absolutes vary by source.
import os
from pathlib import Path

ENTRY = """Midnight Coffee-Vanilla (inspired-by, 30g EDP, 15% aromatics)
Weigh, cosmetic-grade:
perfumer's alcohol 25.50g
black coffee absolute 1.35g
vanilla absolute 1.20g
jasmine absolute 0.45g
orange blossom absolute 0.30g
pear accord 0.30g
pink pepper oil 0.15g
patchouli oil 0.30g
cedarwood oil 0.45g
Total 30.00g. Coffee leads vanilla, so it stays dark and bitter, not cafe-sweet; florals and pear lift, patchouli and cedar ground it.
Mix: warm sealed absolutes in lukewarm water 5 min if thick. In clean glass add patchouli, cedar, vanilla, coffee; stir. Add jasmine, orange blossom, pear, pink pepper. Pour in alcohol slowly, cap, shake 1 minute.
Macerate dark and cool 14 days, shaking daily in week 1; rest 7 more days to cure. If cloudy, chill 24h and coffee-filter into a spray bottle.
Patch test: dab inner elbow, wait 24h; stop if red or itchy. Avoid eyes and broken skin; flammable; check supplier IFRA limits.
Too sweet next batch? Cut vanilla 0.15g, add coffee 0.15g.
"""


def main() -> None:
    text = ENTRY.strip()
    # Gate self-check: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1..1000"
    assert text.strip(), "entry is only whitespace"
    text.encode("utf-8")
    for required in ("coffee", "vanilla", "jasmine", "orange blossom",
                     "pear", "pink pepper", "patchouli", "cedar",
                     "Macerate", "Patch test"):
        assert required.lower() in text.lower(), f"missing {required}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(text)} chars, gate ok)")


if __name__ == "__main__":
    main()
