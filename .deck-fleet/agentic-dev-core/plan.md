# Plan: agentic-dev-core deck (new, second wave)

Skill kind: passive doctrine host (`metadata.kind: core`). It creates no file and runs no command. Workflow skills cite its `references/*.md` through a `## Dependencies` block and load them on demand. `disable-model-invocation` is not set, so Explicit and Implicit both work.

## Cover prompts (§2.1)
- Explicit: `/agentic-dev-core docs-follow-through` (Claude Code, OpenCode), `$agentic-dev-core docs-follow-through` (Codex), `/skill:agentic-dev-core docs-follow-through` (Pi). Fictional argument, keyed by host name.
- Implicit: "Cambié el nombre de un script de package.json, qué docs tengo que actualizar antes de mergear?" Matches the description ("closing a change with the docs follow-through"). Line below: callers such as `sprint-development` Stage 3 reach it the same way.

## Entry routes
1. Direct request: edit `AGENTS.md` or an instruction section, add a skill, close a change with the docs follow-through, brief a subagent, decide whether to ask the person, record an ADR.
2. Workflow skills cite it: `sprint-development`, `unit-testing`, `project-foundation`, `project-bootstrap`, `product-management`, `testability-guide` (Dependencies block, SKILL.md "References cited by other skills").
Not a route: the install (`create-agentic-dev`) and `/agentic-dev-onboard` (explicitly excluded by the description).

## Folder
`agentic-dev-core/`: `SKILL.md`, `references/` (28 files, browsable), `evals/`, `evals.json`.

## Phases (4) and tools
| # | Phase | Question the phase answers | Tools (frames) | Carried object |
|---|---|---|---|---|
| 0 | Elegir | Which reference does this request need? | chat, edit (SKILL.md table, Dependencies, REGISTRY), chat (T4 question), term (install paths) | the request, `SKILL.md`, `Dependencies`, `T4` |
| 1 | Delegar | How do I brief an executor so the rules reach it? | chat (pattern), edit (7 components), term (registry), chat (report, error protocol), term (fleet) | `briefing`, `REGISTRY.md`, `report`, `worktree` |
| 2 | Decidir | Do I ask, decide or record? What may I never touch? | chat (ladder), term (secrets), edit (ADR gates), diff (GUARD), term (DB change) | `sweep`, `.env`, `ADR`, `guard`, `ledger` |
| 3 | Cerrar | Where does the sentence go and what closes the change? | edit (placement), term (instructions:check), term (docs:check), chat (drift sweep), chat (session footer) | `AGENTS.md`, `router`, `docs:check`, `sweep`, `footer` |

Checkpoints: one per phase, three questions each. Last slide offers restart.

## Coverage (source -> phase -> Detail topic)
Every file under `references/` (28) plus `SKILL.md` and `evals/evals.json` gets a Detail topic (31 topics). Narrative scenes carry the decisions, Detail carries the depth.

| Source | Phase | Doc |
|---|---|---|
| SKILL.md role, install model | 0 | 1, 4 |
| SKILL.md references table | 0 | 2 |
| SKILL.md Dependencies, composable skills; skill-composition-strategy.md | 0 | 3 |
| evals/evals.json | 0 | 5 |
| briefing-template.md | 1 | 6 |
| dispatch-patterns.md | 1 | 7 |
| orchestration-doctrine.md | 1 | 8 |
| skill-resolver.md | 1 | 9 |
| model-routing.md | 1 | 10 |
| fleet-launch-seam.md | 1 | 11 |
| fleet-provisioning.md, fleet-project-profile.md | 1 | 12 |
| topic-key-conventions.md | 1 | 13 |
| decision-protocol.md | 2 | 14 |
| decision-elicitation-doctrine.md | 2 | 15 |
| secret-hygiene.md | 2 | 16 |
| adr-doctrine.md | 2 | 17 |
| db-change-doctrine.md | 2 | 18 |
| guard-architecture.md | 2 | 19 |
| typescript-patterns.md | 2 | 20 |
| behavioral-layer.md | 2 | 21 |
| mcp-capabilities.md | 2 | 22 |
| instructions-doctrine.md | 3 | 23 |
| skill-scaffold.md | 3 | 24 |
| volatile-facts.md | 3 | 25 |
| docs-follow-through.md | 3 | 26 |
| session-footer-contract.md | 3 | 27 |
| artifact-lifecycle.md | 3 | 28 |
| session-management.md | 3 | 29 |
| acli-integration.md | 3 | 30 |
| business-context-maps.md | 3 | 31 |

## Build
One data file (ES and EN side by side) feeds a generator that copies the pilot player, so parity is by construction. Detail topics are written from the sources, one fragment file per phase.
