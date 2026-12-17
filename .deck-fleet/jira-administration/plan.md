# Plan: jira-administration deck (rebuild)

Source: `.agents/skills/jira-administration/` (SKILL.md, `references/components.md`, `references/instance-migration.md`, `evals/evals.json`). Callers and receivers traced: no other skill invokes it by name; the agent reaches it from a person's phrase or from a routine brief that names the mode (`## With nobody at the keyboard`). It loads `/acli` (always) and hands the migration's commits to `/git-flow-master`. `disable-model-invocation` is not set, so Implicit stays enabled.

## Phases (4, one outcome each)

| # | Phase | Components lane | Instance-migration lane | Tools |
|---|---|---|---|---|
| 0 | Elegir (modo y requisitos) | first token picks the mode; a bare "fix Jira" asks | same; credentials missing = hard stop | chat, term |
| 1 | Leer (estado vivo) | app routes + backlog to modules; `--list` with issue counts | resolve source (3 probes + 2 contamination probes), ask target, reachability `200` | edit, term |
| 2 | Aprobar (plan y compuerta) | plan JSON, dry run, rename vs create | audit table, change / do not change, confirm both hosts | edit, term, chat |
| 3 | Aplicar y verificar | `--apply`, then `--list` | yaml first, delete stale var, acli re-login, 5 checks, catalogs, id-to-name check, commits, closing report | term, edit, chat |

Carried objects: `components` / `instance-migration` (mode), `BK` (project key), `plan.json`, `newsite` (target host), `catalogs`, `3 commits`.

## Cover (§2.1)
- Explicit: `/jira-administration components BK ../bunkai` (Claude Code, OpenCode), `$jira-administration components BK ../bunkai` (Codex), `/skill:jira-administration components BK ../bunkai` (Pi).
- Implicit: "Sincroniza los Components de Jira con los módulos reales de la app, proyecto BK" / EN equivalent, matching the skill description; the note names the routine brief as a verified way in.

## Entry routes (slide 2)
Direct request by a person; routine or worker brief that names the mode (counts as approval only when it names the exact change). Upstream artifact for migration: none; for components: the app source and the backlog cache.

## Next skills
`/acli` (always, both modes), `/git-flow-master` (migration commits and push), `.context/PBI/` cache (rebuilt by the sync).

## Coverage (production topic to phase to Detail topic)

| Production section | Phase | Detail topic |
|---|---|---|
| 00 hero + pipeline | 0 | Portada |
| 01 cuándo usarla | 0 | Cuándo usarla |
| 02 el mapa (two lanes, mode table) | 0 | Dos carriles |
| 03 contrato sellado | 0 | Contrato sellado |
| 08 invocar | 0 | Invocación (corrected, see feedback CONFLICT) |
| 04 modo components (phases 1-2) | 1 | Components · derivar y leer |
| 05 instance-migration (why, phase 0) | 1 | Migración · resolver instancias |
| 07 host anchor | 1 | El host en un solo lugar |
| 04 components (phase 3, who decides) | 2 | Components · plan y aprobación |
| 05 migration (phase 1 audit, changes table) | 2 | Migración · auditar |
| 04 components (phase 4, gotchas) | 3 | Components · aplicar |
| 05 migration (phases 2-3) | 3 | Migración · aplicar y verificar |
| 06 catálogos | 3 | Catálogos |
| 09 alrededor de esta skill | 3 | Con quién trabaja |
