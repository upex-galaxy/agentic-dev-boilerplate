# Feedback: project-context (agentic-dev-boilerplate)

## LESSON

- LESSON: the pilot player has strings from its own skill hardcoded in `screenFor` and `operate`. Detect: `grep -n "DEMO\|'qa'\|QA<\|demo / tests\|staging / public\|items" ` in the copied script and compare against your frames. Fix: take the value from `meta` or from the frame (here the `db` frame now reads headers from `meta`, the query from the frame, and the row values from the frame; the `diff` route comes from `meta[2]`; the diff comment label and the editor status-bar branch are neutral).
- LESSON: in reduced motion the handoff path replaces the title-bar text, and at 390 the app name wraps letter by letter ("Termin al") and the Ejemplo label breaks. Detect: a 390 screenshot with `reducedMotion: 'reduce'` of any hop slide. Fix: `.titlebar strong, .titlebar small { white-space: nowrap; flex: none }` and `.titlebar span { flex: 1 1 0; min-width: 0; overflow-wrap: anywhere }`.
- LESSON: the repository `format:check` covers `**/*.html`, so a generated deck must go through `prettier --write` (repo config) before the commit, or `format:check` fails. Install it with `npm i prettier@3` in `/tmp/pw` if the checkout has no `node_modules`.
- LESSON: the pilot origin slide draws two sources with a two-path fork. With three callers use four columns on desktop (`.routes` `width: min(60rem, 100%)`, four fork paths, `.source:not(:first-child)` highlighted at step 1) and two columns with the fork hidden under 960 px; otherwise the long slash names wrap or overflow.
- LESSON: a long skill name needs a smaller `h1` below 961 px. `/project-context` at `min(6.4rem, 12vw)` leaves too little margin at 390; `10.6vw` below 961 px keeps 42 px per side at 390 and 83 px at 768.

## CONFLICT

- CONFLICT: the production decks say that OpenCode and Codex "load the skill in prose" ("carga la skill project-context, modo master-plan", "Sin barra: nombras la skill y el modo en la frase", "Mismo patrón que OpenCode, CLI o Desktop", and the EN equivalents). Presentation standard §2.1 gives `/project-context <mode>` for OpenCode and `$project-context <mode>` for Codex. I replaced those four strings in the "Cómo invocarlo" / "How to invoke it" topic with `/project-context master-plan` (slash plus mode, as in Claude Code) and `$project-context dev-roadmap` (the `$` prefix instead of the slash, CLI or Desktop). Nothing else in the production text was changed.

## STANDARD

- STANDARD: the standard has no rule for a skill with several callers. The origin slide shows the person first and the three verified callers together on the second reveal, with the caller named in the cover's implicit line being `/sprint-development` (its Phase 0b runs `/project-context dev-roadmap` when `.context/dev-roadmap.md` is missing). `/project-foundation` (Discovery steps) and `/product-management` (delegates the write of `.context/dev-roadmap.md` §4) were checked in their SKILL.md and references.
- STANDARD: a slide whose only Detalle topic lives in another phase would open the first topic of its own phase. The "Puntero" slide (the `agent-project.md` rule belongs to the phase 1 contract topic) therefore opens the first Cerrar topic (`refresh-all`).

## DOUBT

- DOUBT: `.agents/skills/project-context/SKILL.md` line 14 still says each mode is invoked as "load project-context, mode data in prose on OpenCode and Codex". That disagrees with the standard §2.1 and with the cover of this deck. I did not touch the skill. Ely should decide whether to update that sentence.
- DOUBT: `.agents/skills/project-context/SKILL.md` has no `disable-model-invocation`, so the Implicit toggle is enabled. The implicit sentence ("Mapea el dominio de la app...") matches the `description` ("map the domain"); if the skill should never trigger on its own, set the flag and the deck follows.
- DOUBT: the production text carries the placeholder `{{PROJECT_KEY}}-12` in one code example; it was kept as is because it is production text and renders literally.
