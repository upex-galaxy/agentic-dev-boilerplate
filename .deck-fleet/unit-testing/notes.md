# Notes: unit-testing deck

## Files changed
- `packages/decks/unit-testing/how-it-works.es.html` and `.en.html`: rebuilt on the test-automation pilot player (cover with Explicit/Implicit toggle, origin, folder tree, 4-phase map, 12 tool scenes, 4 checkpoints, `#reader` with 15 topics). 23 slides each.
- `.deck-fleet/unit-testing/*`: plan, log, generator (`build.py`, `data.py`), grids, feedback, delivery marker.
- Docs home and ROADMAP entries untouched.

## Coverage
`cover.cjs` against the production snapshot: 12 production sections, 15 Detail topics, 2 items missing per language and both are the intended corrections (OpenCode and Codex prose notes, see feedback CONFLICT). The TDD section is split in two topics, the hero and footer text live in Portada and Cierre.

## Verification
Review tool: parity true (23/23 slides, same kinds and phases), no errors, pane area 0.55 at 1440 with minimum font 16.7 px, 0.36 at 768 and 0.40 at 390 with 12 px minimum, no `hscroll`, no `clip` at 390, only the known `clip station` at 1440 and 768. `hop.cjs`: every tool change prints "From cargo To". Cover prompts read after clicking every logo and Codex then Implicit then Explicit, ES and EN identical. Repository checks: `format:check`, `lint:check`, `docs:check` pass.

## Untested
Real touch devices and Safari or Firefox (Chromium only). Reduced-motion was exercised through the capture tool; the live motion was sampled with `mid.cjs` on slide 5 only. The light theme was spot-checked, not captured for every slide.
