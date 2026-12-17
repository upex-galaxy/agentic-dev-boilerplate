# Plan: unit-testing deck (rebuild on the presentation standard)

Source of truth: `.agents/skills/unit-testing/` (SKILL.md 164 lines, 5 references, evals). Production reference: the scroll deck `packages/decks/unit-testing/how-it-works.{es,en}.html` (13 sections). Pilot used for the player: `test-automation` (cover, origin, folder, map, tool scenes, checkpoints, `#reader`).

## Trace of the skill

- Entry routes: (1) a person asks for unit tests, TDD, what to mock, how to name a test, which coverage target; (2) `/sprint-development` Stage 2 hands over one slice (pure function, complex branching, bug reproducer) and takes control back when the slice is green and refactored. Upstream pointers: `/project-bootstrap` (unit-test setup is a separate concern that goes here), `/git-flow-master` (its table sends "TDD inside a feature" here). Verified caller for the implicit line: `/sprint-development`.
- Invocation: no `disable-model-invocation` in the frontmatter, so the Implicit state is enabled.
- Permission and stops: a person confirms the unit when the request is ambiguous and the seams; with nobody on the line the worker takes the unit and seams from the plan or brief and says so. Runner setup only when `stack.test_runner` is `null` (ask which runner; unattended: DECIDED). A runner set to `none` is never changed. A T4 skill match asks once. No `library-docs` capability: the skill stops and names it.
- Outputs: test files next to the code, a passing suite, a coverage read against the targets by code type, a report (files added, tests passing, coverage delta). No Jira, no deploy, no review.
- Next skills: `/sprint-development` (return in green), `/git-flow-master` (tests ship in the commit of the behavior they verify), `/playwright-cli` side route (E2E is out of scope).

## Phases (4, adapted: Understand, Red, Green, Verify)

| # | Phase (ES / EN) | Tools touched | Carried objects |
|---|---|---|---|
| 0 | Entender / Understand: unit and seams | Chat, VS Code, Terminal | `price.ts`, `test_runner` |
| 1 | Rojo / Red: failing test | VS Code, Terminal, VS Code | `price.test.ts`, `fakeDb` |
| 2 | Verde / Green: code and refactor | VS Code, Terminal, VS Code (diff) | `price.ts`, `green` |
| 3 | Verificar / Verify: suite and coverage | Terminal, VS Code, Chat | `branch 100%`, `report` |

Slides (23): 0 cover, 1 invocation, 2 folder, 3 map P0, 4-6 tools P0, 7 checkpoint, 8 map P1, 9-11 tools, 12 checkpoint, 13 map P2, 14-16 tools, 17 checkpoint, 18 map P3, 19-21 tools, 22 checkpoint. Map indexes `[3, 8, 13, 18]`.

## Cover prompts (section 2.1), keyed by host

- Explicit: Claude Code `/unit-testing TDD applyDiscount`, Codex `$unit-testing TDD applyDiscount`, OpenCode `/unit-testing TDD applyDiscount`, Pi `/skill:unit-testing TDD applyDiscount`.
- Implicit (same on every host): a plain sentence that matches the description ("write the unit tests for applyDiscount with TDD"), plus one line naming `/sprint-development` as a caller.

## Entry routes and next skills

Direct request; `/sprint-development` Stage 2 hand-off. Next: back to `/sprint-development`, then `/git-flow-master`.

## Coverage table (production topic to phase to Detail topic, final ids)

| Production section | Phase | Detail topic (id) |
|---|---|---|
| 02 El mapa | 0 | Mapa (doc1) |
| Hero (idea, pipeline) | 0 | Portada (doc2) |
| 01 Cuándo usarla | 0 | Cuándo usarla (doc3) |
| 11 Invocar | 0 | Cómo invocarla (doc4), corrected to section 2.1 (CONFLICT) |
| 03 Qué lee | 0 | Qué lee (doc5) |
| 04 Puerta 1, sola | 0 | Puerta 1 · sola (doc6) |
| 05 Puerta 2, Stage 2 | 0 | Puerta 2 · Stage 2 (doc7) |
| 06 TDD, table and seams | 0 | TDD · cuándo (doc8) |
| 07 Nombres | 1 | Nombres (doc9) |
| 08 Mocks | 1 | Mocks (doc10) |
| 06 TDD, cycle and traps | 2 | TDD · el ciclo (doc11) |
| 09 Cobertura | 3 | Cobertura (doc12) |
| 10 Rieles | 3 | Rieles (doc13) |
| 12 Handoffs | 3 | A quién pasa la posta (doc14) |
| Footer, idea de fondo | 3 | Cierre (doc15) |

Rebuild generator: `.deck-fleet/unit-testing/build.py` with `data.py` (copies the pilot player and swaps data).
