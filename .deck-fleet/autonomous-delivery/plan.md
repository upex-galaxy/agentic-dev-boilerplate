# Plan: autonomous-delivery deck (rebuild on the pilot player)

Kind: rebuild. Source of truth: `.agents/skills/autonomous-delivery/SKILL.md` (723 lines) and its four references. Production deck (`packages/decks/autonomous-delivery/how-it-works.{es,en}.html`, a scroll page of 12 sections) is the text reference for the Detalle/Details topics.

## Phases (4, same map as the pilots)

| # | ES label | EN label | Skill phases covered | Tools touched | Carried object |
| --- | --- | --- | --- | --- | --- |
| 0 | Disparar | Trigger | Phase 0: mode, config gate, worktree, lock | Chat (routine prompt), VS Code (project.yaml, lock.json), Terminal (worktree) | `story`, `project.yaml`, `run-story-a41`, `lock.json` |
| 1 | Auditar y elegir | Audit and select | Phases 1 and 2 | Terminal (git, gh), Jira (tracker hint, readiness, scope), VS Code (claim file, run report) | `DEMO-31`, `DEMO-45`, `DEMO-52` |
| 2 | Ejecutar | Execute | Phase 3 | Chat (dispatch, migration gate), VS Code (handoff, escalation log), Terminal (clean stop, brakes) | `DEMO-53`, `handoff.md`, `run/story-a41` |
| 3 | Cerrar | Close | Phase 4 and hand-offs | Jira (close-out), Terminal (rescue, lock, worktree), VS Code (run-report.md), Chat (next skills) | `DEMO-53`, `run-report.md` |

Slides: 3 opening + 4 maps + 21 tool scenes + 4 checkpoints = 32. Three questions per checkpoint.

## Cover (standard 2.1)

- `disable-model-invocation` is not set in the frontmatter, so Implicit is enabled.
- Explicit, keyed by host: Claude Code `/autonomous-delivery story`, Codex `$autonomous-delivery story`, OpenCode `/autonomous-delivery story`, Pi `/skill:autonomous-delivery story`.
- Implicit (same on every host): "Pick up the next unblocked ticket from the backlog yourself and deliver it, without waiting for anyone" (matches the description: "pick up the next unblocked ticket yourself"). Caller line: a scheduled routine fires it, and `/agent-orchestration` can register the run as a routine (SKILL.md, Hand-offs).

## Entry routes and next skills

- Entry: a scheduler, cron, routine or timed wake-up with a mode argument (the whole trigger surface); `/agent-orchestration` registers the run as a routine. Not an entry: a person with a named ticket goes to `/sprint-development`.
- Next: `/sprint-development` (story and bug), `/product-management` (discovery), `/git-flow-master`, `/project-context dev-roadmap`, `/agent-orchestration` (only when its gate passes).

## Scenes (slide index, kind, frames, Detail topic)

| # | Scene | Kind | Frames | Topic |
| --- | --- | --- | --- | --- |
| 4 | Modo | chat | with mode, no mode, disabled | 4 |
| 5 | Configuración | edit | modes, caps, null integration | 3 |
| 6 | Worktree | term | primary root, add, provision, base check | 5 |
| 7 | Lock | edit | take, live lock, stale lock | 5 |
| 10 | Fuentes | term | open PRs, unmerged branches, protection endpoints | 6 |
| 11 | Ascendencia | term | fetch, ancestor yes, ancestor no | 6 |
| 12 | Tracker | jira | status, merge commit, verdict | 6 |
| 13 | Preparado | jira | status, refinement trail, decision | 7 |
| 14 | Alcance | jira | no mockup, two migrations, AI Effort High note | 7 |
| 15 | Reclamo | edit | claim, contested, empty run | 7 |
| 18 | Despacho | chat | story, bug, discovery | 8 |
| 19 | Migración | chat | confirm additive, autonomous additive, destructive | 8 |
| 20 | Handoff | edit | as you go, budget at 20% | 9 |
| 21 | Parada limpia | term | push, rescue, resume state | 9 |
| 22 | Frenos | term | checks, attest, verify --merge, merge | 8 |
| 23 | Escalación | edit | irreversible, product | 10 |
| 26 | Cierre | jira | transition, assignee, DTU | 11 |
| 27 | Rescate | term | rescue, release lock | 11 |
| 28 | Reporte | edit | outcome, selection, not verified | 11 |
| 29 | Worktree propio | term | archive, remove | 11 |
| 30 | Siguientes skills | chat | five hand-offs | 14 |

## Coverage table (production topic -> phase -> Detail topic)

| Production section | Phase | Detail topic id |
| --- | --- | --- |
| Hero (idea, audience, pipeline) | 0 | doc1 La idea, doc2 Mapa de fases |
| 01 Cuando (routing table, preconditions) | 0 | doc3 |
| 02 Modos (modes, caps, switch) | 0 | doc4 |
| 03 Fase 0 (worktree, lock, identity, resume) | 0 | doc5 |
| 04 Auditoria | 1 | doc6 |
| 05 Seleccion | 1 | doc7 |
| 06 Ejecucion (dispatch, isolation, migration gate, brakes) | 2 | doc8 |
| 07 Contexto (budget contract) | 2 | doc9 |
| 08 Autonomia (decision order, escalation) | 2 | doc10 |
| 09 Cierre | 3 | doc11 |
| 10 Reglas (hazards, anti-patterns) | 3 | doc12 |
| 11 Invocar (hosts) | 3 | doc13 |
| 12 Handoffs | 3 | doc14 |
| Footer (idea de fondo) | 3 | doc15 |

Production text is converted section by section with a script (`ref-*` markup of the pilots), not retyped. Known production corrections go to `feedback.md` (host invocation forms, Pi line).
