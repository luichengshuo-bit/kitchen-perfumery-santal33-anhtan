"""Generates the Santal 33 inspired-by home perfumery recipe entry."""

import os

ENTRY_TEXT = """Santal 33-Inspired Home Fragrance (20% EDP, 100g)
Not the proprietary formula.

Concentrate (20.0g total):
- Base (6.0g): Sandalwood 3.0g, Virginia Cedar 1.5g, Ambroxan 1.0g, Leather 0.5g
- Heart (8.0g): Papyrus 2.0g, Iris 2.0g, Violet 2.0g, Musk 2.0g
- Top (6.0g): Cardamom 4.0g, Bergamot 2.0g

Solvent:
- 95% Ethanol: 80.0g (Total: 100.0g)

Blending Order:
1. Weigh base, heart, and top notes into a beaker; swirl gently.
2. Add 80.0g ethanol, seal tightly.

Maceration:
- 4 weeks in a cool, dark place, swirling weekly.

Patch-Test Safety Note:
Apply a drop of the finished diluted blend to your inner forearm. Wait 24 hours. Stop use immediately if irritation occurs."""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        target_path = os.path.join(output_dir, "entry.txt")
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        target_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
