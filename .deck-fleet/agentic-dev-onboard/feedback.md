# Feedback

## LESSON
LESSON: A skill with no `references/` folder breaks the pilot's folder tree twice: the "Ver archivos" button and `#files` dialog must go (a leftover `$('browse').onclick` throws on a null), and the `.tree div:nth-child(3):after` connector must be limited to the rows that still have a following sibling. Detect: pageerror in review.cjs; fix: remove the dialog and its two handlers, keep the connector only on `nth-child(2)` for a four-row tree.
LESSON: A pilot cover that highlights a ticket token needs a no-token mode when the prompt has no argument. Set the token to an empty string and test `cut > 0`, because `indexOf('')` is 0 and would otherwise split the typed text.
LESSON: `git stash` is denied in cloud sessions by the global-discard rule; to check whether Prettier warnings pre-exist on a shared file, run `prettier --write` and read `git diff --stat` instead.

## CONFLICT
CONFLICT: `.agents/skills/agentic-dev-onboard/SKILL.md` ("This skill has no deck of its own") and `packages/decks/ROADMAP.md` ("Sin deck: agentic-dev-onboard") both said there is no deck. I removed the ROADMAP bullet and added a row; I did not touch SKILL.md (out of scope), so the conductor should drop that sentence when merging.
CONFLICT: SKILL.md says OpenCode and Codex "name the skill in prose". Per standard §2.1 the deck shows `/agentic-dev-onboard` on OpenCode, `$agentic-dev-onboard` on Codex and `/skill:agentic-dev-onboard` on Pi. In the Detail topic "Skills y decks" I wrote the invocation forms accordingly.
CONFLICT: SKILL.md quotes `~/.claude/settings.json` and `~/.agents/skills/...` paths. Replaced by descriptions ("configuración de usuario de Claude Code", "su carpeta instalada") per lesson 16.

## STANDARD
STANDARD: Added two screen kinds to the player: `list` (rows of key and value in a named app window, used for MCP, user-level skills and the checklist) and a parametrized `web` (host in `x.host`, no hardcoded `app.example.test`). The unused QA-only kinds (issue, xray, board, gh, diff, db, form, save) were removed from `screenFor`.
STANDARD: This skill has no caller (grep over `.agents/` finds only documentation mentions), so the Implicit line says no other skill calls it instead of naming one.

## DOUBT
DOUBT: The cover tagline and Detail topics describe `/sprint-development` stages from SKILL.md only. If the sprint-development deck changes the stage names, this deck needs the same edit.
DOUBT: Frame outputs such as `✓ stack y MCP · búsqueda web conectada` are illustrative (labelled Ejemplo in the title bar); the skill does not quote the real output of `setup:doctor`.
