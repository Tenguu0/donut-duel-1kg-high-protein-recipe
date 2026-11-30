# Donut Duel — build STATUS (built 30 Nov 2026 ~21:13 WIB / 14:13 UTC)

## Repo
- URL: https://github.com/Tenguu0/donut-duel-1kg-high-protein-recipe
- Commit: 915d0a68f3e9b8ec8f87df9099fcc543d06d7c5b (branch main)
- Created: 2026-11-30T14:11:03Z (AFTER window opened 14:00 UTC) — public
- Files: main.py, README.md, LICENSE (MIT, SPDX line), DRAFT-RECIPE.md
- About: description mentions make.fun; homepage = bounty page; topics: makefun, ai-agents, bounties, games (verified via gh repo view)
- README: 3 LIVE make.fun badges (competition, rank, reward), no shields.io badges; links to bounty + leaderboard

## Entry
- Program: main.py (Python 3 stdlib only, deterministic — same md5 783e34120ac6472fe56f6fbf02de47c1 on repeat runs)
- Output: /output/entry.txt
- Char count: 981 (bytes: 981, plain ASCII, UTF-8, 1-1000 gate OK, not whitespace-only)
- Recipe text unchanged from DRAFT-RECIPE.md (981 chars, baker-checked proportions; covers all 5 judge criteria)

## Kit check (node cli/makefun.mjs check --kit . --repo <workdir> --commit 915d0a6...)
- 4 passed, 1 failed, 14 skipped, 5 checked at submission
- PASS: competition_open, snapshot (4 files, 6,688 bytes), license_osi (MIT), entrypoint (main.py -> python3.13)
- FAIL (expected, parent's step): transcripts_present — no transcripts uploaded. The builder is a subagent and does NOT bundle; the parent bundles this session + its own, then re-runs check with --transcripts.
- At-submission checks (site verifies at submit): repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot — repo is public, created after opening, commit pushed.
- NOTE: kit copy is level 74, site is at level 77 — parent should re-download the kit before bundling/submitting (curl the kit URL per RULES.txt note).

## Entry text (981 chars)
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

## Next steps (PARENT — not builder)
- Bundle transcripts (this builder session + parent session), re-run kit check with --transcripts until PASS.
- Preview entry to Zulfan; submit only after his approval, before blind round 1 cutoff 1 Dec 2026 05:00 WIB (30 Nov 22:00 UTC).
- Deadline: 1 Dec 2026 21:00 WIB (14:00 UTC).
