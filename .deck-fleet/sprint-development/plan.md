# Plan: /sprint-development deck (rebuild)

Source: `.agents/skills/sprint-development/` (SKILL.md, 24 references, `templates/trail`, `evals`, `evidence.yaml`). No `disable-model-invocation` in the frontmatter, so the cover's Implicit state is enabled.

## Cover prompts (section 2.1)

| Host | Explicit (keyed by host name) |
|---|---|
| Claude Code | `/sprint-development DEMO-42` |
| Codex | `$sprint-development DEMO-42` |
| OpenCode | `/sprint-development DEMO-42` |
| Pi | `/skill:sprint-development DEMO-42` |

Implicit (same sentence on every host, matches the skill description): "I need to implement story DEMO-42 and get it to staging". Caller named under it: `/autonomous-delivery` (dispatches the owning skill for each unblocked ticket).

## Entry routes and neighbours

- Direct: a person names a story, bug, PR or sprint. Implicit: `/autonomous-delivery`; a fleet worker is launched as `/sprint-development <KEY> fleet worker` by the sprint conductor.
- Upstream artifacts (not callers): `/product-management` (story with refined AC), `/project-foundation` and `/project-bootstrap` (docs, scaffold), `/design-system` (screen, via the design gate).
- Next: QA workflow from Ready For QA, `/git-flow-master` (PR, merge, chained PRs), `/unit-testing` (TDD slice), `/github-projects` (github tracker), `/pr-review-lead`.

## Phases (5, one per skill stage) and tools

| # | Phase | Tools in the scenes | Carried objects |
|---|---|---|---|
| 0 | Plan (Stage 1) | Chat, Jira board, Terminal, Jira, VS Code | DEMO-42, Plan DEMO-42, Forecast, Design route |
| 1 | Implement (Stage 2) | VS Code, Terminal, Browser (dev server) | Plan step, 3 verifiers, localhost, Session DEMO-42 |
| 2 | Review (Stage 3) | GitHub, VS Code (diff, matrix), Terminal | PR 184, Findings, Matrix AC, Attest |
| 3 | Staging (Stage 4) | GitHub, Vercel, Jira, Terminal | Merge a1b2c3d, a1b2c3d, Ready For QA |
| 4 | Production (Stage 5, optional) | Vercel, VS Code, Chat | Checklist, Rollback, results.md |

Checkpoint (3 questions) at the end of each phase. Side routes: bug entry (Stage 2 first), resume (Phase 0), solo mode, fleet worker stops at an open PR, github and none trackers (trail instead of Jira), live-UI only for UI stories.

## Coverage table (production topic -> phase -> Detail topic)

| Production section | Phase | Detail topic |
|---|---|---|
| Hero, pipeline | 0 | Portada |
| 01 Cuando / when | 0 | Cuándo usarla |
| 02 Mapa / map | 0 | El mapa |
| 03 Arranque / start | 0 | Arranque |
| 04 Diseño / design gate | 0 | Diseño sin pantalla |
| 05 Plan | 0 | Plan |
| 06 Pronóstico / forecast | 0 | Pronóstico de revisión |
| 13 Modo / mode | 0 | Modo |
| 14 Flota / fleet | 0 | Flota |
| 16 Invocar / invoke (corrected, see feedback.md) | 0 | Cómo invocarlo |
| 07 Código / code | 1 | Código |
| 08 App viva / live app | 1 | App viva |
| 09 Identidad / identity | 1 | Identidad |
| 15 Rieles / rails | 1 | Lo que nunca hace |
| 10 Review | 2 | Review |
| 11 Staging | 3 | Staging |
| 12 Producción / production | 4 | Producción |
| 17 Handoffs | 4 | Handoffs |
