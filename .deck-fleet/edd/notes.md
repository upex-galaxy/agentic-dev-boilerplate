# Notes: edd deck

## Files changed

- `packages/decks/edd/how-it-works.es.html` and `how-it-works.en.html` (new, 23 slides each, four phases).
- `packages/decks/ROADMAP.md`: one row for the deck in the delivery table.
- `packages/pages-home/index.html`: one deck card (`edd`) before `pr-review-lead`.
- `.deck-fleet/edd/`: plan, log, grids, notes, feedback and delivery marker.

## Coverage summary

There was no production deck, so every Detalle topic comes from the skill sources: 19 topics across the four phases (overview, compact rules, contract, depth and gate keys, push and merge policy; direct push flow, the record, gotchas; CI evidence, review recipe, signed evidence commit, what the evidence proves; PR flow, verify and merge, the PR watcher, waiting on people, the human-gates list, chains and promotion, when a PR changes). `plan.md` holds the source-to-topic table. Spanish and English topics have identical IDs, phases and table shapes.

## Verification

- `review.cjs`: ES/EN parity true, no errors, 1440 pane area 0.55 with minimum font 16.7 px, 768 and 390 minimum font 12 px, no `hscroll`, only the known `clip station` finding.
- `hop.cjs`: every tool change prints `From cargo To` (Terminal to Dev · Chat `edd plan`, Pull request to Dev · Chat `diff`, Dev · Chat to Terminal `attest`, Terminal to Pull request `PR #42`, Pull request to Terminal `7d4e5f6`, Terminal to Dev · Chat `gates`). `mid.cjs` captures at 390 checked for the PR and the chat hops.
- Cover: every logo clicked in Explicit and Implicit, then Codex, Implicit, Explicit again, in both languages; the typed text is correct each time and Codex alone uses `$edd`.
- The whole deck walked by keyboard and clicks in both languages, quiz answers required, end reached at 23 / 23 with no page errors.
- Detalle panel opened for all 19 topics at 1440 and 390 in both languages: no dialog overflow, no empty topic.
- Repository checks: `bun run format:check`, `bun run lint:check`, `bun run docs:check` pass.

## Untested environments

Real Safari and Firefox, a physical phone, a screen reader, and the deck served from GitHub Pages (only `file://` was opened). Reduced motion was exercised through the screenshots (the grids use it); the animated hops were sampled with `mid.cjs` at 390 only.
