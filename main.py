"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes a beginner DIY perfume recipe (at most 1000 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is not
writable. The recipe is inspired by the publicly known Black Opium
notes only; it is not the real formula. Weights are checked to sum
to a sensible 15 g small batch before anything is written.
"""

ENTRY = (
    "Inspired-by Black Opium (not the real formula) - 15 g beginner batch\n"
    "Notes: pear + pink pepper top; black coffee, jasmine, orange blossom "
    "heart; vanilla, patchouli, cedar base.\n"
    "Fragrance 2.25 g: vanilla absolute 0.60, coffee absolute 0.35, "
    "jasmine absolute 0.30, orange blossom absolute 0.25, pear accord "
    "0.25, patchouli oil 0.20, cedarwood oil 0.20, pink pepper oil 0.10.\n"
    "Carrier: perfumer's alcohol 12.75 g (total 15.00 g).\n"
    "Mix: on a 0.1 g scale, weigh fragrance into a clean glass bottle "
    "(base notes first), swirl, add alcohol, cap and shake 30 seconds. "
    "Macerate cool and dark 3 weeks, shaking daily in week 1; rest 2 "
    "days, filter if cloudy, label with date.\n"
    "Safety: patch-test inner elbow and wait 48 h, then start with one "
    "spray; stop if red or itchy. "
    "Keep off eyes and broken skin, away from flames and children. Stay "
    "under each supplier's IFRA skin limits; dilute more if unsure. "
    "Use within 6 months."
)

GATE_MAX = 1000

# grams of each fragrance material, plus the alcohol carrier
GRAMS = {
    "vanilla absolute": 0.60,
    "coffee absolute": 0.35,
    "jasmine absolute": 0.30,
    "orange blossom absolute": 0.25,
    "pear accord": 0.25,
    "patchouli oil": 0.20,
    "cedarwood oil": 0.20,
    "pink pepper oil": 0.10,
}
ALCOHOL_G = 12.75

PUBLIC_NOTES = [
    "coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
]


def validate(text):
    assert isinstance(text, str), "entry must be text"
    chars = len(text)  # UTF-8 characters, not bytes
    assert 1 <= chars <= GATE_MAX, f"gate: need 1-{GATE_MAX} chars, got {chars}"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # must encode as UTF-8
    lowered = text.lower()
    for note in PUBLIC_NOTES:
        assert note in lowered, f"missing public note: {note}"
    assert "inspired-by" in lowered, "must say inspired-by"
    assert "not the real formula" in lowered, "must not claim the real formula"
    assert "patch-test" in lowered, "must include patch-test safety"
    fragrance = round(sum(GRAMS.values()), 2)
    total = round(fragrance + ALCOHOL_G, 2)
    assert fragrance == 2.25, f"fragrance should sum to 2.25 g, got {fragrance}"
    assert total == 15.00, f"batch should sum to 15.00 g, got {total}"
    assert all(g >= 0.10 for g in GRAMS.values()), "every weight weighable"
    return chars


def main():
    chars = validate(ENTRY)
    words = len(ENTRY.split())
    nbytes = len(ENTRY.encode("utf-8"))
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        path = "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        path = "./entry.txt"
    print(ENTRY)
    print(f"chars={chars} words={words} bytes={nbytes} wrote={path}")


if __name__ == "__main__":
    main()
