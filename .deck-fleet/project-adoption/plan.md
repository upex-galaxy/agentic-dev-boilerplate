# Plan: project-adoption deck (rebuild on the presentation standard)

Skill: `/project-adoption` (`.agents/skills/project-adoption/`), modes `adopt` (default) and `check`. `disable-model-invocation` is not set, so the Implicit state is enabled.

## Phases (4, same map as the pilots)

| # | ID / label | Skill phases | Tools touched | Carried object |
|---|---|---|---|---|
| 0 | Leer · "Puerta y análisis" | 0, 1 (sealed) | chat, terminal (`bun run agents:setup --stack --dry-run --non-interactive`, `git status --porcelain`), editor (`installer.lock.json`, `package.json`), Jira (tracker probe) | `adopted: true` |
| 1 | Planear · "Plan y aprobación" | 2 | editor (`project-adoption-plan.md`), terminal (seal check), chat (approval) | `PENDING` plan |
| 2 | Escribir · "Solo superficies agénticas" | 3 to 7 | terminal (`agents:setup --stack`), editor (`project.yaml` splice, `agent-project.md`), Jira (catalog sync), diff | `stack:` block |
| 3 | Cerrar · "La app sale como entró" | 8, 9 | terminal (fail-fast gate, baseline compare), editor (plan `COMPLETED`), chat (hand-offs) | exit codes |

## Cover (section 2.1)

- Explicit: `/project-adoption adopt` (Claude Code, OpenCode), `$project-adoption adopt` (Codex), `/skill:project-adoption adopt` (Pi). Prompts keyed by host name.
- Implicit: "Ya corrí el --adopt en mi app Next.js y la commiteé; adopta la app para que el agente conozca su stack real" (matches the description: "Adopts an existing app ... after the `--adopt` install"). Via line names `/project-bootstrap`, whose brownfield guard routes an existing app here.

## Entry routes (slide 2) and next skills

- Direct: the person after the updater's `--adopt` run (the updater prints the next step) or asking for a drift check (`check`).
- Verified callers/redirects: `/project-bootstrap` brownfield guard (exit 2 `existing-app` routes to `/project-adoption`), `/sprint-development` prerequisites name the chain `--adopt` then `/project-adoption`.
- Upstream artifact (not a caller): `.template/installer.lock.json` with `adopted: true`.
- Next: `/project-context refresh-all` (fresh session), `/project-foundation` Discovery-only, `/git-flow-master` Strategy Setup, `/design-system extract`, `/testability-guide`, `/project-bootstrap` add-on `supabase-types-setup`, `/git-flow-master` (commit).

## Coverage table (production topic → deck phase → Detail topic)

| Production topic (ES/EN band) | Phase | Detail topic |
|---|---|---|
| Hero + 4-node pipe | 0 | Resumen · de instalar a comparar |
| 01 Cuándo usarla (use / not use) | 0 | Cuándo usarla |
| 02 Dos capas (updater vs skill, commands, v1 callout) | 0 | Dos capas |
| 04 Fase 0, Fase 1, trio, gotchas | 0 | Fases 0 y 1 · sellado |
| 04b Fase 1.7 modernization list | 0 | Lista de modernización |
| 03 Mapa (lanes, modes table) | 1 | Mapa y modos |
| 04 Fase 2 plan + gate | 1 | Fase 2 · el plan |
| 05 Escritura Fases 3, 4, 5, 6 y 7 | 2 | one topic per group |
| 07 Rieles (refusal and allow lists, owed prerequisites) | 2 | Rechazos y permisos |
| 06 Verificar (gate order, changed script, signals) | 3 | Verificar |
| 09 Hand-offs | 3 | Hand-offs |
| 08 Invocar en cada terminal | 0 | Invocar (corrected, see feedback CONFLICT) |

## Known conflicts to record

- Production and `SKILL.md` say OpenCode and Codex "load project-adoption" by name in prose; section 2.1 gives `/project-adoption` (OpenCode) and `$project-adoption` (Codex). The Invocar topic is corrected.
