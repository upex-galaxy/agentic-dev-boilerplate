# Plan: pr-review-lead deck (rebuild)

Sources read: `.agents/skills/pr-review-lead/` (SKILL.md, three references, evals.json), the production decks `packages/decks/pr-review-lead/how-it-works.{es,en}.html` (long-scroll page, 11 sections), the standard, LESSONS 1-17 and the `test-automation` pilot (player copied, data replaced).

## Cover (standard §2.1)

- `disable-model-invocation` is not set in the SKILL.md frontmatter, so Implicit is enabled.
- Explicit prompts keyed by host: Claude Code and OpenCode `/pr-review-lead acme/shop#214`, Codex `$pr-review-lead acme/shop#214`, Pi `/skill:pr-review-lead acme/shop#214`.
- Implicit sentence (same on every host), written from the skill description ("review, audit, score or give feedback on a PR"): "Revisa como Tech Lead el PR acme/shop#214 y dame feedback con puntaje" / "Review PR acme/shop#214 as a Tech Lead and give me scored feedback".
- No skill calls it (grep of `.agents/skills/`), so the implicit note names no caller.

## Entry routes and neighbours

- Direct: a person asks to review, audit, score or give feedback on a PR of this repo or an external one (`owner/repo#N`). The PR comes from GitHub: an upstream artifact, not a caller.
- By assignment: a supervised worker (the conductor's brief answers strictness and the posting go) or a routine with nobody (brief level or Standard; draft saved unless the brief names this PR and says to post).
- Neighbours: `/sprint-development` Stage 3 (shares `review-pr.md` and the severity scale, answers to the orchestrator, never posts), `/git-flow-master` (loads before the first `gh`, owns fixes and opening PRs), harness code-review (own uncommitted diff), `humanizer` (prose pass on the draft).

## Phases (4) and tools

| # | Phase | Steps | Tools in scene | Carried object |
|---|---|---|---|---|
| 0 | Preparar / Prepare | 0, 1 | Dev · Chat, VS Code (doctrine files), Terminal (`gh api` probe, `jira:sync-issues`) | `acme/shop#214`, `DEMO-42` |
| 1 | Analizar / Analyze | 2, 3 | GitHub PR page, Agents (fan-out board), Jira (acceptance criteria), VS Code (diff, lying tests), Review (three buckets) | PR, file groups, `DEMO-42`, findings |
| 2 | Presentar / Present | 4, 5 | Dev · Chat (table, strengths, score; triage) | findings, score |
| 3 | Publicar / Publish | 6, 7 | VS Code (draft), Dev · Chat (the OK), Terminal (`gh pr comment`, read-back), Dev · Chat (what follows) | draft, comment URL |

27 slides: cover, invocation (2 reveals), folder (4 reveals), then per phase a map, the tool scenes and a three-question checkpoint (map indexes 3, 9, 17, 21).

Early exits and side routes shown where they diverge: strictness already given (no question), no person (brief decides), external repo with no doctrine (this repo's doctrine, said once), no spec (Standards axis alone), PR too large (per-file patches), partial approval of a batch (post only the approved subset).

## Coverage table (production topic → phase → Detail topic)

| Production section (ES id) | Phase | Detail topic |
|---|---|---|
| Hero, pipe, footer "La idea de fondo" | 0 | Idea general |
| §01 `cuando` | 0 | Cuándo usarla |
| §02 `mapa` | 0 | El mapa de ocho pasos |
| §03 `rigor` (table, callout, "Por qué existe el lente", two planes) | 0 | Rigor: Flexible, Standard, Strict |
| §04 `doctrina` (planes, probe code, doctrine-map table, callout) | 0 | Doctrina |
| §10 `invocar` | 0 | Invocación (corrected per §2.1) |
| §05 `leer` | 1 | Leer el PR |
| §06 `evidencia` trio | 1 | Evidencia |
| §06 checklist steps | 1 | Checklist ampliado |
| §06 three buckets table | 1 | Tres baldes |
| §07 `checkpoint` shape + code | 2 | Checkpoint |
| §07 score table | 2 | Puntaje |
| §07 triage + gate | 2 | Triage |
| §08 `postear` | 3 | Borrador y OK |
| §09 `reglas` | 3 | Reglas duras |
| §11 `handoffs` + "Para leer más" | 3 | Con quién trabaja |

Slide → Detail topic: Rigor→Rigor; repo/external/story doctrine→Doctrina; read PR and fan-out→Leer el PR; Spec axis and lying tests→Checklist; diff finding→Evidencia; buckets→Tres baldes; checkpoint→Checkpoint; triage→Triage; draft and publish→Borrador y OK; the OK→Reglas duras; what follows→Con quién trabaja.

## Build method

The player, CSS, icons, `screenFor`, `transfer`, map, breadcrumb, `#reader` and quiz come from the `test-automation` pilot (ES and EN). A build script replaces only the data (slides, phases, prompts, cover text, folder tree, Detail templates) and three small, documented generalizations of `screenFor`: board columns/names/ids/app configurable, `gh`/`rm` terminal prompt, `too_large` as a bad chip, chat window named `Dev · Chat` (LESSON 17).
