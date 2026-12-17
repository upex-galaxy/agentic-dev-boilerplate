# notes: jira-administration deck

## Files changed
- `packages/decks/jira-administration/how-it-works.es.html`
- `packages/decks/jira-administration/how-it-works.en.html`
- `.deck-fleet/jira-administration/` (plan, log, notes, feedback, delivery, grids)

## Shape
30 slides (cover, invocation, folder tree, then 4 phases: Elegir/Choose, Leer/Read, Aprobar/Approve, Aplicar/Apply; each with map, tool slides and a 3-question checkpoint). Tools: chat (`Dev · Chat`), terminal, editor. Both modes share each phase and the slides alternate lanes (components, instance-migration). Handoff cargos: `modo + args`, `mapa módulos`, `plan.json`, `auditoría`, `newsite`, `atlassian_url`, `reporte` (ES) and their EN equivalents, all under 15 characters.

## Coverage
All nine production sections are in the Detail panel (14 topics, phases 1 to 4). The coverage tool lists three misses, all expected: the command block of the components section was split in three (one per phase) and the OpenCode and Codex invocation notes were corrected (see feedback CONFLICT). Production section to topic mapping is in `plan.md`.

## Untested environments
Real Safari and Firefox, a physical phone, a screen reader. Checked in headless Chromium at 1440x900, 768x1024 and 390x844, dark and light, motion reduced for the grids and enabled for the hop samples.
