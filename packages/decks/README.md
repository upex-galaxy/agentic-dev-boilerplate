# packages/decks — canonical source of the published deck site

Every HTML deck served at `https://upex-galaxy.github.io/agentic-dev-boilerplate/decks/<skill>/`
lives here, grouped by the skill it teaches. `.github/workflows/pages.yml` copies
this directory verbatim into the site's `/decks/` path on every push to `main`.

Sibling system: `agentic-qa-boilerplate/packages/decks/` follows the exact same
shape (same README structure, same publish mechanism). Two looks live here, and
which one a file wears depends on what it is:

| Kind of page | Look | Source of truth |
|---|---|---|
| Per-skill `<skill>/how-it-works.{es,en}.html` | The **presentation standard** and its pilot player | `packages/decks/presentation-standard.md` in `agentic-qa-boilerplate` (branch `skill-presentation-lead` until it merges), plus the pilot decks it names |
| The docs home (`packages/pages-home/`), `harnesses.es.html`, the topic decks of `agentic-dev-core/` and any deck that is not one skill's `how-it-works` | **Planos** (tokens below), a separate identity, not a reskin of the QA repo's dark GitHub theme | this file |
| `user-level-skills/` | A portal on the per-skill decks' slide shell | the section below |

A deck that is still on Planos and teaches one skill is waiting for its rebuild: when you touch it, move it to the standard rather than extending Planos. `ROADMAP.md` in this same directory holds the backlog of decks still to write.

## The per-skill deck shape

Every per-skill `how-it-works` deck is a guided, self-contained slide player, built from the standard and never from an older deck of this repo. In order:

