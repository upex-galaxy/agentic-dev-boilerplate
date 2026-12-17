# sprint-development deck: notes

## Files changed
- packages/decks/sprint-development/how-it-works.es.html
- packages/decks/sprint-development/how-it-works.en.html
- .deck-fleet/sprint-development/ (plan, log, notes, feedback, delivery, grids, production snapshot)

## Result
37 slides, 5 phases (Plan, Implement, Review, Staging, Production), 18 Detail topics, ES/EN parity (slides, kinds, phases). Cover with Explicit/Implicit toggle keyed by host (Claude Code `/name`, Codex `$name`, OpenCode `/name`, Pi `/skill:name`); verified caller `/autonomous-delivery`. Each phase ends in a 3-question checkpoint.

## Coverage
Every production section maps to a Detail topic (17 production sections to 18 topics). The only text changed is the invocation note in the invocar topic (see feedback.md).

## Checks
review.cjs: no console or page errors, no clip, no horizontal scroll at 1440, 768, 390, dark and light, ES and EN. format:check, lint:check, docs:check pass.

## Not tested
Real devices and other browsers (only Chromium via Playwright); 360 px width; reduced-motion off animation frames were checked only through the hop script in ES; touch gestures.
