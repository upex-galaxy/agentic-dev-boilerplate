# Plan: github-projects deck (new deck, second wave)

Base: the approved dev-repo player from `docs/deck-vercel-cli` (already carries the Explicit / Implicit toggle, host-keyed prompts, `Dev · Chat`, phone fixes of LESSONS 1-39). Both files are generated from one data file (LESSON 38); new frames: `issue` and `board`.

## Cover (§2.1)
- `disable-model-invocation` is not set in `.agents/skills/github-projects/SKILL.md`, so Implicit stays enabled.
- Explicit: Claude Code `/github-projects`, Codex `$github-projects`, OpenCode `/github-projects`, Pi `/skill:github-projects`, same fictional argument ("mueve el issue #42 a In review").
- Implicit: "Mueve el issue #42 a In review en el tablero de GitHub"; the note names `/sprint-development` as the verified caller.

## Entry routes
Person directly; `/sprint-development` (Stage 1 pickup and milestone question, every Status move, release close-out) when `issue_tracker` is `github`. Siblings: `/acli` (Jira, never loaded together), `/git-flow-master` (branches, PRs), `/product-management` (Jira only).

## Phases (4), tools and carried objects
| # | Phase | Tools | Carried |
|---|---|---|---|
| 1 | Resolver | Terminal (project.yaml, `gh auth status`, missing scope), Chat (routes: jira, none, null project_number) | tracker, scope, github |
| 2 | Crear | Chat (milestone question), Issue page, Terminal (create, add, set Backlog, read back), Board | #42 |
| 3 | Mover | Terminal (name, item-edit, item-list), Board (card moves), Chat (limits: no PRs on the board, blocked is a label, no manual close) | In review, PR #58 |
| 4 | Release | Terminal (bootstrap --check, --rename dry run and apply; releases sync; close-out), Chat (report) | --check, v0.2.0 |

Checkpoints: 3 questions after each phase. Next skills: `/sprint-development` (reads Status and blockers), `/git-flow-master` (branch, PR, `Closes #N` footer).

## Coverage table (source → phase → Detalle topic)
| Source | Phase | Topic |
|---|---|---|
| SKILL.md overview, When to use | 1 | Visión general |
| SKILL.md `compact_rules` | 1 | Reglas compactas |
| SKILL.md Step 1 and Step 2 | 1 | Resolver el tracker |
| references/scopes-and-auth.md | 1 | Alcance y autenticación |
| references/issues-and-labels.md (create) | 2 | Crear un issue |
| references/issues-and-labels.md (types, labels, dependencies) | 2 | Tipos, etiquetas y dependencias |
| references/issues-and-labels.md (refine, closing) | 2 | Refinar y cerrar |
| references/releases.md (where milestones are asked) | 2 | La pregunta del hito |
| references/projects-v2.md (options, items) | 3 | El proyecto y sus opciones |
| SKILL.md Step 3, projects-v2.md (move) | 3 | Mover una tarjeta |
| projects-v2.md (which status when, views, ids) | 3 | Qué estado y cuándo |
| references/automation-gaps.md | 3 | Lo que GitHub no hace solo |
| references/bootstrap.md | 4 | Bootstrap del proyecto |
| references/releases.md (file, sync directions) | 4 | El archivo de release |
| references/releases.md (commands) | 4 | Comandos de sincronización |
| references/releases.md (close-out, merge method) | 4 | Cierre de release |
| SKILL.md Composable with, evals/evals.json | 4 | Skills compañeras y evals |
