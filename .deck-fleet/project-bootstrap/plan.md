# Plan: project-bootstrap deck (rebuild)

Started 2026-12-17. Kind: rebuild on the pilot player (test-automation pilot). 36 slides, 4 phases, checkpoint of 3 questions per phase.

## Cover (standard 2.1)
- `disable-model-invocation` is not set in the SKILL.md frontmatter, so Implicit is enabled.
- Explicit, keyed by host: Claude Code `/project-bootstrap scaffold the backend and frontend`, Codex `$project-bootstrap ...`, OpenCode `/project-bootstrap ...`, Pi `/skill:project-bootstrap ...`.
- Implicit sentence (same on every host): "Set up the backend and the frontend for the new project, the PRD and SRS are done". The via line names `/project-adoption` as a verified neighbour (it hands its types add-on to this skill).

## Entry routes and next skills
- Direct only: the person asks. Upstream artifacts (not callers): `/project-foundation` (PRD, SRS), `/design-system` (DESIGN.md).
- Early exits: existing app (guard exit 2) refuses the base and routes to `/project-adoption`; add-ons still run reading `stack:`.
- Next: `/product-management`, `/sprint-development`, `/unit-testing`, `/testability-guide`.

## Phases, tools, carried objects
| # | Phase | Tools | Carried objects |
|---|---|---|---|
| 0 | Entrada (guard, resume, plan) | Terminal, Chat, VS Code | exit 0, existing-app, stack vars, plan.md |
| 1 | Backend | Terminal, Chat, Supabase (DB MCP), VS Code | project ref, stack skills, migration, RLS, clients, supabase.ts, backend-setup |
| 2 | Frontend | Terminal, VS Code, Chat, Browser | DESIGN.md, design plan, tailwind 3, demo pages |
| 3 | Piezas y cierre (add-ons, verify, hand-off) | Browser, VS Code, Terminal, Chat | openapi.json, route.ts, bearer, urls.ts, build ok, archive, infra ready |

Slides: 3 opening (cover, invocation, folder), then per phase map + tool slides + checkpoint.
P0: guard, refusal route, prerequisites, plan file, approval (5). P1: tools and project ref, stack skills, migrations, tables+RLS+seed, clients and config, types and build, docs (7). P2: pre-flight, tokens, decisions, dependencies, demo pages, validation (6). P3: OpenAPI+Scalar, routes, bearer, URLs and types, verification, archive, hand-off (7).

## Coverage (production topic -> phase -> Detail topic)
| Production band | Phase | Detail topic |
|---|---|---|
| Hero + pipeline + closing idea | 0 | Portada |
| 01 Cuando usarla | 0 | Cuándo usarla |
| 01b Guard greenfield | 0 | Guard greenfield |
| 02 Mapa | 0 | El mapa |
| 10 Invocar | 0 | Invocarla |
| 03 Qué lee | 0 | Qué lee |
| 04 Fases 0 y 0.5 | 0 | Sesión y plan |
| 05 Backend | 1 | Backend |
| 06 Frontend (+06b Baseline) | 2 | Frontend, Baseline |
| 07 Incrementales | 3 | Piezas incrementales |
| 08 Verificar | 3 | Verificar y archivar |
| 09 Rieles | 3 | Lo que nunca hace |
| 11 Handoffs | 3 | A quién le pasa la posta |

Known conflict to fix: production section 10 says OpenCode and Codex name the skill in prose; the standard (2.1) and the hosts use `/project-bootstrap` (OpenCode) and `$project-bootstrap` (Codex).
