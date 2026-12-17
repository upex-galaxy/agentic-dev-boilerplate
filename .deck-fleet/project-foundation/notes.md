# Notes: project-foundation deck

## Files changed
- `packages/decks/project-foundation/how-it-works.es.html`
- `packages/decks/project-foundation/how-it-works.en.html`
- `.deck-fleet/project-foundation/*` (log, plan, notes, feedback, delivery, grids)

## Structure
27 slides, 4 phases (Constitution, PRD, SRS, Discovery), 4 checkpoints of 3 questions, tools: Terminal, Dev · Chat, VS Code. Every adjacent tool change prints "From cargo To" in `hop.cjs`. Cover has the Explicit / Implicit toggle (Implicit enabled: no `disable-model-invocation`), prompts keyed by host (Codex `$`, Pi `/skill:`).

## Coverage
Every production section became a Detail topic (15 topics, text copied by script from the production page): hero, when to use, existing app, map, inputs, phase 0 and plan, Constitution, PRD, design, SRS + ADRs, Discovery, verify and archive, safety rails, invoking, hand-offs plus the closing idea. `cover.cjs` reports 2 missing lines per language: the two OpenCode and Codex invocation notes that were corrected on purpose (see feedback.md). Numbered kickers ("05 · fase 1") lost their numbers because the page order no longer applies.

## Verification
`review.cjs`: ES/EN parity true, no errors, area 0.55 at 1440, min font 16.7 px at 1440 and 12 px at 768 and 390, no hscroll, only the known `clip station`. All logos, Explicit/Implicit, Codex then Implicit then Explicit, all four checkpoints (correct path and retry), Detail panel on every slide, no external requests. Format, lint and docs checks pass.

## Untested
Real touch devices, Safari and Firefox, forced-colors mode, screen readers. Reduced-motion was exercised only through screenshots (`shot`-style captures); motion hops were sampled with `mid.cjs` at 390.
