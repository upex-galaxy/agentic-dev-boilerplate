# Notes: project-context deck (agentic-dev-boilerplate)

## Files changed

- `packages/decks/project-context/how-it-works.es.html` (rebuilt on the pilot player)
- `packages/decks/project-context/how-it-works.en.html` (same slide order, phase IDs, reveal counts, routes and correct answers)
- `.deck-fleet/project-context/` (plan, log, notes, feedback, grids, delivery marker; the conductor removes the folder before merge)

No other deck, no docs home or ROADMAP line, no kit file changed.

## Narrative

29 slides: cover, invocation routes (Person, `/project-foundation`, `/product-management`, `/sprint-development`), folder tree (with the `references/` dialog), then four phases with a map and a checkpoint each: Elegir (5 + checkpoint), Mapear (6 + checkpoint), Secuenciar (5 + checkpoint), Cerrar (6 + checkpoint). Tools: Dev · Chat, VS Code, Terminal, DBHub, Jira. Every tool change has a labelled token (`stack:`, `capacidad db`, `Modo data`, `orders`, `Tablas`, `Candidato`, `Mapa escrito`, `Mapa de datos`, `DEMO-12`, `Historias`, `Puntero`, `billing-context`, `Mapas y plan`). `hop.cjs` prints "From cargo To" for every change of app.

## Coverage summary

The production text was converted to the reader classes by a script (not retyped) and sits in 13 Detalle/Details topics across the four phases (see `plan.md`). `cover.cjs` against the production deck reports `missing: 2` in each language, both are the corrected OpenCode and Codex invocation notes (CONFLICT in `feedback.md`). Every other paragraph, list item, table cell, heading and code line of the production deck is in a topic, in both languages.

## Checks

- `review.cjs`/`sum.py`: parity true (29 slides, same kinds and phases), no page errors, area 0.55 at 1440 with minimum font 16 px, 0.36 at 768 and 0.40 at 390 with minimum font 12 px, no `hscroll`. The only `clip` findings are the known `clip station` and the diff line-number cells at 390 (looked at: no visible clipping).
- Cover: every logo clicked in Explicit, then Codex → Implicit → Pi → Explicit, in ES and EN; the typed text and the highlighted token are correct each time. Title keeps 42 px side margins at 390 and 83 px at 768.
- Detail: every topic of every phase opened in ES at 1440, 390 and 768 (no short or empty topic); table stacking on phones looked at.
- Repository: `bun run format:check`, `bun run lint:check`, `bun run docs:check` pass after `bun install --frozen-lockfile`.

## Untested

Real touch devices and Safari or Firefox (only the pre-installed Chromium was used). The EN deck was inspected at 768 light and by grid at all widths, not every slide at full size.
