# Notes: pr-review-lead deck

## Files changed
- `packages/decks/pr-review-lead/how-it-works.es.html`
- `packages/decks/pr-review-lead/how-it-works.en.html`
- `.deck-fleet/pr-review-lead/` (plan, log, notes, feedback, delivery, grids)

No index line was touched (the docs home and ROADMAP entries stay as they were).

## Shape
27 slides, 4 phases (Preparar, Analizar, Presentar, Publicar), 16 Detail topics, 4 checkpoints of 3 questions. Player, CSS, icons, `transfer`, map, breadcrumb, `#reader` and quiz come from the `test-automation` pilot; only data and three small `screenFor` generalizations changed (configurable board columns, app name and ids; `gh`/`rm` prompt; `too_large` bad chip). Chat window is `Dev · Chat` (LESSON 17).

## Coverage
All 11 production sections, the hero (lede, chips, pipeline) and the footer idea are in the 16 Detail topics (see `plan.md`). `cover.cjs` against the production decks reports only the invocation host notes as missing (ES 2, EN 3 lines): they were corrected on purpose (CONFLICT in `feedback.md`). Everything else matches by normalized text.

## Verified
`review.cjs`: ES/EN parity true, no page errors, 1440 area 0.55 and min font 16.7 px, 768 and 390 min font 12 px, no hscroll; the only `clip` findings are the known `clip station`, and the 390 diff gutter wrap was fixed. `hop.cjs`: every tool change prints "From cargo To". Cover: all four logos in Explicit (Claude Code `/`, Codex `$`, OpenCode `/`, Pi `/skill:`), Implicit, back to Explicit, ES and EN, no external requests. Screenshots reviewed at 1440, 768 and 390 (dark and light), the Detail panel and a mid-hop phone capture.

## Untested
Safari and Firefox. Real touch devices. The 768 contact sheets are light theme for ES and dark for EN (and the opposite at 1440 and 390): both themes were looked at, not every slide in both.
