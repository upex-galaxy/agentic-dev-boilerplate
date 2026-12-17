# Notes: git-flow-master deck

## Files changed
- `packages/decks/git-flow-master/how-it-works.es.html` (rebuilt on the pilot player)
- `packages/decks/git-flow-master/how-it-works.en.html` (rebuilt on the pilot player)
- `.deck-fleet/git-flow-master/` (plan, log, grids, notes, feedback, delivery marker). No index line changed: the deck stays listed in the docs home and the ROADMAP as the brief says.

## Shape
35 slides in both languages: cover, invocation (Person and `/sprint-development`), folder tree, then five phases (Leer, Elegir, Registrar, Entregar, Resolver), each with a map, 3 to 6 tool scenes and a 3-question checkpoint. Tools used: Chat, Terminal, VS Code (editor and diff) and GitHub (PR page). Hops: Chat to Terminal, Terminal to VS Code, VS Code to Terminal, Terminal to GitHub, GitHub to VS Code, VS Code to Chat. `hop.cjs` prints `From cargo To` for every change of app.

The pilot player is reused unchanged except for five edits: five stations on the map (`repeat(5, 1fr)` and a fifth accent), `white-space: nowrap` on `.titlebar strong`, `.titlebar small` and `.chip`, the terminal regexes (`git`, `gh`, `bash`, rejected and DRIFT), the status chip regexes (MERGED, GREEN, READY, ACCEPTED, DRIFT), and the comment label `git` in the diff frame.

## Cover (§2.1)
Explicit prompts are keyed by host name: Claude Code and OpenCode `/git-flow-master abre un PR para DEMO-42`, Codex `$git-flow-master ...`, Pi `/skill:git-flow-master ...`. Implicit sentence: "Terminé DEMO-42: commitea los cambios y abre un PR contra staging" (EN: "I finished DEMO-42: commit the changes and open a PR against staging"), with the `/sprint-development` caller named. The SKILL.md has no `disable-model-invocation`, so Implicit is enabled. Checked by clicking every logo in Explicit, then Codex, Implicit, Explicit again, in both languages (typed text read each time).

## Coverage (production topic to Detalle/Details topic, phase)
Every production band is a topic of its phase. Word recall of the converted topic against the production text is 100 % except the items listed under "Known differences".

| Production topic | Phase | Detail topic (ES / EN) |
| --- | --- | --- |
| Hero, pipeline, closing idea, source line | 1 Leer | Visión general / Overview |
| 01 Cuándo usarla | 1 Leer | Cuándo usarla / When to use it |
| 02 El mapa | 1 Leer | El mapa / The map |
| 06 Paridad con el host | 1 Leer | Paridad con el host / Parity with the host |
| 13 Archivos dueños | 1 Leer | Dónde vive cada cosa / Where each thing lives |
| 14 Invocarla | 1 Leer | Cómo invocarlo / How to invoke it |
| 03 Estrategia | 2 Elegir | Estrategia de ramas / Branch strategy |
| 04 Strategy Setup | 2 Elegir | Strategy Setup |
| 07 Ramas y commits | 3 Registrar | Ramas y commits / Branches and commits |
| 05 Push | 3 Registrar | Push |
| 08 Pull request | 4 Entregar | Pull request |
| 09 Conflictos | 5 Resolver | Conflictos / Conflicts |
| 10 Cadena | 5 Resolver | PRs encadenados / Chained PRs |
| 11 Worktrees | 5 Resolver | Worktrees |
| 12 Rieles | 5 Resolver | Rieles de seguridad / Safety rails |
| 15 Handoffs | 5 Resolver | Con quién trabaja / Who it works with |

### Known differences from the production text
- Host notes in "Cómo invocarlo": OpenCode and Codex no longer say "load the skill ...". See `CONFLICT` in `feedback.md`.
- The page chrome of the old deck (top navigation, theme button, "volver a Planos" link) is not part of a Detail topic. The footer source line is kept.
- The production grids and card styles are rendered with the reader's own typography (kicker, heading, cards, tables, notes); every sentence, table row, command and code block is kept. Code blocks lose only the syntax colours.

## Verification
- `review.cjs`: ES/EN parity true (35 slides, same kinds and phases), no errors, no external requests. 1440: pane area 0.55, minimum font 16.7 px. 768 and 390: minimum font 12.04 px. No `hscroll`. The only `clip` finding is the known false positive `clip station`.
- `hop.cjs`: every change of app prints `From cargo To`; the token test (14 hops per run) passed in ES at 390 and 768 (token moves at least 40 px between 0.9 s and 2.0 s, no ellipsis); the EN run at 390 is recorded in `cloud-log.md`.
- Screenshots read with the Read tool: cover (explicit and implicit, ES and EN), every map, every tool scene at 1440, 768 and 390, dark and light (390 light sample), four phone hops mid-flight, Detalle panel on the tablet and phone widths.
- Checks: `bun run format:check`, `bun run lint:check`, `bun run docs:check` pass.

## Untested
- Real devices and Safari or Firefox (only Chromium headless). Screen readers. The 768 light grid was not inspected slide by slide.
