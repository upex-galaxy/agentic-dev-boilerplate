# Cloud log: git-flow-master

All times UTC, 2026-12-17.

| Step | Start | End | Notes |
| --- | --- | --- | --- |
| 0 Install | 22:24:55 | 22:25:15 | `npm i -s playwright @playwright/cli` and `npx playwright install --with-deps chromium` ok. No errors. |
| 1 Read | 22:25:20 | 22:27:00 | Brief, standard, LESSONS (6 at that time), pilot player (sprint-testing), SKILL.md (605 lines), reference list, evals.json, the production deck pair (15 bands plus hero). Callers verified by grep: `/sprint-development` (chain gate in Stage 2, PR in Stage 3) and `/autonomous-delivery`. No `disable-model-invocation` in the frontmatter. |
| 2 Plan | 22:27:00 | 22:27:53 | `plan.md` committed and pushed (7718e45). |
| 3 Build | 22:28:00 | 22:33:30 | Build script (outside the repo) generates both files from the pilot player, the slide data and the production topics. First run needed one CSS fix for the fifth map station. |
| 4 Checkpoint | 22:33:40 | 22:33:50 | Commit 7c5e664 pushed. |
| 5 Verify | 22:33:50 | 22:44:00 | `review.cjs`, `hop.cjs`, `mid.cjs` (phone hops), contact sheets at three widths, cover click tests, reader screenshots, token test at 390 and 768. Fix round 1: nowrap on title bar and chips, edit line targets, localized chat app name. No second round needed. |
| 6 LESSONS | 22:40:30 | 22:41:00 | `git -C /tmp/kit pull`: lessons 7 to 11 applied (prose invocation notes, highlighted token, tuteo, `bun install`, Pi button selector). |
| 7 Checks | 22:38:06 | 22:38:57 | `bun install --frozen-lockfile` ok. `bun run format:check`, `lint:check`, `docs:check` pass (re-run after the final prettier pass at 22:42:48; the first re-run flagged only the unformatted `delivery.json`, fixed with prettier). |
| 8 to 10 | 22:40:00 | 22:45:00 | Grids, notes, feedback, delivery marker, final push. |

Token test (hops at 390 and 768): ES 390 14/14, ES 768 14/14, EN 390 14/14 hops move at least 40 px with no ellipsis. EN at 768 was not run (the first run hit its own timeout).

Literal error at 22:43 (push of the last commit): `Claude skills alias missing: /home/user/agentic-dev-boilerplate/.claude/skills ... husky - pre-push script failed (code 1)`. Cause: `bun install` installed the husky hooks, and a fresh cloud checkout has no `.claude/skills` alias. Fix: `bun run agents:compat` (creates the untracked symlink), then the push passed.

## Conductor final audit (LESSONS 30)

Re-pulled `/tmp/kit` and rebuilt both decks on the refreshed pilot player (parameterized map columns, `--len` cover title, status-bar and route fallbacks, `x.label`). Replaced the pilot fallbacks `demo / tests / profile` with `demo / product`, the status-bar branch `qa` with `main`, `staging / public` with `demo / main` and the db sidebar `public` with `main`; the comment label stays `git`. The chat window is now `Dev · Chat` in the title bar and in every handoff label (LESSON 17).

Verification: `review.cjs` on ES and EN (parity true, no errors, no external requests, no horizontal scroll, minimum font 16.7 px at 1440 and 12.04 px at 768 and 390; only the known `clip station` false positive on the map slides). Token test at 390, 768 and 1440 in ES and EN: 14 of 14 hops move at least 40 px, no ellipsis. Slide 29 captured at all three widths in both languages. Grids regenerated (dark).
