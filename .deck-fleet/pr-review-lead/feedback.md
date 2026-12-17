# Feedback

## LESSON
- LESSON: the pilot titlebar lets the app name and the "Ejemplo" tag wrap letter by letter when the reduced-motion hop label is long (`Terminal`, `Revisión` showed as `Termin/al`). Detect: shot a drill slide that follows a tool change at 390 with reduced motion. Fix: `.titlebar strong, .titlebar small { white-space: nowrap; flex: none }` and ellipsis on `.titlebar span`.
- LESSON: in the `diff` frame the gutter (`32 −`) wraps at 390 and `review.cjs` reports `clip  32 −`. Fix: `.line > span { white-space: nowrap; flex: none }`.
- LESSON: `board` and `gh` frames carry pilot wording (columns Profile/Orders/Billing, "Deployments"/"Staging", `DEMO-4x` ids). When reusing them, make columns, ticket names and ids data (`cols`, `names`, `ids`, `app` on the slide) and delete the `automation ? a : b` ternaries; grep the script for `automation` and `DEMO` after building.

## CONFLICT
- CONFLICT: production invocation topic said OpenCode and Codex "load the skill pr-review-lead" in prose, without a slash. Per standard §2.1 OpenCode uses `/pr-review-lead owner/repo#123` and Codex `$pr-review-lead owner/repo#123`. Rewrote those two host notes, kept Claude Code and Pi as they were, and added one note about implicit invocation (recognized from the description, same on every host, other skills can trigger it too). No other production line contradicted the skill.

## STANDARD
- STANDARD: the standard has no frame for a fan-out of subagents or for a three-bucket finding list. Solved by reusing the `board` frame with its own app name (`Agentes`/`Agents`, `Revisión`/`Review`) so the tool change is visible as a hop.
- STANDARD: the skill has no verified caller (no other skill invokes it), so the implicit note names none.

## DOUBT
- DOUBT: the example repo `acme/shop` and story `DEMO-42` are fictional and labelled "Ejemplo" in every window. If Ely prefers an example that reviews this repo's own PR, the data in the build is easy to swap.
