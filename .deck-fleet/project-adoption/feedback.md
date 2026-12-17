# Feedback

## LESSON
- LESSON: the 3 to 4 `ref-*` classes the Detail CSS styles are not enough for production blocks built from `<a class="wf">` lane links or `.g` gotcha cards: converted naively they render as underlined run-in text ("0Reanudar...Lock adoptado"). Detect: open each converted topic and look for glued words or underlined blocks. Fix: map `a.wf` to a `ref-wrow` with the title in `<b>` and a `<br>`, and give gotchas `<b>title</b><br>text`.
- LESSON: the long `/skill-name` in the cover h1 touched the left edge at 390 (`clip opening` in review.cjs) with the stock `min(6.4rem, 12vw)`. Detect: `review.cjs` reports `clip opening` at 390. Fix: `font-size: min(6.4rem, 12vw, calc((100vw - 2.4rem) / 8.1))`.
- LESSON: in reduced motion the titlebar path (`A → B · cargo`) made the app name wrap letter by letter ("Termin / al") at 390. Detect: screenshot a settled hop at 390 with reduced motion. Fix: `.titlebar strong, .titlebar small { white-space: nowrap }` and `.titlebar span { min-width: 0; overflow-wrap: anywhere }`.
- LESSON: Prettier reformats the generated deck (data and templates); run `prettier --write` on the two files before `format:check`, and re-run it after every regeneration.
- LESSON: `docs:check` warns `unknown script` for any `bun run <x>` in a frame that is not a script of the host repo (here the adopted app's `build`, `lint`, `types`). Non-blocking; expect it for skills that run the user's own scripts.

## CONFLICT
- CONFLICT: production deck "Invocar" and the skill's `SKILL.md` ("say load project-adoption on OpenCode and Codex") say OpenCode and Codex name the skill in prose. Standard 2.1 gives `/project-adoption` for OpenCode and `$project-adoption` for Codex. The Detalle topic "Invocar" is rewritten (Claude Code and OpenCode `/project-adoption`, Codex `$project-adoption`, Pi `/skill:project-adoption`, plus the implicit sentence); the four host cards of the old text are the 4 missing lines in the coverage check. The `SKILL.md` line itself and `ADOPT_NEXT_STEP` in `cli/update-boilerplate.ts` keep the old wording and are for the conductor to decide.
- CONFLICT: the production topic order (Hero, 01 to 09) is regrouped by phase in the Detalle panel; no text was removed. The "Sellado" band is split between Phase 1 (Fases 0 y 1, gotchas, modernization) and Phase 2 (Fase 2, who does what, gate).

## STANDARD
- STANDARD: four phases, not five, so the pilots' four-column map CSS applies untouched. Skill Phases 0 and 1 share "Leer", Phase 2 is "Planear", Phases 3 to 7 "Escribir", Phases 8 and 9 "Cerrar".
- STANDARD: no new frame was needed. The adopted-app artifacts (lock file, plan, `project.yaml` splice, `.env`) use `edit`, `term` and `diff`; the tracker probe uses `jira`.
- STANDARD: the implicit cover sentence highlights a phrase ("adopta la app") instead of a ticket key, so the highlighted token is derived per prompt and the explicit one uses the last occurrence of `adopt`.

## DOUBT
- DOUBT: the Implicit line names `/project-bootstrap` as the verified redirect (its brownfield guard routes existing apps here) because the skill has no real caller that invokes it. Confirm that "redirect" counts as the caller the standard asks for.
- DOUBT: the fictional examples use `DEMO` and `demo-app`; no real project key appears.
- LESSON: in a fresh cloud checkout of agentic-dev-boilerplate the pre-push hook fails with "Claude skills alias missing: .claude/skills". Detect: `husky - pre-push script failed` and `agents:compat:check exited with code 1`. Fix: run `bun run agents:compat` once (it creates the untracked symlink), then push again.
