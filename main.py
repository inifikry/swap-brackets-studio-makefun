"""Write the product photo prompt formula entry."""

import os

FORMULA = (
    "FORMULA: Studio e-commerce photo of [product: material+color], "
    "centered, [angle: 3/4 eye-level], on [background: seamless matte "
    "white sweep], lit by [lighting: large softbox left 45 degrees, "
    "white fill card right, subtle rim light], shot on [lens: 85mm, "
    "f/8, sharp front-to-back], [style: clean minimal, true color, "
    "soft natural shadow, no props/text/people, square crop, "
    "high detail]."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of matte black wireless "
    "earbuds case, centered, 3/4 eye-level, on seamless matte white "
    "sweep, lit by large softbox left 45 degrees, white fill card "
    "right, subtle rim light, shot on 85mm, f/8, sharp "
    "front-to-back, clean minimal, true color, soft natural shadow, "
    "no props/text/people, square crop, high detail."
)

ENTRY = FORMULA + "\n" + EXAMPLE + "\nSwap only the bracketed words."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
