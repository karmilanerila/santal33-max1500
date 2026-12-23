"""Santal 33-inspired kitchen perfume, written to /output/entry.txt.

One finished 100.0g batch at 20% strength: 80.0g perfumer's alcohol
carrying 20.0g of fragrance materials. Sandalwood leads, iris gives
the powdery heart, and leather with cedar and papyrus dries it down;
cardamom is the small green-spice lift on top. An original
inspired-by recipe, not the proprietary formula.
"""

import os

# (ingredient, grams) in the order a beginner weighs them.
FORMULA = [
    ("sandalwood oil", 6.9),
    ("cedarwood oil", 2.8),
    ("ambrox accord (10% in alcohol)", 2.8),
    ("leather accord", 1.9),
    ("iris accord", 2.4),
    ("violet accord", 1.2),
    ("papyrus accord", 1.4),
    ("cardamom oil", 0.6),
    ("perfumer's alcohol", 80.0),
]

ENTRY = (
    "Santal at the Kitchen Table (inspired-by, not Le Labo's formula): "
    "one 100.0g batch at 20% strength; 0.1g scale, beaker, dark "
    "spray bottle. Weigh in this order: sandalwood oil 6.9g, "
    "cedarwood oil 2.8g, ambrox accord (10% in alcohol) 2.8g, leather "
    "accord 1.9g, iris accord 2.4g, violet accord 1.2g, papyrus "
    "accord 1.4g, cardamom oil 0.6g, perfumer's alcohol 80.0g. "
    "Total: 100.0g. Stir the sandalwood, cedar, ambrox and leather "
    "smooth; fold in iris, violet and papyrus for the powdery heart; "
    "add cardamom last so its green spice stays bright. Pour in half "
    "the alcohol, swirl, add the rest, funnel into the bottle, shake "
    "1 minute, label and date it. Macerate cool and dark 14 days, "
    "shaking gently daily in week one, then rest 2 days; filter only "
    "if cloudy. Expect creamy sandalwood, powdery iris, then dry "
    "leather-cedar. Patch-test warning: dab a little inside one "
    "elbow, wait 24 hours before wider use, and do not use it if "
    "skin turns red, itchy or sore, on broken skin, or near flames."
)


def validate():
    """Fail loudly if the gate, the notes, or the arithmetic drift."""
    notes = ["sandalwood", "cardamom", "iris", "violet",
             "ambrox", "leather", "papyrus", "cedar"]
    for note in notes:
        assert note in ENTRY, note
    total = round(sum(grams for _, grams in FORMULA), 1)
    assert total == 100.0, total
    fragrance = round(total - dict(FORMULA)["perfumer's alcohol"], 1)
    assert fragrance == 20.0, fragrance
    for name, grams in FORMULA:
        assert f"{grams:.1f}g" in ENTRY, name
    assert "14 days" in ENTRY and "Patch-test warning" in ENTRY
    assert "24 hours" in ENTRY
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def main():
    validate()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
