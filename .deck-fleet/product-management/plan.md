# Plan: product-management deck

Source: `.agents/skills/product-management/SKILL.md` (no `disable-model-invocation`, so Implicit is enabled). Callers verified in the repo: `/autonomous-delivery` (discovery mode, its only callee), `/sprint-development` (sends the person back here when AC is empty or unclear). Upstream artifact (not a caller): `/project-foundation` leaves the PRD and SRS.

## Cover
- Explicit (keyed by host): Claude Code `/product-management refinar los criterios de DEMO-46`, Codex `$product-management ...`, OpenCode `/product-management ...`, Pi `/skill:product-management ...`.
- Implicit: "Refiná los criterios de aceptación de DEMO-46 con escenarios Gherkin y casos de borde" (matches the description: refining a story, its Gherkin AC or edge cases). Note names `/autonomous-delivery` (discovery) as verified caller.

## Phases (4, `Fase NN / 04`)
| # | Phase | Tools | Carried object |
|---|---|---|---|
| 0 | Preparar (Prepare): route, inputs, plan | chat, terminal, editor | PM request, `plan.md` |
| 1 | Crear (Create): classify, dependencies, voice, Jira, cache | Jira, editor, terminal | DEMO-46, link matrix |
| 2 | Refinar (Refine): INVEST, grilling, Gherkin, edge cases | Jira, chat, editor | DEMO-46 AC |
| 3 | Ordenar (Sequence and report): topological order, roadmap, report, archive, hand-off | board, terminal, chat | Execution Sprints |

Slides (28): 0 cover, 1 entry routes, 2 folder tree; phase 0 map(3) chat(4) terminal(5) editor(6) checkpoint(7); phase 1 map(8) jira classify(9) jira dependencies(10) editor title/voice(11) jira create(12) terminal sync(13) checkpoint(14); phase 2 map(15) jira INVEST(16) chat grilling(17) editor Gherkin(18) jira edge cases(19) checkpoint(20); phase 3 map(21) board sequencing(22) terminal roadmap(23) chat report(24) terminal archive(25) chat hand-offs(26) checkpoint(27).

Entry routes: direct request by phrase (no named modes); on assignment, `/autonomous-delivery` discovery. Early exits: workflows D to H skip session; G is read-only; level 3 creates nothing; cycle halts; missing source is a `gap`; missing tool stops.

## Coverage (production topic -> phase -> Detail topic)
| Production section | Phase | Detail topic |
|---|---|---|
| Hero | 0 | 1 Portada |
| 01 cuándo usarla | 0 | 2 |
| 02 mapa A a H | 0 | 3 |
| 04 plan antes de escribir | 0 | 4 |
| 15 invocar | 0 | 5 |
| 03 Jira primero | 1 | 6 |
| 05 flujo A | 1 | 7 |
| 06 flujo B | 1 | 8 |
| 07 flujo C | 1 | 9 |
| 11 (dependencias, first half) | 1 | 10 |
| 08 título y control previo | 1 | 11 |
| 13 historias con interfaz | 1 | 12 |
| 09 flujo D | 2 | 13 |
| 10 flujos E y F | 2 | 14 |
| 11 (flujo H, second half) | 3 | 15 |
| 12 flujo G | 3 | 16 |
| 14 rieles | 3 | 17 |
| 16 handoffs + idea de fondo | 3 | 18 |
