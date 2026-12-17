# Plan: git-flow-master deck

Kind: rebuild on the pilot player (`sprint-testing` frames and player). Both files `packages/decks/git-flow-master/how-it-works.{es,en}.html`.

## Cover (§2.1)
- Explicit: `/git-flow-master open a PR against staging for DEMO-42` (Claude Code, OpenCode), `$git-flow-master ...` (Codex), `/skill:git-flow-master ...` (Pi). Keyed by host name (LESSON 6).
- Implicit: "Commit my changes for DEMO-42 and open a pull request against staging". Via line names `/sprint-development` (verified caller: it hands PR creation and the chained-PR decision to this skill).
- `disable-model-invocation` is absent, so Implicit stays enabled.

## Entry routes (slide 2)
Person (direct request) and `/sprint-development` (Stage 3 PR, Stage 2 chain gate). `/autonomous-delivery` also routes branch, PR, merge and conflict work here (caption).

## Phases (5)
| # | Phase | Tools | Carried object |
| --- | --- | --- | --- |
| 0 | Leer | Chat, Terminal, Editor (`project.yaml`) | `feat/DEMO-42` |
| 1 | Elegir | Editor, Terminal, Chat | `git_strategy` |
| 2 | Registrar | Terminal, Editor, Terminal | `a91c2e7` |
| 3 | Entregar | GitHub, Editor, Terminal, GitHub | `PR #184` |
| 4 | Resolver y partir | Terminal, Diff, Chat, Terminal, Chat | `DEMO-42` |

Each phase ends with a 3-question checkpoint; the last one carries the combination with other skills.

## Next skills
`/sprint-development` (receives the PR URL and the chain trace), `/unit-testing`, `/product-management`, `/acli`, `/agent-orchestration` (worktrees in fleets).

## Coverage (production topic -> phase -> Detail topic)
| Production topic | Phase | Detail topic |
| --- | --- | --- |
| Hero + pipeline + closing idea | 0 | Visión general |
| §01 Cuándo usarla | 0 | Cuándo usarla |
| §02 El mapa | 0 | El mapa |
| §06 Paridad con el host | 0 | Paridad de política |
| §13 Archivos dueños | 0 | Dónde vive cada cosa |
| §14 Invocarla | 0 | Cómo invocarlo |
| §03 Estrategia | 1 | Estrategia de ramas |
| §04 Strategy Setup | 1 | Strategy Setup |
| §07 Ramas y commits | 2 | Ramas y commits |
| §05 Push | 2 | Push |
| §08 Pull request | 3 | Pull request |
| §09 Conflictos | 4 | Conflictos |
| §10 Cadena | 4 | PRs encadenados |
| §11 Worktrees | 4 | Worktrees |
| §12 Rieles | 4 | Rieles de seguridad |
| §15 Handoffs | 4 | Con quién trabaja |
