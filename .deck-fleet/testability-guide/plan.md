# Plan: testability-guide deck

Kind: rebuild on the pilot player. Source: `.agents/skills/testability-guide/` (SKILL.md, 12 references, 6 publishers, evals). No `disable-model-invocation`, so the Implicit state is enabled.

## Cover (§2.1)
- Explicit: `/testability-guide <args>` (Claude Code, OpenCode), `$testability-guide` (Codex), `/skill:testability-guide` (Pi). Fictional argument: `en español, Epic de Jira` / `Spanish copy, Jira Epic`.
- Implicit: "Necesito una página en la app que explique cómo probarla, con las credenciales en un Epic de Jira" (matches the description: builds the in-app `/qa` page and a credentials artifact). Verified callers: `/project-bootstrap` lists it as the optional follow-up, `/project-adoption` and `/agentic-dev-onboard` point to it.

## Entry routes
Direct request; a re-run after stack drift; `/project-bootstrap` (optional, once infrastructure is live); `/project-adoption` plan table; `/agentic-dev-onboard` tour. Upstream artifacts: `.agents/project.yaml` `stack:`, `.mcp.json`, the existing `/qa` snapshot, `.env.example`.

## Phases (4)
| # | Phase | Skill phases | Tools touched | Carried objects |
|---|---|---|---|---|
| 0 | Detectar | 0, 1, 2 | chat, editor (`.session`), terminal, editor (snapshot) | `stack:`, snapshot, `testability:` flag |
| 1 | Decidir y generar | 0.5, 3, 4 | chat, editor (plan, `page.tsx`), browser (build stamp) | Q1 to Q5 answers, `qaConfig` |
| 2 | Credenciales y auditoría | 5, 6, 7 | editor (body), terminal (audit), Jira, chat (other destinations), terminal (MCP 401/403) | credentials body, `<see secrets store>` |
| 3 | Verificar y entregar | 8, 9 + hand-offs | terminal, browser (smoke), diff, GitHub, chat | page, Epic URL, branch |

Side routes shown: no-op on identical stack, surgical patch, fresh scaffold; superuser credential stops the run; MCP 401/403 stops; manual paste is a deliberate Q1 choice, not an error handler; routine paths (nobody at the keyboard).

## Detail topics (production section to phase to topic)
P0: Cuándo usarla, Dos artefactos, El mapa, Reanudar, Discovery, Idempotencia, Invocarla (rewritten to match §2.1). P1: Decisiones, La página, Build stamp. P2: Credenciales, Auditoría de seguridad, Lo que nunca hace. P3: Verificar y PR, Archivos dueños, A quién le pasa la posta (with the footer idea).
All 17 production sections plus the hero pipeline are covered; the coverage table is in `notes.md`.

## Checkpoints
3 questions each, one per phase, answers keyed to SKILL.md rules T1 to T8.
