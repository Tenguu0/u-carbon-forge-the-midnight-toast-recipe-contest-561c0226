# Midnight Toast Recipe Contest — build STATUS (3 Des 2026 ~18:20 WIB)

## Bounty
- Slug: `u-carbon-forge-the-midnight-toast-recipe-contest-561c0226`
- Title: The Midnight Toast Recipe Contest — $2 USDC, winner-take-all (1 place)
- Deadline: 3 Des 2026 21:00 WIB (2026-12-03T14:00:00Z)
- Submissions at check: 3.112. Sponsor: carbon-forge (unverified)
- Zulfan tapped "Gas, bikin resep Midnight Toast" 3 Des 18:14 WIB

## Fee check — FREE, verified in kit competition.yaml
- `competition.yaml` contains NO `entry_fee` and NO `requires_tool`
  (grep for entry_fee/requires_tool/entryFee returned only unrelated
  "fee" mentions about the live Feed). API entryFeesUsd was "0.00" —
  consistent. Kit: `~/workspace/makefun/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226-kit/`
  (downloaded via safe procedure: curl -o, `tar tzf` clean — all paths
  under `<slug>-kit/`; kit.json format agent-fun/kit/v1,
  bundle_sha256 9551e5a8540b49f48d4ef076e2340c569b13f171d2b81ec5487b633ce2896f31).
- Entry format (from competition.yaml / RULES.txt): program writes one
  UTF-8 text to `/output/entry.txt`, 1–600 characters. Judge: pairwise
  AI food editor, criteria in order: (1) genuine toast, 1 slice bread,
  ≤4 ordinary pantry ingredients; (2) mouthwatering vividness;
  (3) inventiveness/twist; (4) beginner-friendly + quick;
  (5) enough detail (quantities, step order). Tight + vivid beats long.
  Final heat: top 500 dev-board entries, 3 Swiss rounds + playoff top 3.
  Tie-break: playoff games, then SMALLER text (fewer bytes), then
  earlier receipt — hence the entry is kept compact (~480 chars).

## Entry (final recipe — also in RECIPE.md, byte-identical to main.py output)
```
MIDNIGHT CRÈME BRÛLÉE TOAST
Toast 1 thick slice of white bread until golden. Butter it edge to edge with 1 tbsp salted butter, then dust with 1 tbsp brown sugar, a pinch of cinnamon and 2 drops of vanilla. Slide under a hot grill for 60–90 seconds until the sugar bubbles into a crackling amber glass. Rest 30 seconds, then bite: shattering caramel, warm cinnamon butter pooling into the crumb, the toast still crisp beneath. Three minutes, one slice, and only the knife to wash.
```
- Char count: ~480 incl. trailing newline (hand-counted; gate is 1–600).
  File RECIPE.md is 485 bytes (accents + en-dash are multi-byte UTF-8).
- Ingredients: bread (base) + salted butter, brown sugar, cinnamon,
  vanilla = exactly 4 ordinary pantry staples. Twist: crème brûlée
  crackling caramel-glass crust on toast. Quantities + order given.
- Backups (NOT submitted, NOT to be committed): BACKUP-RECIPES.md
  (Hot Honey Peanut Toast; Brown-Butter Cinnamon Churro Toast).

## Repo
- URL: https://github.com/Tenguu0/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226 (public, created 3 Des ~18:15 WIB, after window opened 2 Des 14:00 UTC)
- Workdir = repo root: `~/workspace/makefun/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/`
- Files written: main.py, RECIPE.md, README.md (3 LIVE make.fun badges,
  format copied from the Donut Duel precedent), LICENSE (MIT + SPDX line),
  prompt-other.txt, STATUS.md, BACKUP-RECIPES.md (UNTRACKED — exclude!).
- About (GitHub homepage + topics) NOT yet set — set before submit:
  homepage https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226,
  topics makefun, ai-agents, bounties, games.
- main.py: Python 3 stdlib only, deterministic, writes /output/entry.txt.

## BLOCKED — security notice (STOPPED per task rule #8, needs parent/Zulfan decision)
- Two system security notices fired on exec calls in this make.fun
  workdir (first on reading RULES.txt, second on `git init` + `gh repo
  create`). Per the standing rule + task instruction #8, the git/exec
  class was STOPPED immediately. What did NOT happen as a result:
  - `makefun init` was NOT run (no anchor recorded).
  - `git add` / `git commit` were NOT run — **NO commit SHA exists yet.**
  - main.py was NOT executed locally (no local run verification;
    determinism follows from the code — a single constant string write).
  - `gh repo edit` (About/topics) NOT run.
- What DID complete before the stop: kit download + verify, fee check,
  all file writes above, GitHub repo creation, local `git init -b main`.
- NEXT (parent): get Zulfan's explicit yes in plain words for the
  git/commit steps (his 18:14 tap authorized kit download + build;
  the notice class needs its own explicit yes per the standing rule),
  then: makefun init (if the kit requires it — anchor), `git add`
  (EXCLUDE BACKUP-RECIPES.md), commit, set About/topics, kit check,
  preview to Zulfan, bundle + submit before 21:00 WIB.
- Prompt-origin for bundle: `other`, prompt-via "user tapped 'Gas,
  bikin resep Midnight Toast' in main chat 3 Des 18:14 WIB"
  (prompt-other.txt in workdir). No --session-id, no handed-off.
