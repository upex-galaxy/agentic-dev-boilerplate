# Notes: testability-guide deck

## Files changed
- `packages/decks/testability-guide/how-it-works.es.html`, `how-it-works.en.html` (rebuilt on the pilot player, 32 slides, 4 phases, 4 checkpoints of 3 questions).
- `.deck-fleet/testability-guide/` (plan, log, grids, build scripts `build/gen.cjs` + `build/content.cjs`).

## Coverage (production section to phase to Detail topic)
| Production section | Phase | Detail topic |
| --- | --- | --- |
| hero | 0 | Portada / Overview |
| cuando | 0 | Cuándo usarla |
| pareja | 0 | Dos artefactos |
| mapa | 0 | El mapa de fases |
| reanudar | 0 | Reanudar y snapshot |
| discovery | 0 | Discovery |
| snapshot | 0 | Idempotencia |
| invocar | 0 | Cómo invocarla (host notes aligned to §2.1) |
| decisiones | 1 | Decisiones |
| pagina | 1 | La página /qa |
| build | 1 | Sello de build |
| credenciales | 2 | Credenciales |
| seguridad | 2 | Auditoría de seguridad |
| rieles | 2 | Lo que nunca hace |
| cierre | 3 | Verificar y abrir el PR |
| archivos | 3 | Archivos dueños de cada dato |
| handoffs (+ closing paragraph) | 3 | A quién le pasa la posta |

`cover.cjs` against the production ES deck: 16 sections, 17 templates, only 2 missing lines (the two OpenCode/Codex invocation notes, corrected on purpose).

## Verification
`review.cjs`: ES/EN parity true, no errors, area 0.55 at 1440, min font 16.7 (1440) and 12 (768, 390), no hscroll. Known `clip station` only, plus `clip compare` at 390 (GitHub head branch name in the PR frame) and a clipped diff line-number cell. `hop.cjs`: every tool change prints From/To with cargo. Phone mid-hop checked at slide 22 (token legible).

## Untested
Safari and Firefox; real screen readers; the Detail panel at 768 in light theme was not opened by hand; light theme grids were not saved (dark only), light was checked through review.cjs.
