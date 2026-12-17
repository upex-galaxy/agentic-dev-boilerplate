# Notes: autonomous-delivery deck

## Files changed
- `packages/decks/autonomous-delivery/how-it-works.es.html` and `.en.html`: rebuilt on the pilot player (32 slides, 4 phases, 21 tool scenes, 4 checkpoints, 15 Detail topics).
- `.deck-fleet/autonomous-delivery/`: plan, log, notes, feedback, grids, delivery marker.
- Docs home and ROADMAP entries untouched, as the brief says.

## Coverage
All 12 production sections plus the hero, the five-phase pipeline and the footer idea are converted by script (not retyped) into 15 Detail topics, distributed over the four phases (see `plan.md`). The only text edits are the two host cards of the "Invocarla" topic (see `feedback.md`).

## Verification
Review tool: ES/EN parity true, no console errors, no external requests, 1440 pane area 0.55 and minimum font 16.7 px, 768 and 390 minimum font 12.04 px, no hscroll, no findings other than the known `clip station`. Hop tool: every tool change prints from/cargo/to. Cover checked in ES and EN: each logo in Explicit, then Codex, Implicit, Explicit. Looked at: cover (390, 1440), all 32 slides at 1440 (ES), all 32 at 390 (EN), mid-hop captures, the Detalle panel at 1440 and 390.

## Untested
- Light theme was only measured by the review tool, not inspected slide by slide.
- 768 contact sheets were generated but not viewed individually.
- No real device, only Chromium headless.
