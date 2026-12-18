# Plan: agentic-dev-onboard deck (new deck, second wave)

Skill: `.agents/skills/agentic-dev-onboard/` (SKILL.md 329 lines, `evals/evals.json` with 11 cases, no `references/`, no `scripts/`). `disable-model-invocation` is not set, so the cover's Implicit state is enabled. No skill invokes it (grep over `.agents/`): it is a door for people, and `/project-adoption` leaves the person at the same point. It executes nothing; the downstream skill does the work.

## Phases (4)

| # | Phase | Tools | Carried objects | Decision |
|---|---|---|---|---|
| 0 | Orientar | Dev · Chat, VS Code (`installer.lock.json`, `project.yaml`), Terminal (`bootstrap:guard`) | `adopted`, `stack`, `Remix` | new project vs adopted app; stack outside `V1_SUPPORTED` stops |
| 1 | Preparar | Terminal (`bun setup`, `setup:doctor`, `vars:check`, worktree), VS Code (`.env.example`, `project.yaml`), Dev · Chat (RTK offer), MCP list | `bun setup`, `claves`, `MCP` | RTK only on request; a missing secret stops, never improvised |
| 2 | Recorrer | Jira, Dev · Chat (five stages, design flow), VS Code (policy), Browser (docs hub), Terminal (`REGISTRY.md`), Skills list | `DEMO-42`, `política`, `brief`, `hub` | UI design is commissioned, never hand-drawn; `/teach` is manual |
| 3 | Entregar | VS Code (`AGENTS.md` router), Dev · Chat (new route, adopted route, next skill), Checklist | `AGENTS.md`, `nuevo`, `adopción`, `DEMO-42` | next skill by route; the tour ends when the person knows which one |

## Cover
- Explicit: `/agentic-dev-onboard` (Claude Code, OpenCode), `$agentic-dev-onboard` (Codex), `/skill:agentic-dev-onboard` (Pi). No arguments.
- Implicit: "Soy nuevo en el equipo, me explicas cómo funciona este repo y por dónde empiezo?" (from the evals). The via line says that no other skill calls it.

## Entry routes
Direct request from a newcomer; an app just adopted whose next step is unclear. Next skills: `/sprint-development`, `/project-foundation`, `/design-system`, `/project-bootstrap`, `/project-adoption`, `/project-context`, `/git-flow-master`, `/testability-guide`, `/unit-testing`, `/product-management`.

## Slides (34) and coverage (SKILL.md section -> phase -> Detail topic)

| Source section | Phase | Detail topic |
|---|---|---|
| Welcome (two paths, adoption hand-off, docs hub, `/teach`) | 0 | Rutas de entrada |
| Stack table, `V1_SUPPORTED` | 0 | Stack |
| What this skill does not do, compact rules | 0, 3 | Lo que no hace |
| evals.json (11 cases) | 0 | Evals |
| First-time setup, `.env` loader, worktree | 1 | Instalación y agente |
| Critical env vars | 1 | Variables críticas |
| MCPs available, decision rule | 1 | MCP |
| RTK prompt | 1 | RTK (prompt completo) |
| Engram | 1 | Memoria con Engram |
| Primary workflow (states, five stages) | 2 | Flujo de /sprint-development |
| Screen design flow | 2 | Flujo de pantallas |
| Skills and their decks | 2 | Skills y decks |
| Community skills at user level (16 rows) | 2 | Skills de nivel usuario |
| Composable Skills, nobody at the keyboard | 2 | Sin nadie al teclado |
| Where to learn more | 3 | Dónde seguir leyendo |
| Next steps checklist | 3 | Lista de pasos |

Build: both files are generated from one Python data file over the approved `test-automation` pilot (lessons 38, 19, 31, 30, 24). Tree has 4 rows (no `references/`), so the files dialog is removed.
