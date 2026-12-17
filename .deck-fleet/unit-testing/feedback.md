# Feedback

LESSON: In a fresh cloud checkout the pre-push gate fails with "Claude skills alias missing: .claude/skills". Detect: `husky - pre-push script failed` after `agents:compat:check`. Fix: run `bun run agents:compat` (creates the gitignored symlink), then push again. Also run `bun install --frozen-lockfile` first.
LESSON: Do not commit `__pycache__` from generator scripts kept under `.deck-fleet/<skill>/`; add a `.gitignore` or run Python with `-B`.
LESSON: `docs:check` warns on `unknown script` for any `bun run <name>` shown in a deck that is not in package.json (here `test:coverage`). Show `bun run test --coverage` instead.
LESSON: The pilot's diff route is hard-coded (`demo / tests / profile`) and its line-number gutter clips at 390 (`clip 32 −` in review.json). Change the route to fit the skill and add `.line > span { min-width: 2.7rem }` under 720 px.
LESSON: In reduced motion the titlebar app name wraps letter by letter on phones ("Termin/al"). Add `.titlebar strong { white-space: nowrap }`.
CONFLICT: Production section "Invocar" said OpenCode and Codex name the skill in prose ("carga la skill unit-testing: ..."). Replaced by the standard 2.1 forms (OpenCode `/unit-testing ...`, Codex `$unit-testing ...`) and added one note about the implicit form. Same in EN.
STANDARD: The production TDD section was one block but spans phases. Split it into "TDD · cuándo" (table, seams; phase 0) and "TDD · el ciclo" (steps, traps; phase 2). The first has a short heading I wrote ("Test-first o después, según el código").
STANDARD: Production anchors that pointed to other sections (`href="#sola"`) became plain text in the Detail panel; links outside the deck were kept.
DOUBT: The Detail panel only styles a few `ref-*` classes (see LESSONS 14); cards and steps render as plain blocks with a top rule. Ely may want richer styling in the pilot.
DOUBT: The cover uses `applyDiscount` (the skill's own TDD example) for every prompt; if you prefer an arguments example from the evals, change `prompts` in `data.py`.
