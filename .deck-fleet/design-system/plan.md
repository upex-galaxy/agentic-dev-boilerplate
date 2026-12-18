# Plan: `/design-system` deck (new deck, second wave)

Source: `.agents/skills/design-system/` (SKILL.md, 8 references, `assets/design-md-spec-summary.md`, `scripts/match-brand.ts`, `evals/evals.json`). No production `how-it-works` deck exists (the older `flujo-mockups` pair is a different deck and stays untouched). Output: `packages/decks/design-system/how-it-works.{es,en}.html`, built from one ES/EN data file on the `test-automation` pilot player.

## Phases (4)

| # | Phase ID | Label ES / EN | Tools touched | Carried object |
|---|---|---|---|---|
| 0 | `choose` | Elegir / Choose | Dev · Chat, Terminal | `plan.md` |
| 1 | `generate` | Generar / Generate | VS Code (context files), Terminal (`getdesign`, `match-brand.ts`), Dev · Chat (candidates, external tools) | `linear-app` |
| 2 | `validate` | Validar / Validate | Terminal (`@google/design.md lint`), VS Code (`DESIGN.md`), Dev · Chat | `DESIGN.md` |
| 3 | `screens` | Pantallas / Screens | Dev · Chat (opt-in, method), VS Code (`BRIEF.md`, `master-design-plan.md`) | `BRIEF.md` |

Slides (28): 3 opening, then per phase a map, the tool scenes and a checkpoint of three questions (phase indices 3, 8, 16, 21).

## Cover (§2.1)

- `SKILL.md` frontmatter has no `disable-model-invocation`, so Implicit stays enabled.
- Explicit: `/design-system tokens` (Claude Code, OpenCode), `$design-system tokens` (Codex), `/skill:design-system tokens` (Pi). Keyed by host name.
- Implicit: a sentence that matches the `description` ("define the design system ... DESIGN.md"), one verified caller named: `/project-foundation` (Phase 2.5, hands off to `/design-system`).

## Entry routes and next skills

- Direct: a person asks to define or rebrand the design system, extract it from code, or design one story's screen.
- By hand-off: `/project-foundation` Phase 2.5 (between PRD and SRS); `/sprint-development` missing-row gate (screen mode). `/project-adoption` and `/agentic-dev-onboard` only recommend `extract` (not callers). `/project-bootstrap` B5 stops and routes here when `DESIGN.md` is missing.
- Upstream artifacts (not callers): `.context/business/business-model.md`, `.context/PRD/personas.md`, `.context/PRD/executive-summary.md`.
- Next: `/project-foundation` (Phase 3 SRS), `/project-bootstrap` frontend-setup (tokens mode only), `/sprint-development` (reads `DESIGN.md` and `master-design-plan.md`). `/autonomous-delivery` never starts the screen phase. After `extract`, never `/project-bootstrap` frontend-setup.

## Coverage table (source topic -> phase -> Detail topic)

| Source topic | Phase | Detail topic (id) |
|---|---|---|
| Outputs, 8 sections, opt-in artifacts, invocation | 0 | `doc1` Portada y salidas |
| Mode routing, five paths, how to choose | 0 | `doc2` Modos y caminos |
| Phase 0 resume, Phase 1 plan.md, checkpoints | 0 | `doc3` Retomar y planificar |
| Composable skills, subagent dispatch, session footer | 0 | `doc4` Skills y subagentes |
| With nobody at the keyboard (gate table) | 0 | `doc5` Sin nadie al teclado |
| Path B steps 1 to 5 (preflight, context, Q&A, catalog, matcher, confirmation) | 1 | `doc6` Camino B |
| Path B download, overwrite handling | 1 | `doc7` Descargar y proteger |
| Extract mode (locate, read tokens, assemble) | 1 | `doc8` Modo extract |
| Paths A, C, D, E | 1 | `doc9` Caminos A, C, D y E |
| Spec summary, token types, discipline | 2 | `doc10` Formato DESIGN.md |
| Lint rules, export targets | 2 | `doc11` Lint y exportación |
| Verification list, report shape, archive | 2 | `doc12` Verificar y cerrar |
| Hand-offs | 2 | `doc13` Entregas |
| Troubleshooting (Path B, extract) | 2 | `doc14` Problemas frecuentes |
| Screen phase, just in time, ADR exception | 3 | `doc15` Pantallas: cuándo |
| Four methods, D7 | 3 | `doc16` Cuatro métodos |
| Screen procedure, master-design-plan sections | 3 | `doc17` Procedimiento y plan maestro |
| BRIEF.md (principle, modes, template, drop zone) | 3 | `doc18` El brief |
| Open Design MCP autonomous flow, gotchas | 3 | `doc19` Flujo MCP |
| Anti-patterns D1 to D9, S1 to S5 | 3 | `doc20` Reglas D y S |

## Risks

- `SKILL.md` "Mode routing" and the skills registry say OpenCode and Codex take the mode "in prose"; the standard (§2.1) says `/` and `$`. The deck follows the standard; recorded in `feedback.md` as CONFLICT.
