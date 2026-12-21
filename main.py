"""Good Girl, inspired: a kitchen perfumery recipe.

Gate (kit): /output/entry.txt, UTF-8, 1-1000 characters.
Judge brief, in order: only the seven public notes (almond,
coffee, tuberose, jasmine sambac, tonka bean, cacao, vanilla);
each note at a believable strength -- bright floral heart,
coffee and cacao middle, sweet almond, tonka and vanilla base;
every ingredient weighed in grams adding to a workable batch;
safe beginner mixing, maceration and patch-test steps with the
curing time stated; plain compact clarity.  The alcohol is the
carrier that makes the oils safe to wear, not an eighth note.
"""

import os

# (note, grams, layer) -- a 30 g batch at 20% perfume oils.
# The floral heart leads, coffee/cacao sit in the middle, and
# the sweet base is what lingers on skin.
NOTES = [
    ("vanilla", 0.90, "base"),
    ("tonka bean", 0.90, "base"),
    ("almond", 0.60, "base"),
    ("tuberose", 1.20, "heart"),
    ("jasmine sambac", 1.05, "heart"),
    ("coffee", 0.75, "middle"),
    ("cacao", 0.60, "middle"),
]
CARRIER_G = 24.00  # perfumer's alcohol, the carrier, not a note
ALLOWED = {"almond", "coffee", "tuberose", "jasmine sambac",
           "tonka bean", "cacao", "vanilla"}


def recipe():
    assert {name for name, _g, _layer in NOTES} == ALLOWED
    oils = sum(grams for _name, grams, _layer in NOTES)
    total = oils + CARRIER_G
    lines = [
        "Good Girl, inspired - a 30 g kitchen batch "
        "(20% perfume oils).",
        "Weigh each fragrance oil into a clean glass bottle, "
        "base first, then heart, then middle:",
    ]
    for layer in ("base", "heart", "middle"):
        parts = [f"{name} {grams:.2f} g"
                 for name, grams, where in NOTES if where == layer]
        lines.append(f"{layer.capitalize()}: " + ", ".join(parts) + ".")
    lines += [
        f"Carrier (not a note): perfumer's alcohol "
        f"{CARRIER_G:.2f} g. Total {total:.2f} g.",
        "1. Swirl the oils together and rest 1 hour so the "
        "base, heart and middle marry.",
        "2. Add half the alcohol, cap and shake gently; "
        "add the rest and shake again.",
        "3. Macerate and cure 14 days in a dark, cool "
        "cupboard, shaking gently daily for 7 days, then "
        "leave it undisturbed.",
        "4. Rest 48 hours, then decant into a labelled, "
        "dated spray bottle.",
        "Patch test first: one spray on the inner elbow, "
        "wait 24 hours, and do not use it if red or itchy. "
        "Keep from eyes, broken skin and flames; never "
        "ingest. Bright tuberose and jasmine open, coffee "
        "and cacao follow, and sweet almond, tonka and "
        "vanilla linger.",
    ]
    text = "\n".join(lines)
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as out:
        out.write(recipe())


if __name__ == "__main__":
    main()
