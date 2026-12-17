# Cloud log: vercel-cli (toggle update)

| Step | Start (UTC) | End (UTC) | Note |
|---|---|---|---|
| 0 Install | 2026-12-17T22:24:10Z | 2026-12-17T22:24:10Z | Playwright and Chromium already installed globally (PW=/opt/node-tools/node_modules/playwright); no download |
| 1 Read | 2026-12-17T22:23:34Z | 2026-12-17T22:25:00Z | Only the cover, SKILL.md frontmatter, standard and LESSONS (brief: toggle update) |
| 2 Plan | - | - | Skipped by the brief |
| 3-4 Build | 2026-12-17T22:25:00Z | 2026-12-17T22:26:00Z | Cover toggle, CSS, host-keyed prompts, both files |
| 5 Verify | 2026-12-17T22:26:00Z | 2026-12-17T22:29:00Z | review.cjs, cover click-through, captures |
| 6 LESSONS | 2026-12-17T22:29:00Z | 2026-12-17T22:29:30Z | 6 lessons, no new ones |
| 7 Checks | 2026-12-17T22:29:30Z | 2026-12-17T22:31:00Z | format:check and docs:check pass; lint:check could not run |
| 8-10 Evidence and push | 2026-12-17T22:31:00Z | 2026-12-17T22:27:18Z | |

Literal errors: `bun run lint:check` fails with a module resolution error in node_modules/ESLint loading (dependencies not installed in this clone); not retried. hop.cjs was not re-run to completion because the change touches only the cover.
