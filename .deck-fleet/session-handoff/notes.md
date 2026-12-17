# Notes: session-handoff deck

## Files changed
- `packages/decks/session-handoff/how-it-works.es.html`
- `packages/decks/session-handoff/how-it-works.en.html`
- `.deck-fleet/session-handoff/` (log, plan, notes, feedback, delivery, six contact sheets)

## Build
29 slides, 4 phases (Preparar/Prepare, Capturar/Capture, Verificar/Verify, Lanzar/Launch), 12 drill-down tool scenes, 4 checkpoints of 3 questions. Tools: Dev · Chat, Terminal, VS Code, GitHub. Player, CSS and logos come from the updated test-automation pilot (kit commit d774116, lessons 18 to 29 applied). Both languages are generated from one data file, so slide order, phase ids, reveal counts, routes and correct answers match by construction (`review.cjs` parity true, 29/29).

## Coverage (production topic -> phase -> Detail topic)
| Production topic | Phase | Detail topic | Text status |
|---|---|---|---|
| Hero, pipeline, idea de fondo | 0 | Portada / Cover | as is |
| 01 Qué no es | 0 | Qué no es / What it is not | as is |
| 02 Cuándo (incl. auto-trigger verdict) | 0 | Cuándo escribir uno / When to write one | as is |
| 05 Ubicación | 0 | Ubicación y nombre / Location and name | as is |
| 08 Invocar | 0 | Invocación / Invocation | OpenCode and Codex cards corrected (CONFLICT) |
| 03 Contrato | 1 | Contrato de captura / Capture contract | as is |
| 07 Reglas duras | 1 | Reglas duras / Hard rules | as is |
| 04 Frescura | 2 | Frescura y §7 / Freshness and §7 | as is |
| 06 Sucesor | 3 | Lanzar al sucesor / Launching the successor | first prompt and last-acts callout corrected (CONFLICT) |
| 09 Con quién trabaja | 3 | Con quién trabaja / What it works with | as is |

A normalized word diff of every production section against its Detail topic shows only markup and spacing differences, plus the corrections above.

## Verified
`review.cjs`: parity true, no errors, area 0.55 at 1440, 0.36 at 768, 0.40 at 390, min font 16.7 / 12 / 12, no `hscroll`, only the known `clip station`. `hop.cjs`: every tool change prints "From cargo To" (chat to terminal, terminal to VS Code, terminal to GitHub, GitHub to VS Code, VS Code to terminal, terminal to chat). Phone hops captured with `mid.cjs` for slides 6, 10, 17, 19, 23, 24, 26, 27: tokens are whole, no ellipsis. Cover checked on all four logos in Explicit, Codex in Implicit and back, ES and EN. Detail panel opened at 1440 and 390 in both languages. Light and dark checked at 1440; phone and tablet checked in dark.
Repository checks: `bun run format:check` pass, `bun run lint:check` pass, `bun run docs:check` pass.

## Untested
Safari and Firefox, real touch devices, screen readers, light theme at 768 and 390 (only dark was inspected there), print.
