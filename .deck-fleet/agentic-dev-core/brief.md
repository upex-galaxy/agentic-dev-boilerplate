# Brief: agentic-dev-core

- Repository: agentic-dev-boilerplate. Branch: `docs/deck-agentic-dev-core`.
- Skill source: `.agents/skills/agentic-dev-core/` (SKILL.md has 132 lines).
- Deck files: `packages/decks/agentic-dev-core/how-it-works.{es,en}.html`.
- **Kind: new deck (second wave).** This skill has no deck yet: build the reference from the skill sources (SKILL.md, references, scripts, evals) and put the reference depth in Detalle/Details topics written from those sources. LESSONS.md holds everything the first wave learned: read all of it before you start.
- Add the deck to the docs home (`packages/pages-home`) and ROADMAP the way `vercel-cli` was added on branch `docs/deck-vercel-cli`.
- Checks to run (step 7): `bun run format:check`, `bun run lint:check`, `bun run docs:check` (if bun fails behind the proxy, `npx prettier --check` on your changed files). Never an E2E suite.
- Evidence and feedback go to `.deck-fleet/agentic-dev-core/` on this branch (the conductor removes the folder before merge).
