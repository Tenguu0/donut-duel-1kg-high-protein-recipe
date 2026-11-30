# Donut Duel — DRAFT recipe (prepared 30 Nov ~08:35 WIB, pre-window)

**Status: NOT BUILT.** Window opens 30 Nov 21:00 WIB (14:00 UTC); this session
started 08:29 WIB, before opening, so no repo/entry was created here — the
post-open builder must write the program in its own fresh session.

Draft entry text below — **981 characters** (982 with trailing newline), verified
with `python3 -c len()`. Fits the 1–1000 char gate. Baker-checked proportions:
hydration 55% (450ml milk + 100g eggs / 1000g flour), yeast 1%, salt 1.2%,
sugar 10%, butter 8%. Covers all 5 judge criteria: exact amounts, timed steps,
two toppings, three specific tips, high-protein flour handling (10-min rest +
windowpane test).

```
1 KG HIGH-PROTEIN DONUTS (~24)
DOUGH: 1000g high-protein flour, 10g instant yeast, 100g sugar, 12g salt, 2 eggs (100g), 450ml warm whole milk (38C), 80g soft butter, 1 tsp vanilla.
1. Mix flour, yeast, sugar, salt. Add milk, eggs, vanilla; knead 8 min.
2. Add butter; knead 8-10 min until smooth and stretchy (windowpane test).
3. Rest 10 min to let strong flour relax.
4. Proof 60-90 min at 27-28C until doubled.
5. Roll 1.5 cm thick, cut 8 cm rings. Proof 30-40 min until puffy; poke test: dents spring back slowly.
6. Fry at 175C, 60-90 sec per side, until golden. Drain on a rack.
TOPPINGS: (1) Vanilla glaze: 200g icing sugar + 3 tbsp milk + 1 tsp vanilla. (2) Cinnamon sugar: 100g sugar + 2 tsp cinnamon; toss while warm.
TIPS: (1) Not greasy: keep oil at 175C - cooler oil soaks in; fry 3-4 at a time. (2) Rise fully: proof in a warm spot until truly doubled; under-proofed donuts stay dense. (3) Stay soft: stop kneading at windowpane, glaze while warm to lock in moisture.
```

Post-open builder notes:
- Program (main.py or main.ts at repo root) writes exactly this text to
  /output/entry.txt. Use plain ASCII (38C / 175C, no degree symbol) so
  char count == byte count.
- Repo must be created AFTER 21:00 WIB, README with 3 live make.fun badges,
  About with bounty homepage + `makefun` topic, LICENSE with SPDX line.
- Kit check (`node cli/makefun.mjs check`) must PASS before parent bundles.
- Deadline: 1 Dec 2026 21:00 WIB. Blind round 1 cutoff 30 Nov 22:00 UTC
  (1 Dec 05:00 WIB) — submitting before that gets it into round 1.
