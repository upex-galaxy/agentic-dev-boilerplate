# Plan: /project-context deck (agentic-dev-boilerplate)

Kind: rebuild on the pilot player. Two files: `packages/decks/project-context/how-it-works.{es,en}.html`.

## Cover (standard 2.1)

- `disable-model-invocation` is not set in `SKILL.md`, so Implicit stays enabled.
- Explicit: Claude Code `/project-context data module=billing`, OpenCode `/project-context data module=billing`, Codex `$project-context data module=billing`, Pi `/skill:project-context data module=billing`. Highlighted token `module=billing`.
- Implicit (same on every host): "Mapea el dominio de la app: quiero el mapa de datos del módulo billing" / "Map the domain of the app: I want the business data map of the billing module". Highlighted token `billing`. The line under it names one verified caller: `/sprint-development` runs `/project-context dev-roadmap` when `.context/dev-roadmap.md` is missing (SKILL.md of sprint-development, Phase 0b step 1).

## Entry routes (slide 2)

Direct: a person names a mode. Callers, verified in the repo: `/project-foundation` (Discovery steps run modes `data`, `features`, `api`, `master-plan`), `/product-management` (delegates the write of `.context/dev-roadmap.md` §4 to mode `dev-roadmap`), `/sprint-development` (Phase 0b bootstrap). The `business-*-context` refresh paths hand a several-section update back to the `data`, `features`, `api` modes. Upstream artifacts (not callers): the tracker epics and stories, `.context/PRD`, `.context/SRS`, the live schema.

## Phases (4)

| # | Phase | Decision or output | Tools |
|---|---|---|---|
| 1 | Elegir (Choose) | One mode, `stack:` read once, capabilities, CREATE or UPDATE state | Dev · Chat, VS Code (project.yaml), Terminal (`bun run context:map`) |
| 2 | Mapear (Map) | Read every source, regenerate only stale sections, diff, approval, verified write | VS Code (references), DBHub (live schema), Terminal (routes, git), VS Code diff, Terminal (`--list`, `--section`) |
| 3 | Secuenciar (Sequence) | Hard and soft gates, master-plan order, dev-roadmap graph and Kahn sort | Terminal (gates), VS Code (plan), Jira (epic and stories), VS Code (roadmap) |
| 4 | Cerrar (Close) | Pointer in `agent-project.md`, `refresh-all` chain, `context-skill` scaffold and validation, handoffs | VS Code, Dev · Chat, Terminal |

## Carried objects (token on each tool change, 15 characters or fewer)

`stack:` (chat to editor), `capacidad db` (editor to chat), `Modo data` (chat to terminal), `orders` (editor to DBHub), `Tablas` (DBHub to terminal), `Candidato` (terminal to diff), `Mapa escrito` (diff to terminal), `Mapa de datos` (terminal to editor), `DEMO-12` (editor to Jira), `Historias` (Jira to editor), `Puntero` (editor to chat), `billing-context` (chat to terminal), `Mapas y plan` (terminal to chat).

## Slides (29)

Opening: 1 cover, 2 invocation routes, 3 folder tree (SKILL.md, references/, evals/, evals.json; the `references/` file list opens in a dialog).

Elegir: map, chat Pedido (with mode / without mode), editor Configuración (`stack:` three states), chat Capacidades (missing `db`, missing `diagram-design`), terminal Estado del mapa (placeholder / sections / skill missing), checkpoint.
Mapear: map, editor Tres miradas (data.md, features.md, api.md), DBHub Esquema vivo, terminal Fuentes, diff Diff por sección, terminal Verificación, checkpoint.
Secuenciar: map, terminal Gate del plan, editor Plan maestro, Jira Épicas e historias, editor Roadmap, checkpoint.
Cerrar: map, editor Puntero, chat refresh-all, chat Skill de contexto, terminal Validación, chat Entrega, checkpoint.

## Coverage table (production topic → phase → Detalle topic)

| Production section (ES / EN) | Phase | Detalle topic |
|---|---|---|
| Hero: lede, three chips, five-node pipe | 1 | Portada / Overview |
| §01 cuándo usarla (use / do not use) | 1 | Cuándo usarla / When to use it |
| §02 mapa de modos (lanes, table, callout) | 1 | Mapa de modos / Mode map |
| §03 el contrato (eight rules) | 1 | El contrato / The contract |
| §05 gates de dependencia (table, three notes) | 1 | Gates de dependencia / Dependency gates |
| §11 invocar (four hosts, code) | 1 | Cómo invocarlo / How to invoke it |
| §04 crear o actualizar (table, trio, gate) | 2 | Crear o actualizar / Create or update |
| §07 modos data, features, api (four cards, callout) | 2 | Los tres mapas / The three maps |
| §08 master-plan (three steps, adopted-app gate, trio, never) | 3 | Plan maestro / Master plan |
| §09 dev-roadmap (code, table, five notes, callout) | 3 | Dev roadmap |
| §06 refresh-all (five steps, two cards) | 4 | refresh-all |
| §10 context-skill (three steps, validation, never) | 4 | Skill de contexto / Context skill |
| §12 handoffs (six cards, reading callout) and the closing idea | 4 | Con quién trabaja / Works with |

Production text is converted to the reader classes by a script, not retyped. Known change: the invocation note that says OpenCode and Codex "name the skill in prose" is corrected to the §2.1 forms.