- **Cover**: the literal `/skill-name`, its purpose, the host logos and an Explicit / Implicit toggle (Explicit shows the slash or `$` form per host; Implicit shows a plain sentence that matches the skill's `description`; a skill with `disable-model-invocation: true` disables Implicit).
- **Origin**: where the task comes from, direct request first, then the callers and entry routes that were verified.
- **Folder tree**: the real folder of the skill, one node per step.
- **Phase map**: one node per phase, with the focus moving along the route.
- **Tool walkthroughs**: each phase opens into the tool it touches (terminal, tracker, browser, editor and so on) with a visible handoff of the carried object between tools.
- **Checkpoints**: a short question set at the end of each phase, with an explanation per answer, a score and a retry.
- **Detail panel**: an optional Detalle / Details dialog with the reference depth (rules, tables, thresholds), closed by default, so the narrative works without it.
- **Twins and verification**: `how-it-works.es.html` and `how-it-works.en.html` share slide order, phase IDs and correct answers, and are checked in light and dark at 1440, 768 and 390 pixels of width.

The standard owns the details (player, themes, sizes, the checks). Do not copy its values here.

## Why here and not in `.agents/skills/`?

`packages/` is boilerplate-only: `packages/create-agentic-dev` prunes it wholesale
(`TEMPLATE_EXCLUDES` in `packages/create-agentic-dev/src/prepare.ts`, entry
`'packages'`) and `bun sync` never syncs it. Keeping the decks here means
consumer projects scaffolded from this template do NOT carry this HTML — they
browse the published site instead.

## The user-level skills portal

`user-level-skills/` is a portal, not a deck per skill: each user-level skill ships its own `how-it-works.{es,en}.html` inside its folder in `upex-galaxy/agentic-user-skills`, and `.github/workflows/pages.yml` clones that repo on every deploy and copies those decks to `/decks/user-level-skills/<name>/`, where the portal's cards link. Edit a per-skill deck in that repo, never here.

It is the one deck here built on the per-skill decks' slide shell (scale-to-fit, the same look as the decks it links to) instead of Planos, with its web-font imports removed so it still makes no external request.

## Adding a new deck

A new per-skill `how-it-works` deck starts from the presentation standard, not from the steps below. Steps 3 to 6 (card, roadmap, nothing else to publish) and the Rule #17 and voice constraints of step 2 apply to every deck; the Planos-specific items (the token block, the scroll-page mobile mode) apply only to a Planos page.

1. Create `packages/decks/<skill>/<slug>.<lang>.html` — self-contained: **all**
   CSS and JS inlined, zero external requests (not even a font `@import` — see
   "Design tokens" below for why). Spanish decks use `.es.html`; every deck also has an English twin,
   `<slug>.en.html`, in the same folder (same slides, same shell).
2. Before writing content, re-read the actual skill (`SKILL.md` + `references/`)
   — never write a deck from memory of a previous session. Skills evolve; a
   stale deck is worse than no deck. **No dated stamp, no count, no version**
   anywhere in the deck (`AGENTS.md` Critical Rule #17 covers the decks and the
   Pages home): no "verificado contra el repo — <fecha>" footer, no "N skills" /
   "N decks" tile, no present-tense status claim. Name the source of truth instead
   (a file, a command such as `bun run skills:registry`, a generated artifact
   such as `REGISTRY.md`) and let the reader resolve the current value.
   **Voice and mobile block.** Write in tuteo (never voseo: «puedes», «elige», not «podés», «elegí»)
   and no opening `¿` or `¡`. Close every deck with the `<script id="upex-mobile-nav">` block from any
   existing deck (copy it before `</body>`): the site that serves these decks (upexgalaxy.com) rejects
   a deck without that id and falls back to its committed snapshot. These decks are scroll pages that
   reflow with `@media`, so the block only declares the mobile mode (`data-mobile` on `<html>`); the
   QA decks' slide-based variant (scale-to-fit + swipe) does not apply here.
3. Register a card in `packages/pages-home/index.html` (the homepage catalog is
   hardcoded HTML, same as QA's). Move it from "Próximamente" to a live link.
4. Flip its row from `todo` to `hecho` in `ROADMAP.md`.
5. Update the narrative that names the new deck as pending: `ROADMAP.md`'s
   "Próximo a construir" paragraph and the closing callout of whichever homepage
   section listed it. Never add or refresh a deck count or a last-updated date on
   the homepage: a number that moves with every deck is exactly what Rule #17
   forbids, and the card grid already shows what exists.
6. Nothing else: `pages.yml` copies this whole directory verbatim, so the new
   file publishes automatically at
   `https://upex-galaxy.github.io/agentic-dev-boilerplate/decks/<skill>/<file>`.

**Linking to `ROADMAP.md`/`README.md` from inside a deck**: `pages.yml` strips
both files from the published `/decks/` tree (`rm -f _site/decks/README.md
_site/decks/ROADMAP.md`), so a relative link from a deck (e.g. `../ROADMAP.md`)
404s on the live site even though it resolves correctly on disk. Link to the
GitHub source instead:
`https://github.com/upex-galaxy/agentic-dev-boilerplate/blob/main/packages/decks/ROADMAP.md`
(same pattern `pages-home/index.html`'s footer already uses).

## Design tokens — "Planos"

Every Planos page (see the table at the top) and the homepage share this token block so the whole hub reads as
one system even though there is no shared CSS file (each HTML is standalone by
design — see `ROADMAP.md`'s "fuente de verdad" note on why: a deck must survive
being opened as a lone file, emailed, or archived, with zero broken references).
Copy this verbatim into a new deck's `:root`, then only add deck-local classes.

```css
:root {
  --paper: #e8ecf1;
  --paper-2: #dee5ed;
  --surface: #f5f8fb;
  --surface-2: #ffffff;
  --ink: #172236;
  --ink-soft: #4a5873;
  --ink-faint: #5e6e88;
  --line: rgba(23, 34, 54, 0.14);
  --line-soft: rgba(23, 34, 54, 0.08);
  --blue: #1e56a8; /* el plan / el sistema */
  --blue-2: #2f72ce;
  --blue-wash: rgba(30, 86, 168, 0.08);
  --blue-solid: #1e56a8; /* white-text fills — fixed, does NOT change in dark mode */
  --signal: #c2410c; /* la corrección / lo que requiere atención humana */
  --signal-2: #ea580c;
  --signal-wash: rgba(194, 65, 12, 0.09);
  --signal-solid: #9a3412; /* white-text fills — fixed, does NOT change in dark mode */
  --agent: #6d28d9; /* el agente de IA operando dentro del plan */
  --agent-wash: rgba(109, 40, 217, 0.08);
  --agent-solid: #6d28d9; /* white-text fills — fixed, does NOT change in dark mode */
  --good: #15803d;
  --warn: #b45309;
  --font-display: 'Iowan Old Style', 'Palatino Linotype', Palatino, 'Book Antiqua', Georgia, serif;
  --font-body:
    -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', system-ui, sans-serif;
  --font-mono:
    ui-monospace, 'SF Mono', 'JetBrains Mono', 'Cascadia Code', Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) {
  :root {
    --paper: #0b1220;
    --paper-2: #0e1626;
    --surface: #121b2e;
    --surface-2: #16213a;
    --ink: #e4e9f2;
    --ink-soft: #9fb0c9;
    --ink-faint: #7e8caa;
    --line: rgba(160, 180, 210, 0.16);
    --line-soft: rgba(160, 180, 210, 0.09);
    --blue: #6fa8ff;
    --blue-2: #8cbbff;
    --blue-wash: rgba(111, 168, 255, 0.11);
    --signal: #fb923c;
    --signal-2: #fdba74;
    --signal-wash: rgba(251, 146, 60, 0.12);
    --agent: #c4b5fd;
    --agent-wash: rgba(196, 181, 253, 0.12);
    --good: #4ade80;
    --warn: #fbbf24;
  }
}
```

Both `flujo-mockups.es.html` and `pages-home/index.html` also carry an explicit
`:root[data-theme="light"]` / `:root[data-theme="dark"]` override pair (same
values as above) so a manual theme-toggle button wins over the OS preference in
both directions — copy that block too, not just the media query.

**The `-solid` tokens never get redeclared in the dark overrides — that's the
point.** `--blue`/`--signal`/`--agent` lighten in dark mode (correct for links
and body text on the dark paper), but that same lighter value drops white-text
solid fills (chat bubbles, `::selection`, filled buttons) below WCAG AA
contrast. Any
component that puts white text on a solid `--blue`/`--signal`/`--agent`
background must use the matching `-solid` variant instead, which stays fixed
across both themes precisely so it never needs a dark-mode override.

**Why "Planos" (blueprints) as the brand**: the whole repo's Critical Rule #2 is
"plan before coding" — every skill produces a written plan before it produces
code (an impl plan, a `master-design-plan.md`, an epic breakdown). The visual
language literalizes that: architect's paper, ink, a blue plan-line, and a rust
"signal" mark for whatever still needs a human decision. The third color,
`--agent`, is the one thing this hub's palette has that a real blueprint
wouldn't — it marks where the AI agent is the one holding the pencil.

**Why zero external requests, not even Google Fonts**: a deck is meant to
survive being opened as a lone file offline, years from now, with no
dependency resolution. System font stacks only.

## Shared JS pattern (copy, don't import — no shared file by design)

Every deck ships the same three self-contained IIFEs: theme toggle (reads/sets
`data-theme` on `<html>`, respects `prefers-color-scheme` and
`prefers-reduced-motion`), a hero reveal animation, and an `IntersectionObserver`
scroll-reveal for `.r` elements. See `flujo-mockups.es.html`'s closing
`<script>` block for the reference implementation — copy it verbatim into new
decks and only touch the DOM ids it targets if a deck's hero markup differs.
