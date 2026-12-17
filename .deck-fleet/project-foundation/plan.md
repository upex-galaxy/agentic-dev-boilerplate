# Plan: /project-foundation deck (rebuild on the presentation standard)

Source: `.agents/skills/project-foundation/` (SKILL.md 292 lines, 13 references, `evals/evals.json`). Production deck pair: `packages/decks/project-foundation/how-it-works.{es,en}.html` (long-page "Planos" design). The player, CSS, icons, `screenFor` frames, `transfer`, map, breadcrumb, `#reader` dialog and checkpoints come from the sprint-testing pilot.

## Cover

- Huge `/project-foundation`, subtitle: the agent defines a product before code.
- `disable-model-invocation` is not set in the frontmatter, so the Implicit state is enabled.
- Explicit prompts keyed by host name: Claude Code `/project-foundation ...`, Codex `$project-foundation ...`, OpenCode `/project-foundation ...`, Pi `/skill:project-foundation ...`. Fictional argument: `PRD de Demo Market` / `PRD for Demo Market` (the highlighted token is `Demo Market`, found by `indexOf`, so every prompt highlights the same token).
- Implicit sentence (same on every host), written from the `description`: "Estoy ideando Demo Market, un marketplace nuevo, y necesito el PRD y el alcance del MVP". Line under it: the agent recognizes the request from the skill description; other skills reach it the same way, verified caller: `/project-adoption` (hands off `/project-foundation` Discovery-only after the maps) and `/agentic-dev-onboard` (names it as the next step).

## Entry routes (slide 2)

1. Direct: a person asks to ideate a product, write the PRD or SRS, map the system or document an existing app.
2. Hand-off from another skill: `/project-adoption` (adopted app, after `/project-context refresh-all`) sends the session to `/project-foundation` in Discovery-only mode. `/agentic-dev-onboard` points a brand-new product here.

## Folder tree (slide 3)

`SKILL.md`, `references/` (13 files, "Ver archivos" dialog), `evals/`, `evals.json`.

## Phases (4, same IDs in ES and EN)

| # | Phase | Output | Tools touched |
| --- | --- | --- | --- |
| 0 | Constitución / Constitution | session check, `plan.md`, `.context/business/business-model.md`, `market-context.md` | Terminal, Chat, VS Code |
| 1 | PRD | `.context/PRD/*.md`, hand-off to `/design-system` (Phase 2.5) → `DESIGN.md` | VS Code, Chat |
| 2 | SRS | `.context/SRS/*.md`, `.context/ADR/ADR-NNNN-*.md`, ADR index | VS Code |
| 3 | Discovery | four `/project-context` modes, dev guide, master plan, glossary, verify, archive, hand-offs | Chat, Terminal, VS Code |

Side route: existing app (`installer.lock.json` has `adopted: true`) runs Discovery-only; slide "App existente" sits in phase 0 where the plan records `discovery-only`, and the PRD/SRS maps say they do not run.

## Slides (27)

| # | Kind | Title | Phase | Tool |
| --- | --- | --- | --- | --- |
| 0 | open | La skill | | |
| 1 | open | Invocación | | |
| 2 | open | Archivos | | |
| 3 | map | Mapa · Constitución | 0 | |
| 4 | term | Sesión previa | 0 | Terminal |
| 5 | chat | Retomar o reiniciar | 0 | Chat |
| 6 | chat | App existente | 0 | Chat |
| 7 | edit | Plan | 0 | VS Code |
| 8 | chat | Entrevista | 0 | Chat |
| 9 | edit | Constitución | 0 | VS Code |
| 10 | quiz | Repaso · Constitución | 0 | |
| 11 | map | Mapa · PRD | 1 | |
| 12 | edit | Piezas del PRD | 1 | VS Code |
| 13 | chat | Diseño | 1 | Chat |
| 14 | quiz | Repaso · PRD | 1 | |
| 15 | map | Mapa · SRS | 2 | |
| 16 | edit | Piezas del SRS | 2 | VS Code |
| 17 | edit | ADRs | 2 | VS Code |
| 18 | quiz | Repaso · SRS | 2 | |
| 19 | map | Mapa · Discovery | 3 | |
| 20 | chat | Mapas de negocio | 3 | Chat |
| 21 | term | Mapa generado | 3 | Terminal |
| 22 | edit | Guía y plan maestro | 3 | VS Code |
| 23 | edit | Glosario | 3 | VS Code |
| 24 | term | Verificar y archivar | 3 | Terminal |
| 25 | chat | Entrega | 3 | Chat |
| 26 | quiz | Repaso · Discovery | 3 | |

## Carried objects (cargo, at most 15 characters)

progress.md, Decisión, adopted: true, plan.md, Evidencia, Constitución, Alcance MVP, DESIGN.md, Contratos API, ADR-0001, Mapa de datos, Mapa generado, Guía de dev, Glosario, Archivo, SRS + PRD.

## Detail topics (15, text copied from the production deck, converted from the page sections by script)

| Production section | Phase | Detail topic |
| --- | --- | --- |
| hero (lede, chips, five-node pipe) | 0 | 1 Portada |
| 01 Cuándo usarla (plane use / do not use, callout) | 0 | 2 Cuándo usarla |
| 02 El mapa | 0 | 3 El mapa |
| 03 Qué lee | 0 | 4 Entradas |
| 04 Fase 0 y plan | 0 | 5 Fase 0 y plan |
| 05 Constitución | 0 | 6 Constitución |
| 06 PRD | 1 | 7 PRD |
| 07 Diseño (2.5) | 1 | 8 Diseño |
| 08 SRS + ADRs | 2 | 9 SRS + ADRs |
| 09 Discovery | 3 | 10 Discovery |
| 01·b App existente: solo Discovery | 3 | 11 App existente |
| 10 Verificar y archivar | 3 | 12 Verificar y archivar |
| 11 Rieles de seguridad | 3 | 13 Rieles |
| 12 Invocar en cada terminal | 3 | 14 Invocarla |
| 13 Handoffs + closing idea | 3 | 15 A quién le pasa la posta |

Each slide's `doc` points at the topic of its step; the phase ID selects the topic list.

## Known production text to correct (record in feedback.md)

- Section 12 says OpenCode and Codex "name the skill in prose" with no slash; standard §2.1 says OpenCode `/project-foundation`, Codex `$project-foundation`. Corrected, with the reason listed.
