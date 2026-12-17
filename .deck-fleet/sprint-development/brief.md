# Brief: sprint-development

- Repository: agentic-dev-boilerplate. Branch: `docs/deck-sprint-development`.
- Skill source: `.agents/skills/sprint-development/` (SKILL.md has 803 lines).
- Deck files: `packages/decks/sprint-development/how-it-works.{es,en}.html`.
- **Kind: rebuild.** The current deck is the production reference: its text goes into Detalle/Details topics as is (runbook, What you produce). Build the narrative on the pilot player per the standard.
- The deck is already listed in the docs home and ROADMAP; keep those entries unchanged.
- Checks to run (step 7): `bun run format:check`, `bun run lint:check`, `bun run docs:check` (if bun fails behind the proxy, `npx prettier --check` on your changed files). Never an E2E suite.
- Evidence and feedback go to `.deck-fleet/sprint-development/` on this branch (the conductor removes the folder before merge).
