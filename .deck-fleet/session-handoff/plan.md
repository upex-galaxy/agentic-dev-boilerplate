# Plan: session-handoff deck (rebuild on the presentation standard)

Skill: `.agents/skills/session-handoff/` (no `disable-model-invocation`, so Implicit is enabled). Harnesses: claude-code, codex, opencode, pi.

## Cover (§2.1)
- Explicit: Claude Code `/session-handoff`, Codex `$session-handoff`, OpenCode `/session-handoff`, Pi `/skill:session-handoff` (no arguments; the skill takes none).
- Implicit sentence (matches the description): "El contexto está casi lleno: haz un handoff para que otra sesión siga justo donde quedamos" / "The context window is almost full: write a handoff so a fresh session can continue exactly where we stopped". Under it: recognized from the description; no other skill calls it, only a person or a coordinator brief.

## Entry routes
Person (manual trigger by design) and coordinator brief (supervised worker or routine; the brief holds the launch gate). Upstream artifacts: none. Next skills: /agent-orchestration (side), /sprint-development progress.md (pointed at), Engram/ADR/tracker (cited).

## Phases and tools
| # | Phase | Tools | Carried objects |
|---|---|---|---|
| 0 | Preparar | Dev · Chat, Terminal | story-42 (session name) |
| 1 | Capturar | Terminal, VS Code | handoff-02.md |
| 2 | Verificar | Terminal, GitHub, VS Code, Terminal | PR #205, PERISHABLE, handoff-02.md |
| 3 | Lanzar | Dev · Chat, Terminal | handoff-02.md, launch line, term_41c7 |

Slides (29): cover, invocation, folder, then per phase map + drill-downs + checkpoint (3 questions each).
Early exits: "not yet" (window fits) and the not-this-skill redirects (orchestration, story resume, durable memory) in phase 0; routine without brief stops at the printed line in phase 3.

## Coverage (production topic -> phase -> Detail topic)
| Production topic (ES/EN deck) | Phase | Detail topic |
|---|---|---|
| Hero: continuidad de sesión, pipeline, idea de fondo | 0 | Portada |
| 01 Qué no es (table, callout, composes with progress.md, not a briefing) | 0 | Qué no es |
| 02 Cuándo (write when / do not, auto-trigger verdict, gotchas, owner position) | 0 | Cuándo escribir uno |
| 05 Ubicación (path, PRIMARY_ROOT, NN, name, gitignored) | 0 | Ubicación y nombre |
| 08 Invocar (hosts, same-host successor) | 0 | Invocación |
| 03 Contrato (ten sections table, AI/you/out, gate) | 1 | Contrato de captura |
| 07 Reglas duras | 1 | Reglas duras |
| 04 Frescura (measured/predicted, §7 PERISHABLE, receipt) | 2 | Frescura y §7 |
| 06 Sucesor (lanes, launch line, gotchas, comparison, last acts) | 3 | Lanzar al sucesor |
| 09 Con quién trabaja | 3 | Con quién trabaja |
