# Cloud log: project-foundation

Session: session_01Q6W2tyrrT5ZNVbNHsYZFAj (started on branch claude/deck-project-foundation-lxrwka, switched to docs/deck-project-foundation)

| Step | Start (UTC) | End (UTC) | Notes |
| --- | --- | --- | --- |
| 0 Install | 2026-12-17T22:29:46Z | 2026-12-17T22:31:51Z | playwright and chromium installed without errors |
| 1 Read | 2026-12-17T22:29:46Z | 2026-12-17T22:32:00Z | brief, standard, LESSONS (11, later 17), pilot ES, SKILL.md, references list, evals, production decks, callers |
| 2 Plan | 2026-12-17T22:32:00Z | 2026-12-17T22:32:16Z | plan.md pushed (ab578ee) |
| 3 Build | 2026-12-17T22:32:16Z | 2026-12-17T22:36:40Z | generator script (kept outside the repo) builds both files from the pilot player |
| 4 Checkpoint | 2026-12-17T22:36:43Z | 2026-12-17T22:36:50Z | decks pushed |
| 5 Verify | 2026-12-17T22:36:50Z | 2026-12-17T22:44:00Z | review.cjs, hop.cjs, mid.cjs, screenshots; two fix rounds |
| 6 LESSONS | 2026-12-17T22:40:57Z | 2026-12-17T22:42:00Z | lessons 12 to 17 applied (Dev · Chat window name, quotes, meta) |
| 7 Repo checks | 2026-12-17T22:42:12Z | 2026-12-17T22:45:00Z | format:check, lint:check, docs:check pass after `bun install --frozen-lockfile` |
| 8 to 10 Evidence and push | 2026-12-17T22:45:00Z | 2026-12-17T22:45:09Z | grids, notes, feedback, delivery |

Errors: none. Bugs found and fixed while building: a regex replacement with a literal `$1` (cover subtitle and h1 vanished), caught on the first screenshot.

## Audit round (conductor final audit)

| Step | Start | End | Notes |
| --- | --- | --- | --- |
| Re-pull kit and rebuild | 2026-12-17T23:20:00Z | 2026-12-18T00:05:00Z | new pilot already carries lessons 18, 19, 20, 35 (name and counter spans, margin-right under 720 px); generator rebuilt from it, h1 `--len: 19`, cargo tokens shortened (lesson 36), statusbar branch `main` (lesson 30), U+2011 in `/project‑adoption` (lesson 37) |
| Verify | 2026-12-18T00:05:00Z | 2026-12-18T00:22:00Z | gap.cjs 390/360/768/1440 in ES and EN, review.cjs, hop.cjs, mid.cjs, flow.cjs |
| Checks and evidence | 2026-12-18T00:22:00Z | 2026-12-18T00:30:00Z | grids regenerated, format:check, lint:check, docs:check pass |
