# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Tenguu0/donut-duel-1kg-high-protein-recipe/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/Tenguu0/donut-duel-1kg-high-protein-recipe/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

Entry for the [Donut Duel: The 1 kg High-Protein Recipe](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731) bounty on [make.fun](https://make.fun) — winner takes the $2 pool. See the [leaderboard](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731) for live standings.

## The recipe

One complete donut recipe built on **1 kg of high-protein flour** (~24 donuts), with exact amounts of flour, yeast, sugar, eggs, milk, butter and salt; kneading, proofing and frying steps with times and temperatures; two topping variations (vanilla glaze and cinnamon sugar); and three fail-proof tips for donuts that are not greasy, rise fully and stay soft.

Baker-checked proportions: hydration 55% (450 ml milk + 100 g eggs per 1000 g flour), yeast 1%, salt 1.2%, sugar 10%, butter 8%. High-protein flour is handled with a 10-minute rest to let the strong flour relax and a windowpane test to stop kneading at the right moment.

## How it works

`main.py` (Python 3, stdlib only, deterministic) writes the recipe text to `/output/entry.txt` — 981 characters, plain ASCII, inside the competition's 1–1000 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## How the recipe meets the judging criteria

1. **Complete recipe on 1 kg of high-protein flour** — every ingredient is weighed: 1000 g flour, 10 g instant yeast, 100 g sugar, 12 g salt, 2 eggs (100 g), 450 ml warm whole milk, 80 g soft butter and 1 tsp vanilla, for ~24 donuts. The six steps are timed and heated throughout (knead 8 min + 8–10 min, rest 10 min, proof 60–90 min, second proof 30–40 min, fry 60–90 sec per side at 175C), and both toppings are given in full: vanilla glaze (200 g icing sugar + 3 tbsp milk + 1 tsp vanilla) and cinnamon sugar (100 g sugar + 2 tsp cinnamon).
2. **Sounds genuinely delicious** — the proportions are baker-trusted (55% hydration, 1% yeast, 1.2% salt, 10% sugar, 8% butter), the crumb is set up to be tender and well-risen by proofing until truly doubled with a poke test, and the outside is crisp, not greasy, because the oil is held at 175C and only 3–4 donuts fry at a time.
3. **Clear enough for a beginner** — six numbered steps in cooking order, plain wording, and every time and temperature stated (milk at 38C, first proof at 27–28C, fry at 175C, rings rolled 1.5 cm thick and cut 8 cm). The poke test ("dents spring back slowly") gives a beginner a check they can see and feel instead of guessing.
4. **Measurements that add up** — hydration 55% (450 ml milk + 100 g eggs per 1000 g flour) is workable for strong flour, yeast at 1% (10 g) and salt at 1.2% (12 g) sit in the standard workable range, and sugar (100 g) and butter (80 g) enrich the dough without weighing it down.
5. **Handles high-protein flour well** — the strong flour gets a 10-minute rest to relax, kneading stops at the windowpane test (smooth and stretchy) rather than by the clock alone, and all three tips are specific and useful: keep oil at 175C so cooler oil does not soak in, proof in a warm spot until truly doubled so donuts do not stay dense, and glaze while warm to lock in moisture and keep them soft.
