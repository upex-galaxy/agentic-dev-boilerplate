# Notes: project-adoption deck

## Files changed
- `packages/decks/project-adoption/how-it-works.es.html` and `how-it-works.en.html`: rebuilt on the test-automation pilot player (4 phases, 33 slides, 4 checkpoints of 3 questions, 17 Detalle/Details topics).
- `.deck-fleet/project-adoption/` evidence only. Docs home and ROADMAP untouched.

## Structure
Cover (Explicit/Implicit toggle, 4 host logos) · invocation routes · folder tree · Phase 1 Leer (gate, signals, fingerprint, v1 gate, conventions, tracker, baseline, questionnaire, web scan) · Phase 2 Planear (plan, seal, approval) · Phase 3 Escribir (stack, protected paths, credentials, catalogs, instructions, compat and API) · Phase 4 Cerrar (verification, a different exit code, closing the plan, hand-offs).

Tools used in frames: chat, terminal, editor, diff, Jira. No new frame was needed.

## Coverage
`cover.cjs` against the production decks: ES 4 of the production lines missing, EN 4 missing, all four in the old "Invocar" section (replaced on purpose, see feedback CONFLICT). Every other production paragraph, list item, table cell and code line is in a Detalle topic (coverage table in plan.md).

## Verification
- `review.cjs`: ES/EN parity true (33 slides, kinds, phases), no page errors, 1440 pane area 0.55 and minimum font 16.7 px, 768 and 390 minimum font 12 px, no hscroll; only the known `clip station` false positive remains.
- `hop.cjs`: every adjacent tool change prints "From cargo To", no "same" between different apps.
- Phone hops sampled with `mid.cjs` (slides 6, 9, 11, 22): token travels, both app names legible.
- Cover prompts clicked per host in ES and EN (Claude Code, Codex, OpenCode, Pi, Codex then Implicit then Explicit): typed text and highlighted token correct each time.
- Light and dark at 1440, 768, 390 looked at on contact sheets and on selected full-size captures.
- Checks: `format:check`, `lint:check`, `docs:check` exit 0 (docs:check prints 12 warnings for the adopted app's `bun run build|lint|types` shown in frames).

## Untested environments
Real Safari and Firefox, a physical phone, screen readers. Chromium only (Playwright), motion enabled for hops and reduced motion for captures.
