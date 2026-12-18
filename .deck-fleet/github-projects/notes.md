# Notes: github-projects deck

## Files changed
- `packages/decks/github-projects/how-it-works.es.html` and `.en.html`: new, generated from one ES/EN data file on the approved dev-repo player (the `vercel-cli` deck base). New frames: `issue` (GitHub issue page with the AC checklist, type and milestone) and `board` (Kanban whose card travels between columns).
- `packages/pages-home/index.html`: one deck card.
- `packages/decks/ROADMAP.md`: one row.
- `.deck-fleet/github-projects/`: plan, log, notes, feedback, delivery marker and six grids.

## Coverage
All 17 Detalle/Details topics are written from `SKILL.md`, its six `references/*.md` files and `evals/evals.json` (see `plan.md` for the source-to-topic table). Nothing of the skill sources is left without a topic: compact rules (11), Step 1 to 3, scopes table, owner step, user versus org projects, issue shape, types, labels and dependencies, refine and closing, milestone question, Status options, items, move and read-back, which status when, views, the four automation gaps, PRs off the Project, closing keywords, bootstrap commands and eight steps, `--check`, release file and sync directions, sync commands, close-out and merge method, companion skills and the nine evals.

## Verification
- `review.cjs`: ES/EN parity true (25 slides, same kinds and phases), no errors in either language, no `hscroll`; pane area 0.55 at 1440; minimum font 16.7 px at 1440 and 12 px at 768 and 390; the only finding is the known `clip station`.
- `hop.cjs`: every tool change prints "From cargo To"; cargo labels are 12 characters or fewer.
- Looked at: cover (Explicit and Implicit, all four logos, typed text read back in ES and EN), every new frame, phone hops (`mid.cjs` slides 10, 12, 23), checkpoint, Detail panel at 390, 768 and 1440 in both themes.

## Untested
- Real devices and Safari/Firefox (Chromium only).
- The `Pi` logo prompt was read back through Playwright; no real Pi session.
