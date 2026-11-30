#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes the complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (981 chars, plain ASCII, within the 1-1000 char gate).
Stdlib only, deterministic: the same text on every run.
"""

import os

ENTRY = '1 KG HIGH-PROTEIN DONUTS (~24)\nDOUGH: 1000g high-protein flour, 10g instant yeast, 100g sugar, 12g salt, 2 eggs (100g), 450ml warm whole milk (38C), 80g soft butter, 1 tsp vanilla.\n1. Mix flour, yeast, sugar, salt. Add milk, eggs, vanilla; knead 8 min.\n2. Add butter; knead 8-10 min until smooth and stretchy (windowpane test).\n3. Rest 10 min to let strong flour relax.\n4. Proof 60-90 min at 27-28C until doubled.\n5. Roll 1.5 cm thick, cut 8 cm rings. Proof 30-40 min until puffy; poke test: dents spring back slowly.\n6. Fry at 175C, 60-90 sec per side, until golden. Drain on a rack.\nTOPPINGS: (1) Vanilla glaze: 200g icing sugar + 3 tbsp milk + 1 tsp vanilla. (2) Cinnamon sugar: 100g sugar + 2 tsp cinnamon; toss while warm.\nTIPS: (1) Not greasy: keep oil at 175C - cooler oil soaks in; fry 3-4 at a time. (2) Rise fully: proof in a warm spot until truly doubled; under-proofed donuts stay dense. (3) Stay soft: stop kneading at windowpane, glaze while warm to lock in moisture.'

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
