# Feedback: git-flow-master

## LESSON
- LESSON: Letter-by-letter wrapping in the scaled preview title bar (`Termin/al`, `EJEMPL/O`) and in chips (`ahe/ad`) at 390, mostly when reduced motion puts the `from → to · cargo` path in the title bar. Detect: contact sheet at 390 with `reducedMotion: 'reduce'`. Fix: add `.titlebar strong, .titlebar small, .chip { white-space: nowrap; }` (the pilot CSS lacks it).
- LESSON: A skill with five phases overflows the map (`clip route`, `hscroll` on the map slides at 768 and 1440). The pilot CSS is built for four stations. Fix: `.route { grid-template-columns: repeat(5, 1fr) }` and add `.station:nth-child(5) .tile { --accent: ... }`; the phone list stacks five rows without scroll at 390x844. Detect: `review.cjs` reports `hscroll` and `clip map` on the map slides.
- LESSON: In an `edit` frame the last element of a row is the highlighted line number and must be at most the number of lines of that row, or no line highlights and the status bar shows a wrong `Ln`. Detect: look at the last step of every edit scene.
- LESSON: A `chat` scene takes its app name from `meta[0]`; a copied English string ("Agent · Chat") shows up inside the Spanish deck and in the hop labels. Localize `meta[0]` in both files.
- LESSON: New terminal commands (`git`, `gh`, `bash`) need the `❯` prompt regex of `screenFor('term')` extended, and new status words (MERGED, GREEN, READY, ACCEPTED, DRIFT, rejected) need the chip and warning regexes extended, or they render as plain text.
- LESSON: After `bun install` the husky hooks are active in a fresh cloud checkout and the pre-push gate fails with `Claude skills alias missing: .claude/skills` (`agents:compat:check`). Run `bun run agents:compat` once (it only creates an untracked symlink), then push. Pushes made before the install do not hit the hook.

## CONFLICT
- CONFLICT: The production "Invocarla en cada terminal" topic said OpenCode and Codex name the skill in prose ("carga la skill git-flow-master: ..."). Per §2.1 and LESSON 7 it now reads `/git-flow-master commit and push` for OpenCode and `$git-flow-master tengo conflictos al hacer pull` for Codex, with the notes "Con barra, como en Claude Code" and "Con el prefijo $ en lugar de la barra, en CLI o Desktop" (EN: "With a slash, as in Claude Code", "With the $ prefix instead of the slash, in the CLI or Desktop"). The old text appears nowhere else in the file (grepped `prosa`, `prose`, `load the skill`, `nombras`).

## STANDARD
- STANDARD: The standard shows four phases; this skill has five (Leer, Elegir, Registrar, Entregar, Resolver) because the strategy decision (offer, questionnaire, `chosen`) is its own decision point and conflicts and chains are a side route that closes the run. The player derives everything from `phases`, so only the map CSS needed the fifth station.
- STANDARD: No new frame was added. GitHub is shown with the existing `gh` frame (PR page: head, base, status chip), which fits a pull request better than the deployment comparison it was drawn for; its small label reads "Pull request".
- STANDARD: The production deck had no "last phase report" separate from the handoffs. The last phase closes with Informe (verified policy, unresolved work, no PR without `gh`) and Combinaciones (`/sprint-development`, `/unit-testing`, `/agent-orchestration`, `/acli`, `/product-management` with their conditions) before the final checkpoint.

## DOUBT
- DOUBT: The production "Estrategia" topic offers Strategy Setup also when "`project.project_name` is empty". The current SKILL.md (Step 2 and 3.6) keys the offer on `strategy_source` ("whatever `project.project_name` holds"). The sentence is not false (an unconfigured project is `inherited`), so it stays as is. Ely may want it reworded to the skill's two conditions (unset, inherited).
- DOUBT: The Pi note in "Cómo invocarlo" (`/trust` once in a new folder) is production text that the skill sources do not mention. Kept.
- DOUBT: The Detail topics link to sibling decks with relative paths (`../sprint-development/how-it-works.es.html`), as the production deck did. They work inside the repo and 404 when the file is opened alone offline.

## Audit round
- LESSON: When the kit pilot is refreshed, the copied script changes shape (map columns now read `--n`, route and branch fallbacks live in `x.route` and `x.branch`, the counter is built from `slides.length`). A build script that asserts exact old strings fails loudly; fix each assertion against the new pilot instead of patching the old output.
- LESSON: The audit grep for LESSON 30 should look at fallbacks (`x.route || '...'`, `x.branch || '...'`), not only literals, and at the dead `IN QA` column label inside the non-automation branch of `board` (unused here).
