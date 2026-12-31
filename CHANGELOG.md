# Changelog

All notable changes to this boilerplate are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased: less friction in the installer, found in a live install

Shared files are byte-identical with agentic-qa-boilerplate.

### Changed

- **Jira catalogs** (`cli/install.ts`): `Skip` is now the default and recommended option, and the card says to choose the UPEX catalog for a UPEX project.
- **Engram**: the preflight no longer warns when Engram is not installed. An installed Engram older than 3.0 still warns, and the install and memory wiring are unchanged.
- **Git strategy names** now say what each one does; the stored slugs do not change.
- **Final summary** (`cli/install.ts`, `cli/lib/wrap-up.ts`): it no longer picks one agent over the others you selected, and it explains a partial MCP count: which servers are pending, what each is for and which variables it lacks.
- **Copy error**: the installer page has a one-click copy button on failed or warned steps, failure cards and error notices. It stays usable after a failure card is answered.

## Unreleased: the installer no longer pushes a repository with no commit

`bun setup` could create the GitHub repository and then fail the push with `src refspec main does not match any`, blaming a `pre-push` hook. Shared files are byte-identical with agentic-qa-boilerplate.

### Fixed

- **No commit, no push** (`cli/install.ts`, `cli/lib/git-state.ts`): the installer offers the first commit, and stops with the `git config` commands when git has no identity.
- **The error is classified** (`cli/lib/git-errors.ts`): a new `no-commits` class covers it, and a hook failure now says "probably" and shows what git printed.
- **`origin` handling**: repository names with dots work, the boilerplate's own repository is not taken as yours, and no repository is created when `origin` points at another host.

### Changed

- **The installer commits and pushes its own configuration** after asking.
- **Visibility**: `internal` is hidden for personal accounts, the private option warns about GitHub Free, and `git:policy setup` reports the plan's HTTP 403 on rulesets as a blocker.

## Unreleased: user-level skills install again with Copilot selected

`bun setup` passed its own agent ids to `skills add --global`. `copilot` is not one of the skills CLI's ids, so the CLI rejected the whole list and no user skill was installed.

### Fixed

- **Agent ids are mapped** (`cli/install.ts`): `copilot` becomes `github-copilot`, and `antigravity` becomes `antigravity` plus `antigravity-cli`. The installer's own ids do not change.
- **No agent, no global install**: the user-skills step is skipped instead of calling `skills add --global --yes` with no `--agent`, which can install into every agent.
- **The real error is shown**: an `Invalid agents: ...` line is no longer replaced by the truncated list of valid ones.
- **Failed user skills are retried** by the next `bun setup`. After `bun sync`, run it to install the ones that failed.

## Unreleased: the installer page opens in front, and the 10-second notice no longer reads as a failure

An agent running the `--ui` installer could read "no page connected within 10 s" as an error, kill the server and fall back to a non-interactive run. Shared files are byte-identical with agentic-qa-boilerplate.

### Changed

- **The Orca tab is revealed** (`cli/lib/ui/open-browser.ts`): `orca tab create` now passes `--focus`, so the page no longer opens behind the visible tab.
- **The 10-second notice is informational** (`installer-run.ts`, `updater-run.ts`, ES and EN): it says the process is still waiting for the user and must not be killed or switched to `--non-interactive` (`--auto` for `bun sync`).

## Unreleased: Windows SSL auto-recovery and honest git failure messages

A `git push` that failed on an HTTPS certificate was reported as a failing `pre-push` hook that had never run. Shared files are byte-identical with agentic-qa-boilerplate.

### Changed

- **Git failures are classified** (`cli/lib/git-errors.ts`): certificate, revocation, credentials,
  `workflow` scope, rejected ref, network, timeout and hook each get their own message. A hook is
  blamed only when a hook stopped the push.
- **Windows retries with `schannel`** on a certificate failure (push and `ls-remote`): on success the
  setting is saved for the repository, inherited by the rest of the run through `GIT_CONFIG_*`, and
  offered as a global setting only in an interactive run. Verification is never turned off.
- **The preflight detects it first** (`bun setup` and `bun sync`), and a server whose certificate Bun
  does not trust is a warning about the certificate, not "GitHub does not answer".
- **`bun sync` shows why a clone failed** instead of a bare `CLONE_FAILED`.
- **A push that succeeded is no longer reported as failed** when the check against the remote could
  not run.
- **`INSTALLER.md` has a Windows SSL troubleshooting note.**

## Unreleased: installer git-strategy preview and per-OS install hints

Shared installer upgrades ported from agentic-qa-boilerplate #192 (byte-identical shared files).

### Changed

- **The page renders `<br>` as a line break everywhere** (`cli/lib/ui/page/markup.js`): ask titles,
  answers and phase titles go through the same limited markup instead of showing literal tags.
- **The git strategy question shows an animated branch graph beside the options** for every
  strategy (branches, local and remote commits, pull requests, promotions, tags, and the path of a
  change), in Spanish and English, light and dark, with arrow-key navigation,
  `prefers-reduced-motion` and a stacked layout on narrow windows.
- **Every install hint names the command of the OS it runs on** (`cli/lib/os-hints.ts`: `brew` on
  macOS, `winget` on Windows, the distro package on Linux; Engram from its own installation guide),
  in the preflight, the missing-tools report and the closing steps.

## Unreleased: remote MCP with OAuth by default, Supabase and n8n become opt-in

Owner decisions D1, D4 and D5 of the MCP auth audit (503).

### Changed

- **Supabase and n8n are no longer boilerplate defaults.** `.mcp.json`, `opencode.jsonc`,
  `.codex/config.toml` and `.pi/mcp.json` ship only `context7`. A project that chooses Supabase or
  n8n connects the provider's **remote MCP** once per machine and signs in with the browser
  (`https://mcp.supabase.com/mcp`, and the MCP built into the project's own n8n instance); the
  commands per harness are in `INSTALLER.md` ("Remote MCPs a project opts into") and
  `cli/lib/harness-level-mcps.ts` (`OPT_IN_REMOTE_MCPS`). A project that already declares the old
  stdio servers keeps them: the updater leaves its MCP files alone and says the servers moved.
- **`SUPABASE_ACCESS_TOKEN` is never asked.** The installer and `setup:doctor` stop requesting it:
  the MCP uses OAuth and the Supabase CLI uses `supabase login`. It stays in `.env.example`,
  commented, as an optional scoped secret for a CI job or headless session that runs the CLI
  against a remote project.
- **The installer asks which database the project uses** (Supabase, another Postgres, none) and
  writes `stack.database`. Supabase variables (`NEXT_PUBLIC_SUPABASE_*`, `SUPABASE_*`), the Supabase
  closing guidance and the doctor's pending credentials follow that answer; `N8N_*` follow a project
  that declares an n8n server. The shipped seed is now provider-neutral (`stack.database` says `none`), so
  a non-interactive install has no Supabase: it is chosen in the installer or with
  `bun run agents:setup --stack`.
- **`CORE_ALWAYS_PATHS` (`middleware.ts`, `supabase/migrations/**`) is opt-in with the Supabase
  choice.** `git:policy setup` adds them to the starter test evidence only when
  `stack.database.provider` is `supabase`; any other project gets the source-directory paths alone.

### Added

- **A "why we ask" line per variable.** `VarSpec.why` carries one short plain sentence for each
  value the installer asks and each opt-in variable; the installer shows it under the question and
  `INSTALLER.md` lists them.
- **MCP manifest and drift check (boilerplate maintenance only).** `packages/mcp-manifest/` holds
  one manifest of the shipped, opt-in and harness-level servers and the variables asked, and a check
  (`bun packages/mcp-manifest/check.ts`, run in `.github/workflows/ci.yml`) that fails when the four
  MCP files, `MCP_SERVER_SECRETS`, `CANONICAL_MCPS`, the harness-level lists, the variable manifest,
  `.env.example`, the doctor or `INSTALLER.md` disagree with it. It never reaches a project: the
  scaffold prunes `packages/` and `ci.yml`, no updater component delivers either, the installer does
  not read it, and the boundary test (`packages/create-agentic-dev/tests/mcp-manifest-boundary.test.ts`,
  an install dry run) and every consumer-fixture leg assert it.

## Unreleased: CI on `main` runs green again

### Fixed

- **The Oxlint config test reads the same output everywhere.** Oxlint drops its summary line and
  switches formatter when it detects an AI agent session (`CLAUDECODE`, `AI_AGENT` and about a dozen
  more markers), so "a clean feature is silent" passed in an agent session and failed in CI on
  `Found 0 warnings and 0 errors.`. `scripts/oxlint-config.test.ts` now runs Oxlint with
  `--format=json` and asserts on the diagnostic codes: a clean file has none and exits 0.
- **A synced dependency lands in sorted order.** `bun sync` appended a new upstream dependency at the
  end of `devDependencies`, so a project whose section was sorted failed `jsonc/sort-keys` right after
  the sync (the `legacy-updater` consumer leg caught it on `oxlint`). A dependency section already in
  ascending order now gets each new key at its sorted position; a hand-ordered one, `scripts` and
  `lint-staged` keep today's append at the end, and existing keys never move.
- **The installer manifest lists `agent-orchestration`.** The user-level skill was added to
  `cli/install.ts` without regenerating `packages/create-agentic-dev/src/installer-manifest.json`, so
  the package's manifest test failed. CI never showed it, because the step before it stopped the job.

## Unreleased: the lock reaches upstream HEAD, and a new `project.yaml` block lands after one blank line

### Fixed

- **`templateCommit` advances.** A component that had nothing to sync kept its old cursor in
  `.template/boilerplate.lock.json`, and `templateCommit` waits for every component, so it stayed at
  the first sync for good. Now `bun sync` moves the cursor of a component already identical to
  upstream to HEAD, provided `computeDelta` walked it and its cursor is an ancestor of HEAD (the QA
  boilerplate's fix, plus those two guards). A re-run at the same head also heals a lock left behind;
  once every cursor is at HEAD, a run with nothing to apply leaves the lock byte-identical.
- **No more false "project edit overwritten" rows.** A component held back by an unconfirmed deletion
  keeps its cursor while its other files sync. The next run compared those files with the copy at
  that old cursor and reported them as project edits. A local copy equal to any upstream release of
  the path since the cursor is now treated as a lag, and the check runs one `git log --raw` per
  component.
- **An upstream deletion no longer holds a component back forever.** Answering "keep" in an
  interactive `bun sync` settles the deletion: the file stays, the component advances, and later
  syncs stop offering it. In `--auto`, a deleted file whose copy matches no upstream release is the
  project's own content, so it is kept and the component advances. An unedited copy still waits for
  a person. Each kept file gets an informational parity row.
- **The held-back row says why.** It lists, per component, the deletions waiting for an answer and
  the skipped or failed files (three paths and a count), and how to release a deletion.
- **One blank line before an inserted `project.yaml` block.** A top-level block appended at the end
  of the file came after two blank lines, which fails `style/no-multiple-empty-lines`. It now gets
  exactly one, or none when the file already ends with one; a file without a final newline gets the
  newline first. Nested keys never get a blank line and go before a top-level block placed at the
  same spot, and `applyInsertions` refuses a plan whose inserted key does not land at its path.
- `computeDelta` reads `git log` with a 256 MB buffer. With the default, a long-stale cursor
  could overflow it and silently drop the deletions of a component.

## Unreleased: hooks follow their inputs, a tolerant prepare is recognized, a broken override warns, a broad project row can yield

### Added

- **`checks.hooks.scope: full | staged`** in `.agents/project.yaml` (default `full`, byte for byte as
  before). With `staged`, `.husky/framework-gates.sh` runs `types:check`, `vars:check` and
  `skills:check` only when the staged files touch their inputs, and each pre-push gate only when the
  files of the push range do (the range comes from the refs git writes on stdin, which the hook hands
  back to any later project gate). The tooling, `.agents/`, `package.json`, the lockfile and
  `.gitignore` count for every gate, so a content-only change skips them and the hook names what it
  skipped. No readable refs or a git error runs everything; an unknown value warns and runs everything.
  Shared with the QA boilerplate.
- **An `Unless` column in the "Project context skills" table** of `agent-project.md`: backticked section
  ids or project-skill slugs. When one of those rows fires on the same prompt, the row does not route,
  unless the prompt names the skill or a `ROUTE-SCOPE:` line names its id. A four-column table routes
  as before. `instructions:check` fails an unknown id, a row that names itself and a row with more cells
  than its header.
- **`PERSONALITY OVERRIDE IGNORED:`**: when `.agents/personality-override.md` exists but is unusable, the
  prompt hook keeps the default contract and adds this line after the identity line, naming the reason.
  `agents:compat:check` still fails on it, and the pre-commit cross-harness gate now runs when the file
  is staged.

### Changed

- **A tolerant `prepare` or `setup` is recognized.** Steps split on `&&` and `;`, and a trailing
  `|| true` or `|| :` still counts as the step (`|| exit 0` does not). When the app's script already runs
  every upstream step, `--adopt` reports it as kept without a proposal and without blocking, a plain
  `bun sync` keeps and records it instead of warning on every run, and the parity row says
  `keep project`. A partial match proposes the app's command verbatim plus the missing steps.

## Unreleased: MCP parity records what a relay cannot carry, and local-only scans headers and urls

### Added

- **`checks.mcp_parity.unrelayed: { <host>: [<server ids>] }`** records the canonical servers a relay host
  cannot carry (an http server, one disabled in the canonical file, or one that takes a value from the
  host, which the launcher does not expand). Each one is left out of the set comparison and warned by
  name on every run. An unknown id, an id the relay host declares, a relayable stdio server, or a host
  without a relay fails and names the key. With `.mcp.json` absent (CI) an id is warned as unverified.

### Changed

- **A Pi relay entry may carry `enabled`.** `enabled: false` passes with a warning naming the server; a
  non-boolean value fails; an entry whose id the canonical file lacks still fails as before.
- **`local-only` scans every committed MCP entry for literal credentials**, not only secret-named env
  keys: header values (`headers`, Codex `http_headers`, a `--header` in args), url userinfo, secret or
  token-shaped query, fragment and matrix parameters and path segments (also when the url's host is a
  variable), secret flags in args, token-shaped env values and
  any other secret-named key such as OpenCode `oauth.clientSecret`. Findings name the server and the
  key, never the value. With no `checks:` block, or under `strict`, the output is unchanged.

## Unreleased: a project can scope MCP parity, vars:check and docs:check

### Added

- **`checks:` in `.agents/project.yaml`** lets an adopted app get three gates green without hiding real
  defects. Absent or empty, every gate is byte for byte as before, and the boilerplate keeps the defaults.
  - `checks.mcp_parity.mode: local-only`: the canonical `.mcp.json` is a per-machine file holding literal
    values. A committed `.gitignore` must ignore it, its local runner is not compared against the pinned
    shape, a committed host may hold no literal secret-named value, and an absent file (CI, a fresh clone)
    skips the set and the env contract with a warning while the committed hosts are still checked.
  - `checks.mcp_parity.relay: { pi: [<command>, <launcher>] }`: a Pi entry that is exactly that prefix
    plus its own server id is a relay to the canonical entry; the launcher must be repo-relative and
    tracked, and the relayed entry must be an enabled stdio server with literal values.
  - `checks.vars_check.skip_paths`: globs of project-owned folders with their own `{{...}}` syntax, where
    an undeclared bare `{{NAME}}` is ignored and counted in one INFO line.
  - `checks.docs_check.include` / `exclude`: globs that scope the doc pages `docs:check` scans; the
    agent-facing markdown, the roster, the contracts and the `AGENTS.md` script check stay unscoped.
  - A malformed value, a glob that matches nothing, or a skip path over the framework surface fails the
    gate that owns the key. Every new MCP message passes the same secret masking as the rest.

## Unreleased: a project can replace the per-prompt output contract

### Added

- **`.agents/personality-override.md`** replaces the `OUTPUT CONTRACT` line the prompt hook injects on
  every turn, on every harness. The text goes in as one line (CRLF, BOM and line breaks collapsed), at
  most 2048 bytes; the identity, `ORCA:`, warning and `ROUTE:` lines are unchanged. Without the file the
  contract stays byte for byte. An empty, oversized or symlinked file, or one that starts with a prefix
  of the hook's own lines, is ignored, and `agents:compat:check` names why. `bun sync` never ships the
  file, and `--adopt` re-includes it when the app's `.gitignore` hides `.agents/*`.

## Unreleased: secret values never reach the compatibility output or the parity prompt

### Security

- **`agents:compat:check`, `setup:doctor` and `bun sync` no longer print or save MCP config values.**
  On an app whose `.mcp.json` held literal tokens, the MCP-parity errors printed them and the saved
  `.agents/prompts/parity-plan.md` carried them from a diff of the file. Every value is now masked as
  `<redacted>` (or the `${VAR}` it references) while the key names stay: the parity errors name the
  keys whose values differ, parser errors no longer quote the offending token, and every diff, parity
  row, interactive sync diff and page event goes through `cli/lib/ui/redaction.ts`. The primary layer is
  exact: the values the repo's MCP configs and `.env*` files hold are masked wherever they appear; a
  pattern net catches secret-named keys and flags, URL credentials and token-shaped strings.
  Shared with the QA boilerplate. Rotate any token an earlier run printed.

## Unreleased: GUARD and `--adopt` fit an app that has no `src/`

### Fixed

- **GUARD reads the app's import aliases** from `compilerOptions.paths` in `tsconfig.json` instead of
  assuming `@/` is `src/` (still the default when the app declares no `@/*`). `settings.guard.aliases`
  overrides them, and a layer glob that names one file (`lib/supabase.ts`) now matches its
  extensionless imports. Before, an app whose `@/` is the repo root got no GUARD report at all.
- **`--adopt` re-includes each delivered path the app's `.gitignore` hides**, one line per path
  (`!/.agents/hooks/`, `!/.agents/project.schema.yaml`, `!/.env.schema`, ...), instead of
  `!/.agents/**`, which un-ignored the app's own run state under `.agents/`. The probes now cover the
  hooks, the store's top-level files and the `.env*.schema` files, a block from an earlier adoption
  gets only its missing lines, and a delivered path still hidden afterwards is a blocking row (one per
  rule, tracked files skipped) that `--dry-run` shows too.
- **The GUARD manifest takes its features root from `.agents/project.yaml`**
  (`stack.conventions.features_root`, relative to `stack.app_root`, default `src/features`), and the
  pre-commit freshness gate runs on any staged TypeScript file, the manifest or the yaml instead of
  matching `src/features/`, so an app with its features elsewhere keeps R4 checked.

## Unreleased: the orchestration doctrine moves to the user-level skill `agent-orchestration`

### Changed

- **Fleet orchestration is a user-level skill now** (ADR-0025). `bun setup` installs
  `agent-orchestration` from `upex-galaxy/agentic-user-skills`, `bun sync` keeps it current, and
  `bun run setup:doctor` shows whether it is installed. The router, the `orca` CLI mapping and every
  workflow skill cite it by name.
- **This repo keeps only its own parts**, in `agentic-dev-core/references/`: `fleet-launch-seam.md`
  (how `sprint-development`, `autonomous-delivery` and `product-management` hand work to a fleet),
  `fleet-provisioning.md` (what a fresh worktree lacks, `worktree:provision`, the `orca.yaml` hooks)
  and `fleet-project-profile.md` (profile keys, routines, identity, conductor-only operations,
  `ROUTE-SCOPE`, the `COMMON.md` fill-ins). The unattended split is
  `autonomous-delivery/references/worker-dispatch.md`.

### Removed

- **`.agents/skills/orca-orchestration/` keeps only a transition stub** `SKILL.md` that says
  "renamed, load agent-orchestration". `bun sync` deletes the other twenty files downstream
  (`RETIRED_ORCHESTRATION_FILES`, each backed up first). The `orca-orchestration` deck is gone; its
  card points at the user skill's published deck.

## Unreleased — Oxlint at commit, ESLint as the gate, GUARD rules default to `error`

### Changed

- **Pre-commit runs Oxlint** on staged code (well under a second) with the `guard` plugin, the `cli/` import closure and the size limits. ESLint stays the gate in `lint:check`, `repo:check`, `pre-push` and CI. ADR-0024.
- **GUARD rules now default to `error`** (`GUARD_ENFORCEMENT_LEVEL`, mirrored in `guard-manifest.ts` and `.oxlintrc.base.json`). A project that needs time lowers a rule in its own `eslint.config.js` and `.oxlintrc.json`.
- **`ts/no-unnecessary-type-assertion` is off under `cli/`** (in `CLI_IMPORT_CLOSURE`), the host-dependent disable directives are gone, and `bun run guard:example:check` skips with a note when `packages/guard-example` is absent (it ships with the boilerplate only; a synced project had a script that always failed).
- **New synced files** `guard-eslint-plugin.js` and `.oxlintrc.base.json`; `.oxlintrc.json` is delivered once when missing. `bun sync` installs nothing, so its report now says to run `bun install` and to switch `lint-staged` to `oxlint -c .oxlintrc.json`. `agents:compat:check` fails when `.oxlintrc.json` does not extend the base. An adopted app runs no Oxlint.

## Unreleased — `bun sync` updates the community skills; user-level skills portal

### Added

- **`bun sync` closes with `bunx skills update`** for the skills `cli/install.ts` ships: `-g` for `USER_LEVEL_SKILLS`, `-p` for `PROJECT_LEVEL_SKILLS` (now exported), only the names the skills CLI reports as installed and tracked from the same source. A skill installed as a development symlink is skipped (an update would replace the link with a copy), each project skill is backed up to `.backups/` first, and a failure is a warning that never changes the exit code. Opt out with `--no-skills-update` or `UPEX_SKIP_SKILLS_UPDATE=1`. Logic and the measured CLI behaviour: `cli/lib/user-skills-update.ts` (shared with the QA boilerplate); docs: `INSTALLER.md`, Community skills update.
- **`packages/decks/user-level-skills/`, a portal deck** for the user-level skills: what each one does, who loads it, and a link to the deck every skill in `upex-galaxy/agentic-user-skills` now ships in its folder. `pages.yml` copies those decks to `/decks/user-level-skills/<name>/` on deploy. `agentic-dev-onboard` lists the portal and the per-skill deck path.

## 2026-11-02 — `.agents/project.yaml` is values only; Sonnet workers at medium

### Changed

- **`.agents/project.yaml` carries values only** (ADR-0021). Claude Code imports it into every
  session start, and most of its 28 138 B were comments; the maintainer copy is now one sentinel
  line plus values. Every explanatory comment lives in `.agents/project.schema.yaml`, written there
  by hand.
- **`bun run agents:schema` syncs values, not text.** It splices the maintainer's methodology values
  into the schema's commented skeleton (identity blanked, the git-strategy safety values substituted)
  and leaves every comment in place; `agents:schema:check` requires a fixpoint and refuses a key on
  one side only, by path.
- **Seeding and `bun sync` write values only.** The installer, `agents:setup --reseed`, the adoption
  flow and the scaffolder seed a comment-free yaml with a three-line header; `bun sync` inserts a
  missing key without its comment block, and the `# NEW in <release>` marker is gone. `agents:setup`
  reads each field's help from the schema.
- **`bun sync` and `setup:doctor` list changed defaults.** Each methodology value a project changed
  from upstream's default is reported as `<path>: yours <x>, upstream default <y>` and left as it is;
  identity, git-strategy and the project's own configuration blocks (`updater`, `secrets`, `stack`,
  `harnesses`, `external_consumers`, `testing.automation_identity`) are excluded.
- **The schema's leak gate also catches a bare project name, project key or host label** typed into a
  schema comment, and a value sync keeps the comment on a key's own line.
- **Orca workers default to `claude-sonnet-5-5` at `medium` effort**; one `model_overrides` entry
  sends security, auth, migration, rollback and architecture topics to `claude-opus-5-5` at `high`.
  The built-in Explore subagent runs on Haiku 5.5 at low effort (`.claude/agents/Explore.md`).

## 2026-11-01 — The prompt hook ignores what the harness injected

### Fixed

- **A hand-back wrapped in system reminders no longer routes.** The prompt hook treats a prompt
  made only of harness blocks (`<system-reminder>`, `<tools-used-before-summary>`, the
  `[SYSTEM NOTIFICATION - NOT USER INPUT]` preamble, `<task-notification>`) as a notification: no
  `ROUTE:` lines, no route-state write, no role change. A human prompt that carries a reminder
  still routes, on the human's text only.
- **The fleet token counts only at the start of the task text** (after the last `=== TASK ===`,
  else the prompt's start, harness blocks removed). A prompt that quotes
  `/<skill> <label> fleet worker` mid-sentence, or a subagent report that does, no longer marks the
  session the human types into as launched for the rest of the session.

## 2026-10-30 — Who asks the human, worker names with the handle, permission mode per tier

### Changed

- **Only the session the human types into asks the human.** A session launched by another
  session (its prompt carries `/<skill> <label> fleet worker`) never uses the question tool,
  an `mkd` deck or the sweep: its errors, blockers and escalations go to its launcher, which
  relays (`agentic-dev-core/references/decision-elicitation-doctrine.md` §0, `AGENTS.md` §2).
  Exception: the human typed the request into that session, or its brief grants it in writing.
- **The prompt hook's `ORCA:` line follows the session's role**: a launched session is told to
  report to its launcher, every other session to ask the human directly. A harness task
  notification (`<task-notification>`) no longer produces `ROUTE:` lines.
- **A worker has one name, `<label>--<handle>`**, for its session, its Orca tab, the roster and the
  `Session:` trailer. On Claude Code the hook composes it, so a Claude launch line no longer
  carries `-n`; the worker renames its own tab as its first action.
- **Permission mode per tier**: conductor `auto`, worker `bypass`, subagent `inherit`, translated
  per harness in `orca-orchestration/references/orca-machine-setup.md` §3.1. The old advice to add
  `--permission-mode auto` to a worker's default arguments is gone (`auto` pauses and prompts after
  repeated blocks). Decision and accepted risk: ADR-0020.
- **`bun sync` marks an inserted `project.yaml` key `upstream default`** when it arrives with a
  value, `unset` only when it is empty.

### Added

- `orchestration:` keys `conductor_model`, `conductor_effort`, `subagent_model`,
  `permission_modes` and `model_overrides`; `default_model` now ships a full model id. A project
  that already has an `orchestration:` block gets the new keys by running `bun sync`
  interactively (with `--auto` they are listed, not inserted). An existing value is never changed.

## 2026-10-11 — `bun sync` and `bun setup` are the command names

### Changed

- **The updater is `bun sync`**, a new `sync` script. `up` stays as a hidden alias running the
  same updater, so a project whose `package.json` only has `up` runs `bun up` (or
  `bun run up`) ONCE: the `scripts` key sync adds `sync`, and the run prints one line naming
  the new command. From then on, `bun sync`. Docs and messages no longer teach `up`.
- **The installer is taught as `bun setup`** (the script name `setup` is unchanged; Bun runs a
  package script without `run` when no built-in command shares its name). The scaffolder's
  final hints print `bun setup` when `--no-setup` skipped it, and `bun sync` for later updates.
- **Deck files are `how-it-works.es.html`**, the English name the QA boilerplate already uses:
  every `packages/decks/<skill>/como-funciona.es.html` was renamed and its links fixed.
- Entries below this one keep the names that were current when they were written.

## 2026-10-06 — The skill registry no longer depends on the machine

### Fixed

- **`bun run skills:registry` skips skill folders git ignores**, with the same
  `git check-ignore` rule `docs:check` applies. A machine with community skills
  installed in `.agents/skills/` but gitignored used to write their compact
  rules, with links relative to folders the commit does not carry, into the
  committed `REGISTRY.md`: `docs:check` then failed on those dead links on
  every push, and `skills:registry:check` gave a different answer per machine.
  Outside a git work tree every skill on disk is still indexed.
- **Downstream workaround can go.** A project that added
  `scripts/build-skill-registry.ts` to `updater.protected_paths` in
  `.agents/project.yaml` to keep a local copy of this skip can remove that
  entry once `bun run up` delivers this version, then run
  `bun run skills:registry`.

## 2026-10-05 — The agent reads the sections it is routed to

Fewer `ROUTE:` lines per prompt, each saying when to read it, one reminder on
Claude Code, and a `bun run up` that delivers the hook groups the compat check
requires (ADR-0018, owner decision B11).

### Changed

- **At most three binding `ROUTE:` lines per prompt**, ranked by how strongly
  the prompt calls for each section; the rest share one `ROUTE-OPTIONAL:`
  line. A dispatched worker's prompt routed seven sections before and three
  now: the hook classifies a prompt's `ROUTE-SCOPE:` sentence, else the task
  block after an orchestrator preamble, and blanks absolute paths outside the
  checkout.
- **The cue names size and moment**: `ROUTE: read <file> (<id>, <n> lines)
  before acting on this prompt`. The LOAD PROTOCOL in `AGENTS.md` names the
  three lines.
- **The router eval scores binding recall** (an expected section kept on a
  binding line, floor 90%); `instructions:audit` counts reminders and optional
  lines.
- **The `hooks` of `.claude/settings.json` only grow, like its permission
  lists**: an upstream hook command the project lacks under the same event and
  matcher is appended as a new group after the project's own, after a backup,
  and BEFORE the compatibility check. A command the project does not want goes
  in `updater.declined_hooks`; one whose script the project lacks is skipped
  and reported. A key repeated by a git auto-merge is folded, not lost, and a
  downstream compat error for a missing hook group names the fix: run
  `bun run up`.

### Added

- **`ROUTE-PENDING:` on Claude Code**: a `PostToolUse` hook re-surfaces a
  routed section still unread, once per prompt.
- **`ROUTE-SCOPE: <section ids>`** closes every worker launch prompt
  (`orca-orchestration`), and the worker contract gains rule 15: resolve the
  `ROUTE:` lines before the brief.

## 2026-10-05 — Documentation contracts: a page that describes the code changes with it

A code region a page describes now names that page, and a push that changes
the region without it is blocked (ADR-0017, owner decision B15).

### Added

- **`LINT.IfChange(label)` / `LINT.ThenChange(pages)` region markers** on the
  code the docs describe in prose: harness selection, MCP parity, the MCP
  `.env` loader and the instruction locks. `scripts/lint-doc-contracts.ts`
  blocks a push or a PR that changes a marked region without every page it
  names, unless a commit carries `Docs-Checked: <label> <reason>`; at commit
  time it only warns. The structural lint (balanced markers, unique labels,
  targets on disk) runs inside `docs:check`. Maintainers only: a downstream
  project prints one line and is never blocked.
- **Edit-time `DOCS:` line**: `.agents/hooks/doc-contracts.mjs`, a
  `PostToolUse` hook in Claude Code and Codex, names the pages the moment an
  edit lands inside a marked region (once per session per label). OpenCode
  relies on the gate.
- **Drift sweep** in the docs follow-through: a report-only step that greps the
  doc surface for prose describing the old behaviour, run only when a change
  touches `cli/`, `scripts/`, `.husky/` or the instruction files.

### Changed

- `docs:check` runs on every push; before, it ran in no hook.
- The docs follow-through triggers on behaviour changes too, not only on
  renames, and lists the decks and the Pages home.

## 2026-10-05 — Documentation catches up with the day's changes

### Changed

- **Critical Rule #1** names the `.env` loader's `--filter` as the MCP-config
  example instead of `${VAR}`, in the same words as the `agentic-dev-core`
  compact rule; its full text describes `bun run env:set` as schema-first.
- **Docs, decks, pages and skills** describe MCP parity, the doctor and
  `agents:compat:check` for the harnesses in use, the three instruction locks,
  the secrets-by-name flow (no secret value in a chat or an AI-run command
  line), the installer's current step numbers and the env schema files. The
  `testability-guide` strategy B renders the `.env` loader for local servers.

## 2026-10-05 — Open the agent directly: no launch script, no secret in its process

A harness opens as its own binary (`claude`, `opencode`, `codex`) or its
desktop app; nothing loads `.env` into the agent's process (ADR-0016, owner
decision B13; B3, a credential proxy, cancelled as superseded).

### Removed

- **The `claude`, `codex` and `opencode` package scripts** and the launcher
  they ran, with its test and the empty-overlay-key clean-up only it used.
- **The installer's launch-wrapper helper**; its closing step and the doctor's
  success box name the bare binaries.

### Changed

- **Stale shell values**: the launcher's refusal is gone; `bun run vars:env:check`
  still names an inherited value that shadows `.env` (names and lengths only).
- **Updater**: never re-adds the retired scripts and never deletes a project's
  copy, the launcher included (even under `--force`); the parity table reports
  each as removable, one informational row.
- **Docs, decks and skills**: launch lines use the bare binary; a command that
  needs a `.env` value runs through `bunx varlock run -- sh -c '...'`; a remote
  MCP server that takes its token from the harness environment should use
  OAuth instead.

## 2026-10-05 — No shell autoloader: secrets stay out of the shell

Each process loads its own config, so nothing exports `.env` into a shell the
AI uses (ADR-0015, owner decision B8).

### Removed

- **`.envrc`** and every direnv step: the installer's `direnv allow` offer and
  `INSTALL_SKIP_DIRENV`, the doctor's direnv check (its `direnv` JSON field and
  the `shell_hook` action type), the `direnv allow` step of
  `bun run worktree:provision` and its `.envrc.local` copy.

### Changed

- **`/acli` REST fallback**: the `curl` recipes run inside
  `bunx varlock run --`, which loads `.env` for that one process.
- **`.gitignore`** ignores `.envrc`, `.envrc.local` and `.direnv/`: a personal
  autoloader is never committed. The updater never delivers, watches or
  deletes `.envrc`.
- **Docs**: README, INSTALLER, `.env.example`, the orca-orchestration and
  testability-guide references describe per-process loading only.

## 2026-10-05 — Instructions keep their shape: router lock, eval gate, recall audit

Four pieces keep progressive disclosure (ADR-0009) from eroding, recorded as
ADR-0014 (owner decision B2, after agentic-qa #115).

### Added

- **Placement doctrine**: `agentic-dev-core/references/instructions-doctrine.md`,
  a four-question tree that says where a new sentence goes, and its §6
  procedure as the one sanctioned way to edit the instructions (carried to
  every executor by an `agentic-dev-core` compact rule).
- **Three locks in `bun run instructions:check`** (errors in the maintainers'
  copy, warnings in a project): the router table is frozen behind
  `<!-- router:lock <fingerprint> <ADR-NNNN> -->` and changes only with
  `--accept-router ADR-NNNN`; the labelled-prompt router eval runs on every
  call against its recall and precision floors (`scripts/lib/router-eval.ts`);
  every section ships complete (frontmatter, router row, labelled prompts, a
  row in the `.agents/instructions/README.md` sections table).
- **`bun run instructions:audit`**: how often the agent read a section the
  hook routed, from local Claude Code transcripts (names and counts only).

### Changed

- **Pre-commit**: `instructions:check` runs when the instructions change, not
  only inside `repo:check`.
- **`--adopt`**: drops upstream's router lock when it composes an app's
  `AGENTS.md`.

## 2026-10-05 — A project on one harness keeps only that harness's files

A project declares the harnesses it uses in `.agents/project.yaml`
(`harnesses: [claude]`), and every compatibility gate checks only those
(ADR-0013, after agentic-qa ADR-0012). The boilerplate itself still checks all
three.

### Added

- **`harnesses:`** (top level of `.agents/project.yaml`, `null` in the shipped
  schema): absent or `null` detects from the files present, where a harness is
  in use while ANY of its files exists. `cli/lib/harness-selection.ts` is the
  one answer every gate reads.
- **Installer**: the agent selection is written to `harnesses:` as a union
  (never shrinks), then the installer offers to delete the files of each
  harness left out; the default keeps them.

### Changed

- **`agents:compat:check`**: MCP parity, hook adapters, route re-arm and the
  Codex 32 KB cap bind only the harnesses in use; without Claude Code the
  canonical MCP set is the first declared harness's file and neither the
  `CLAUDE.md` shim nor the `.claude/skills` alias is required. One `NOTE:` per
  skipped harness. A missing MCP config of a harness in use now groups under
  MCP.
- **`setup:doctor`**: rows and pending actions only for the harnesses in use;
  the others read `not used`, and no action advises restoring their files.
- **`bun run up`**: the files of a harness not in use (its `docs/mcp/`
  template included) are neither delivered, watched nor reported; the
  `.claude/settings.json` permission merge runs only with Claude Code and the
  OpenCode deny-gap row only with OpenCode.
- **Tests**: the OpenCode plugin is imported dynamically, and the tests that
  read the OpenCode or Codex files skip when the checkout lacks them, so
  `types:check` and `bun run test` pass on a one-harness project.

## 2026-10-05 — Engram wired directly with `engram setup`; caveman no longer assumed

`bun run setup` wires Engram with the engram binary's own `engram setup
<agent>` instead of `gentle-ai install --preset minimal`, and the repo no
longer assumes or recommends the caveman communication-mode plugin.

### Changed

- **Engram without gentle-ai**: the installer detects `engram` (>= 3.0.0) and
  runs `engram setup <agent>` per selected agent (`--protocol=slim` on Claude
  Code), then offers to install the Engram Claude Code plugin (one confirm,
  skipped without a TTY, never fatal). gentle-ai's `minimal` preset was never
  "Engram only": it also carries the SDD skills, plus its own orchestrator
  instructions, hooks and telemetry in the user-level agent config. New
  `INSTALL_SKIP_ENGRAM` / `INSTALL_FORCE_ENGRAM`; `INSTALL_FORCE_AGENTS_SETUP`
  stays as an alias, and an installer state file written before this change
  still loads.
- **Critical Rule #11 rewritten in place**: concision comes from `AGENTS.md`
  §2 (Butler + PM Voice) and the user-level OUTPUT STYLE; no
  communication-mode plugin is assumed or recommended. The §2 LAYER SPLIT has
  two rows. The installer, `INSTALLER.md`, `docs/ai-personality.md`, the
  onboarding page and the behavioural-layer deck drop caveman.
- **Scaffolder manifest**: `willInstall.gentleAiSkills` is now
  `willInstall.engram`.

## 2026-10-05 — MCP servers read `.env` through a filtered loader; no plaintext credential copies

Every MCP server that needs `.env` values now starts through
`bunx -p varlock@<pin> varlock run --no-redact-stdout --inject vars --filter <its vars> -- <server>`
on Claude Code, OpenCode and Codex, so a desktop or natively launched harness
gets its credentials (from `.env` or the secret manager) with nothing copied to
disk, and each server sees only its own variables (ADR-0012).

### Changed

- **One filtered loader on every host**: `.mcp.json`, `opencode.jsonc`,
  `.codex/config.toml`; `agents:compat:check` treats the `--filter` as the
  server's dependency set and rejects a host-side reference beside it (warning
  downstream, naming the exact launch). context7 launches bare. The Supabase
  server receives `SUPABASE_ACCESS_TOKEN` only: it never read the URL or the
  publishable / secret key the old configs mapped into it.
- **`bun run harness:env` retires instead of generating**: the `.claude/settings.local.json`
  env block and `.auth/opencode/` copies are deleted when `.env` holds the same
  value, otherwise moved to `.auth/harness-env-backup/` and named. `setup`
  retires in Step 7d, `setup --variables` prints a restart notice, and
  `worktree:provision` derives nothing from `.env`.
- **`.envrc`** loads `.env` then `.env.local` (varlock's order) with
  `watch_file`, and is only for shell CLIs.

### Added

- **Sensitivity lint** in `bun run vars:schema:check` (so `repo:check` and the
  pre-commit gate): a key matching `SECRET_NAME_PATTERNS` without `@sensitive`
  in any schema varlock loads fails the gate, because `varlock load --agent`
  prints unmarked values in clear.
- **`setup:doctor` "Secret source"**: the provider, its overlay, the names it
  resolves from the vault, the manager CLI, and where vault values reach.

### Migration

Run `bun run harness:env` in the main checkout (and in each worktree) to retire
the old copies, then restart the agent session. A downstream project on the old
config shape gets one `agents:compat:check` warning per server naming the launch
to paste.

## 2026-10-05 — Secret manager as the advanced option

A team that keeps its secrets in a vault can point the env schema at it;
`.env` stays the default (ADR-0011, after agentic-qa #110).

### Added

- **Provider slot**: `.env.core.schema` imports `.env.provider.schema` when it
  exists. `bun run setup` (Step 7) asks where secrets live, `.env` first; the
  1Password choice writes the overlay with `op://` references, never values,
  and records `secrets:` in `.agents/project.yaml`.
  `INSTALL_SECRETS_PROVIDER` / `INSTALL_SECRETS_VAULT` for unattended runs.
- **`bun run setup:doctor`**: a "Secret source" section names the provider,
  the overlay and the vault item names.

### Changed

- **Critical Rule #1** takes its canonical wording: the committed
  `.env*.schema` files are readable, and the AI may write a non-sensitive value
  when asked.
- **Updater**: the OpenCode deny-gap paste block carries upstream allow / ask
  exceptions that follow a missing deny.

## 2026-10-05 — Projects receive upstream deny rules

`.claude/settings.json` is project-owned after delivery, so projects created
before the deny rules never got them.

### Added

- **`bun run up` and `--adopt`** append the upstream `permissions.deny`
  entries a project lacks (set union with `allow`, nothing removed or
  reordered).
- **`updater.declined_denies`** in `.agents/project.yaml`: exact entries a
  project refuses, per entry, so a later release's denies still arrive.
- **OpenCode**: `opencode.jsonc` stays write-free; the missing deny patterns
  become one parity row whose note is the JSONC block to paste.

## 2026-10-05 — varlock owns the env schema

varlock describes every variable once and validates `.env` against it
(ADR-0010, after agentic-qa ADR-0003 / ADR-0005).

### Added

- **`.env.core.schema`** (generated by `bun run vars:schema` from
  `cli/lib/variables-manifest.ts`, synced by the updater) and **`.env.schema`**
  (project-owned, delivered once). Every secret is `@sensitive`; no values.
- **`bun run vars:schema:check`** (pre-commit when relevant, `repo:check`): a
  stale core schema, a secret-looking key without `@sensitive`, or a pair that
  does not load through the pinned varlock fails.
- **Presence checks**: `bunx varlock load --agent` (redacted), a WARN-only
  pre-push run, the varlock action in CI and a doctor section.

### Changed

- **`bun run env:set`** refuses any key the schema marks `@sensitive` or does
  not declare; the manifest alone decides only when no schema exists.
- **`bun run vars:env:check`** compares inherited values with `.env` through
  varlock and requires every `.env.example` key to be declared by the schema.
- **Harness launch** went through `varlock run` behind a precedence preflight,
  replacing `dotenv-cli`. Superseded the same day: the launch scripts are
  retired (ADR-0016).

## 2026-10-05 — Credentials by name, never by value

Agents work with credentials without ever seeing a secret value.

### Changed

- **Critical Rule #1** becomes CREDENTIALS = BY NAME, NEVER BY VALUE: use a
  secret through its variable name, never open, print or paste a value, and
  leave a missing secret to the human. Full text and safe command shapes:
  `.agents/instructions/agent-critical-rules.md` §1 and
  `agentic-dev-core/references/secret-hygiene.md`.

### Added

- **Deny rules**: `.claude/settings.json` and `opencode.jsonc` refuse reads of
  `.env`, `.env.local`, `.env.*.local`, `.auth/**` and
  `.claude/settings.local.json`, plus `printenv`, bare `env` and
  `varlock printenv|reveal`. Codex keeps secrets out of its shell
  (`shell_environment_policy.inherit = "core"`).
- **`bun run env:set KEY=value`**: the one sanctioned agent write into `.env`,
  for non-sensitive keys only; prints names, never values.

## 2026-10-03 — Brownfield adoption: install the agentic layer into an existing app (updater 8.8)

An application that already has its own code, schema, CI and conventions can
now take the agentic layer without being overwritten (#80 to #91 and the
sweep PR that closes the wave). There are two install paths: a new project
starts with `bunx create-agentic-dev@latest <name>`, an existing app runs
`bunx create-agentic-dev@latest --adopt` from its repo root and then the
`project-adoption` skill. The install layer (the updater's `--adopt`) never
writes over what the app owns; the understanding layer (`project-adoption`)
reads the app, proposes one plan, and writes only agentic surfaces after
approval. v1 supports a Next.js app on the Postgres family that uses bun, one
app per adoption; the set is `V1_SUPPORTED` in `cli/lib/stack-descriptor.ts`.

### Added

- **Stack descriptor** (#81): the `stack:` block of `.agents/project.yaml`
  (app root, framework, package manager, script names, database layout and
  how a schema change lands, UI, hosting, CI, test runner, conventions),
  detected and written by `bun run agents:setup --stack`, validated and
  drift-checked by `bun run setup:doctor`. Owner: `cli/lib/stack-descriptor.ts`.
- **`--adopt` first-run policy in the updater** (#82): absent paths are
  delivered, identical ones marked seen, app-owned ones never written and
  protected through `updater.protected_paths`; `package.json` is append-only;
  app instructions are composed verbatim into `AGENTS.md` only on an explicit
  yes. Owner: `cli/lib/updater-adopt.ts` plus the `adopt` option of
  `runUpdate` (`cli/lib/updater-core.ts`).
- **Scaffolder `--adopt` and `--doctor --preflight`** (#86): a read-only
  preflight, then the template's updater run with `--adopt` from a temp
  directory. Owner: `packages/create-agentic-dev/`.
- **`project-adoption` skill** (#84): sealed analysis, one plan file waiting
  for approval, writes to agentic surfaces only, then the app's own build,
  lint, types and test compared against their baseline; mode `check` is a
  read-only drift report. Owner: `.agents/skills/project-adoption/`.
- **Tooling isolation** (#89): `tsconfig.tooling.json`,
  `eslint.config.tooling.mjs` and the `tooling:types:check` /
  `tooling:lint:check` scripts scope the tooling to `cli/` + `scripts/`; a
  foreign hook manager is detected and never replaced. Owners:
  `cli/lib/adopt-isolation.ts`, `cli/lib/hook-manager.ts`.
- **Greenfield guard for `project-bootstrap`** (#88): `bun run
  bootstrap:guard` refuses the base phases on an existing app and routes to
  `project-adoption`; the add-ons stay. Owner: `cli/lib/bootstrap-guard.ts`.
- **`design-system` mode `extract`** (#80): `DESIGN.md` written from the live
  theme, with provenance on every value and no change to app code. Owner:
  `.agents/skills/design-system/references/extract-from-code.md`.
- **DB change doctrine** (#88, owner decision OD4 = C): agents keep applying
  schema changes through the DB MCP, read the migration history first, and
  follow `stack.database.migrations_tool`; the adoption itself never touches
  a database. Owner:
  `.agents/skills/agentic-dev-core/references/db-change-doctrine.md`.
- **Decks**: `packages/decks/project-adoption/como-funciona.es.html` with its
  hub card, the `extract` band in the design-system deck, and the greenfield
  guard band in the project-bootstrap deck.

### Changed

- **Skills read the app's stack instead of greenfield literals**:
  `project-context` (#83), `project-foundation` Discovery-only and the
  business maps as an adopted app's product docs (#87), `sprint-development`
  and `autonomous-delivery` (#91), `agentic-dev-onboard`, `unit-testing` and
  `testability-guide` (#90). Stack skills are required at the step that
  needs them, and a DB-MCP mutation loads the Supabase skills first (#85).
- **`AGENTS.md`**: the `db` capability resolves from `stack.database`, `n8n`
  applies when `.mcp.json` declares it, `api:sync` is documented as writing
  `api/` at the repo root, and the PBI cache is pulled by scope on an adopted
  tracker (sweep PR). §5.5 documents `--adopt` and the tooling isolation.
- **Install paths named everywhere**: the "clone the full boilerplate" lines
  in `agentic-dev-core`, `git-flow-master`, `product-management`,
  `project-foundation`, `sprint-development` and `.context/README.md` now name
  the two install paths (sweep PR). `agentic-dev-core` → "Install model"
  carries the table.
- **Updater CLI version** `8.7` → `8.8` (`CLI_VERSION` in
  `cli/update-boilerplate.ts`).

### Fixed (dogfood: the adoption run on a copy of a real app, U18-12)

The wave was run end to end on a throwaway copy of an existing Next.js +
Supabase app; every defect it exposed is fixed here, and the measured
contract is ADR-0008 (`.context/ADR/ADR-0008-adoption-contract.md`).

- **The agentic store is versioned even when the app's `.gitignore` hid it**:
  `--adopt` re-includes `.agents/` in an appended block before the
  cross-harness migration runs, and the migration refuses, on any run, to
  untrack skills into a folder git ignores. Owner: `cli/lib/adopt-gitignore.ts`.
- **Nothing of the app is deleted or hidden**: a file at a path upstream
  retired is kept and protected; an upstream ignore line that matches files
  the app tracks is withheld; the tooling's own test files never reach an
  adopted app, the updater's self-update included.
- **The tooling gates judge only the tooling**: on an adopted repo every
  sync records what upstream owns under `scripts/` and `.agents/skills/`
  (`upstreamOwned` in the installer lock, `cli/lib/tooling-scope.ts`);
  `tooling:types:check` / `tooling:lint:check` (`scripts/tooling-check.ts`)
  and `skills:check` scope themselves to it; the app's preserved instruction
  text is not judged by Critical Rule #17; a retired variable name the app
  declares itself is a warning in `vars:env:check`.
- **The adoption commit passes the gates**: a pending instruction merge
  defers the alias instead of failing the compatibility check; the
  agent-context hook joins an app `.claude/settings.json` that has none;
  `.husky/pre-commit` runs lint-staged only where the project configures it;
  the post-sync gates of an adopted repo run the tooling's scope and are
  skipped on the `--adopt` run itself.
- **Framework skills the app had copied in by hand** are no longer frozen:
  they stay unprotected, upstream's copy is saved under
  `.agents/prompts/adopt-upstream/`, and `project-adoption` takes it on its
  own approval line.
- **Isolation snippets fit an app that keeps its own `scripts/`**: every app
  `tsconfig*.json` is analysed, upstream's files are excluded one by one, and
  an ESM flat ESLint config reads them from the installer lock; the agentic
  dot-directories are covered.
- **The stack block describes the app**: the adopt seed starts it as unknown,
  and detection prefers the app's own role scripts over the ones the tooling
  appended.

### Fixed (deferred from the dogfood, U18-14)

- **`lint-staged` changes reach every project**: the `package.json` sync kept
  string values only, so a glob mapped to an array of commands never
  travelled, greenfield included. A `lint-staged` value now moves through the
  delta and the kept-keys state as JSON text and is written back as the array
  it was. Owner: `getSection` in `cli/lib/updater-package.ts`.
- **Identity leaves follow the stack**: `bun run agents:setup --stack` fills
  `backend_stack`, `frontend_stack`, `db_type` and the two entry points where
  they are still null, from the `stack:` block and the router directories on
  disk, once an app exists; a filled leaf is never overwritten. Owner:
  `writeDerivedIdentity` in `cli/lib/stack-descriptor.ts`.
- **`setup:doctor` no longer asks an adopted app to delete its own variable**:
  a retired credential name the app declares above the tooling block of
  `.env.example` is listed as the app's, the rule `vars:env:check` applies.
- **An adopted app's skills run without a prompt**: the `--adopt` run creates
  the `permissions.allow` list an app `.claude/settings.json` lacks, with
  upstream's entries; greenfield and plain updates keep skipping that shape.
- **`repo:check` judges only the tooling on an adopted app**: it opens with
  `bun scripts/tooling-check.ts repo`, which runs `format:check`,
  `lint:check` and `types:check` unchanged on greenfield and the
  tooling-scoped lint and types checks, with no format leg, on an adopted
  app. `setup:doctor` names an adopted app whose `repo:check` predates it.

## 2026-10-03 — Docs hub and one deck per workflow skill; behaviour layer recorded (updater 8.7)

The human-docs wave that follows the parity wave (#52 to #77, and the portal
PR that closes it): every human surface was measured against the owners it
describes, rewritten where it had drifted, and the GitHub Pages hub now
carries a deck for every workflow skill. The catalog itself is
`.agents/skills/REGISTRY.md`; the deck backlog and its fold/drop decisions are
`packages/decks/ROADMAP.md`.

### Added

- **One deck per workflow skill** (#56, #58, #60 to #62, #67 to #74):
  `packages/decks/<skill>/como-funciona.es.html`, published under
  `/decks/<skill>/`. Category decks for the business context skills
  (`packages/decks/context-skills/`, #75) and the utility skills
  (`packages/decks/tooling/`, #76). The design-system deck now covers the token
  phase and the screen phase at its old URL (#77).
- **Start-here page on Pages**: `docs/onboarding.html`, rebuilt on the
  skill-plus-mode model (#64), is published as `/onboarding.html` by
  `.github/workflows/pages.yml`; `scripts/lint-docs.ts` resolves links to it
  through `PUBLISHED_FILES`.
- **Docs hub portal**: `packages/pages-home/index.html` links every deck that
  exists, grouped by section, plus a block for maintainers. `README.md`,
  `CONTEXT.md`, `INSTALLER.md`, `docs/README.md` and the `agentic-dev-onboard`
  skill link the hub root, and the onboard skill hands the user each skill's
  deck.
- **Deployed build stamp on `/qa`** (#54): the page `/testability-guide`
  generates shows the deployed short SHA at runtime
  (`data-testid="qa-build-sha"`), outside the idempotency snapshot.

### Changed

- **Doctrine settled before the decks quoted it** (#57, #63): push under
  `direct_push_to_protected: allowed` is standing authorization (Critical Rule
  #4); the AI may commission mockups through a design tool and a human
  ratifies them, never hand-authoring them (Rule #14); the live UI plus
  `DESIGN.md` tokens are the fidelity reference and the mockup is inspiration;
  every skill's `compatibility:` frontmatter names the three supported hosts.
- **Human docs refreshed** (#55, #59, #64 to #66): `docs/mcp/` and
  `docs/setup/` describe the committed servers, harness-level web search,
  OpenCode `{file:.auth/opencode/VAR}` files and the Codex `.env` loader; the
  multi-harness page (`packages/pages-home/harnesses.es.html`) is an evergreen
  behaviour page; `docs/methodology/` keeps only the dev-to-QA handoff and the
  dev side of Jira; the core decks drop dated stamps and edit history.
- **Deck convention** (`packages/decks/README.md`, #57): no dated stamp, count
  or version in a deck or on the hub; a deck names its owner files instead.
- **The behaviour layer** (recorded here; the change itself landed with the
  `capa-comportamental` deck): three layers govern chat output, each on one
  dimension. caveman owns word count, `AGENTS.md` §2 owns what is said and at
  what granularity, and the active user-level OUTPUT STYLE owns rendering and
  texture. Butler bullets use a colon separator, the headline punch is gone,
  and `.agents/hooks/personality-reinject.mjs` re-injects the output contract
  every turn on all three hosts (`AGENTS.md` §5.5 HOOK). `cli/install.ts`
  installs caveman with `--no-hooks` so the plugin's own hooks are the only
  copy. Narrative: `packages/decks/agentic-dev-core/capa-comportamental.es.html`
  and `docs/ai-personality.md`.

### Removed

- Docs pages for hosts outside the three-host contract (Copilot CLI, Gemini
  CLI, VS Code, the Gemini MCP template), the Xray setup guide and the
  early/mid/late-game QA methodology pages (#55, #64). They are
  `RETIRED_DOCS_FILES` in `cli/update-boilerplate.ts`, so `bun run up` removes
  them downstream instead of holding the `docs` component back.

### Fixed

- The registry carries every authored compact rule; only the Strategy B scrape
  is capped (#52).
- Greenfield hygiene in skills and docs: stale env names, version pins, stage
  and rule numbers, import aliases read from `tsconfig.json` (#53).

### Upgrading a project

`bun run up` delivers the refreshed `docs/` and skills and retires the pages
listed above. `packages/` (the hub and the decks) and `.github/workflows/pages.yml`
never travel: a project reads the upstream hub.

## 2026-10-03 — Parity wave with agentic-qa-boilerplate; volatile-facts lints block (updater 8.6)

The dev-sync parity wave: mechanisms first built in the sibling
`agentic-qa-boilerplate`, adapted to a development boilerplate (stories, PRs,
deploys, Supabase, Vercel), one PR per unit (#31 to #50, and the sweep that
closes it). The command-alias retirement of the same wave has its own entry
below (updater 8.5).

### Added

- **Doctrine pack** (#35): verify at the destination (Critical Rule #16),
  decision elicitation through the harness prompt or the `mkd` deck, ADRs that
  record an owner decision as Accepted.
- **Volatile facts** (#36, closed by the sweep): Critical Rule #17 and its canon
  `agentic-dev-core/references/volatile-facts.md`, the `FILE-LINE` and
  `CURRENT-STATE` checks in `scripts/lint-skills.ts`, the `docs:check` gate
  (`scripts/lint-docs.ts`) and the measurements ledger ADR-0003.
- **Agent identity and forensic trailers** (#37): the prompt hook injects an
  `AGENT IDENTITY:` line; every agent commit ends with `Worktree:` + `Session:`;
  harness-branded trailers are forbidden (ADR-0004). `.husky/commit-msg` warns.
- **Worktree foundation** (#34): `bun run worktree:provision`, `bun run
  worktree:audit` and the checkout roots.
- **Live-UI browser sessions and the Jira ADF budget** (#38, #40): named
  in-memory `playwright-cli` sessions at the live-UI gate; plan templates that
  fit under the Jira rich-text cap, guarded by a test.
- **MCP capabilities** (#39): skills declare `library-docs`, `web-search`, `db`,
  `automation-flows`; tools resolve by name suffix; web search lives at harness
  level (ADR-0005).
- **Skill-system mechanics** (#41): `metadata.kind`, context skills, the session
  footer.
- **`session-handoff` and `pr-review-lead`** (#42).
- **Artifact lifecycle doctrine** (#44).
- **`bun run harness:env`** (#46, #48): per-harness MCP credential files derived
  from `.env` for launches with no command line, supervised workers included.
- **`orca-orchestration`** (#47): conductor / worker / automation modes over the
  Orca runtime and `/sprint-development` fleet mode; silent when the runtime is
  absent.
- **Business context maps as HTML** (#49): the data, feature and API maps live
  inside three shipped context skills, read with `bun run context:map`.
- **`.agents/project.schema.yaml`** (#50): generated from the maintainer yaml with
  an identity leak gate; one schema-driven hook back-fills every block a project
  lacks; `setup:doctor` reports the gaps; `agents:setup` reseeds a copied
  maintainer yaml.

### Changed

- **Updater parity gates** (#43): array-valued config deltas, `PATH_PREREQUISITES`
  and `CONFIG_BLOCK_READERS` block a half-delivered release, the synced halves
  `eslint.config.base.js` and `.husky/framework-gates.sh`, and the additive
  `permissions.allow` merge of `.claude/settings.json`.
- **Volatile-facts lints block.** `FILE-LINE` and `CURRENT-STATE` are ERROR in
  `skills:check` and `docs:check` after the prose sweep: dated tool releases and
  verifications moved to the ADR-0003 ledger, line-number citations became
  symbol names, and the updater release narration in `README.md`,
  `INSTALLER.md` and `CONTEXT.md` became behaviour statements pointing here.

### Fixed

- `bun run git:policy verify`, `--stamp` and `apply` honour
  `policy.accepted_divergences` (#31).
- The OpenCode plugin loads on both plugin generations; Codex stdio MCP servers
  start through a `.env` loader (#33).

### Upgrading a project

`bun run up` delivers the wave; its parity prompt names what a project must
merge by hand (hooks, `eslint.config.js`, `AGENTS.md` sections, missing
`.agents/project.yaml` blocks). After it, `bun run repo:check` fails on any
`FILE-LINE` or `CURRENT-STATE` hit in the project's own committed prose: name
the owner instead of the value, or mark a line that must keep it with
`volatile-ok: <reason>`.

## 2026-10-02 — Skills by name plus mode; command aliases and sync-ai-memory retired (updater 8.5)

Port of the sibling `agentic-qa-boilerplate` retirements (its PRs #52 and #55),
adapted to this repo. Decision record: ADR-0006.

### Removed

- **BREAKING**: the command-alias layer. `.agents/compatibility/command-aliases.json`,
  the project overlay contract and every generated wrapper under
  `.claude/commands/` and `.opencode/commands/` are gone, with the `commands`
  updater component and the `Commands` parity surface. Invoke a skill by its
  name plus a mode instead: `/project-context data`, `/jira-administration
  components` on Claude Code, the skill and mode in prose on OpenCode and Codex.
- **BREAKING**: the `sync-ai-memory` skill. `bun run docs:check` and
  `agents:compat:check` cover its mechanical half; the judgment half is
  `agentic-dev-core/references/docs-follow-through.md`, run in the same PR as
  the change.

### Added

- `agents:compat:check` fails on a harness command named like a repo skill (it
  hides the skill's instructions); `agents:compat`, `bun run up` and `bun run
  setup` move it to `.backups/shadowing-commands/`, never delete it.
- A `## Mode routing` section in every multi-mode skill: the first token of
  `$ARGUMENTS` is the mode.

### Upgrading a project

`bun run up` removes the retired manifest, the wrappers it generated and the
`sync-ai-memory` skill folder through `deprecatedFiles` (listed on `--dry-run`;
regenerable files, no backup). A command the project declared itself stays as a
plain harness command it edits by hand; a leftover
`command-aliases.project.json` gets one informational parity row. A lock that
still carries the `commands` cursor is ignored.

## 2026-08-22 — PBI-as-Jira-cache port (PR #22)

Port of the sibling `agentic-qa-boilerplate` release of the same model: the
local PBI tree becomes a disposable cache of Jira, and the toolchain around it
is hardened accordingly.

### Changed

- `.context/PBI/` is now a **gitignored cache**: only `README.md` and
  `templates/` are committed. Jira is the source of truth; `bun run
  context:hydrate` rebuilds the whole `[SYNC]` tree from scratch, so a fresh
  clone starting with an almost-empty `PBI/` is the intended state.
- Skill registry generation is now **frontmatter-first**: `compact_rules` are
  read verbatim and uncapped from each `SKILL.md` frontmatter.
- `import.meta.dir` usage in the two shared runtime libs made portable.

### Added

- Defensive filters in the Jira issue sync for the shared Jira workspace.
- Minimal boilerplate-only CI quality gate, plus `context:hydrate` and a root
  test target.

### Fixed

- Updater hardening: `repoOnlyPaths`, atomic gitignore groups, and a PBI
  migration hook for repos cloned before the cache model.
- Scaffolder (`create-agentic-dev`) resets git-strategy provenance on
  scaffold, so a new project never inherits the template's verified state.
- Stale git-strategy claims in `CLAUDE.md` corrected; docs, skills and decks
  swept for alignment with the cache model.

## [Unreleased]

These entries predate the dated releases above and were never cut under a
version of their own. A bullet whose mechanism a later release retired is
marked **Superseded** with the entry that retired it.

### Fixed (updater 8.4)

`CLI_VERSION` 8.3 -> 8.4. Five polish items.

- **The `cli` lock cursor also advances after a self-update from a pre-8.1
  parent.** A 7.x parent predates `UPEX_UPDATER_SELF_UPDATED` and re-execs the
  child on `UPEX_UPDATER_REEXEC=1` alone, so the env-signal fast path never
  fires. The re-exec child now detects the same fact independently: when
  `cli/` is byte-identical to the fetched upstream and the lock's prior
  cursor for the component is not already at that sha, the component settles
  there anyway, same as the env signal.
- **A heading changed only by punctuation is not a heading change.** The
  markdown evidence normalizes an em dash, an en dash, a spaced hyphen and a
  colon to one canonical separator before comparing headings (`## A - B` and
  `## A: B` now compare equal). Case-sensitive otherwise. Hunk counts still
  come from the real diff, untouched.
- **The skills registry regenerates after everything else, including a
  restored overwrite.** `bun run skills:registry` now reruns as the very last
  afterApply hook, after the parity report; an overwritten-edit row for a
  path under `.agents/skills/` now ends with `after restoring, run bun run
  skills:registry`, so `skills:registry:check` does not go red the moment the
  project restores its own edit from the backup.
- **First-run noise for a watched file no upstream ever touched.** A watched
  path with no marker yet (a migrated repo, or one running the per-file
  marker tracking for the first time) whose upstream copy has not changed
  since the project's own lock cursor seeds its marker silently instead of
  firing a row: the same treatment `updater.protected_paths` first advice
  already got in 8.3, now for any watched path when the cursor proves nothing
  moved. An unknown cursor (no lock yet) keeps today's first advice.
- **The closing box names why gates did not run.** `Gates:` used to be
  omitted entirely on a no-op run (nothing applied) or with `--no-gates`,
  reading as "nothing to say"; it now prints `omitidas (sin cambios)` or
  `omitidas (--no-gates)`.

### Fixed (updater 8.3, after the QA port and two more live runs)

`CLI_VERSION` 8.2 -> 8.3. Two improvements born in the QA boilerplate's port
of updater 8 come back upstream, plus four polish items from the live runs on
bunkai-qa-engineering and upex-bunkai-tms.

- **The dirty-tree guard blocks only on what the sync writes.** Uncommitted
  work inside the write surface (a synced component file, an ignore file,
  `package.json`, a deprecated file) still aborts `--auto` and names the
  paths; dirt anywhere else (`tests/`, app code, a protected or bootstrap-only
  file, generated surfaces) is listed as `N ruta(s) con cambios sin commitear
  fuera de lo que este updater escribe; no bloquean` and never blocks. The
  last-apply hash and the updater-owned exemptions are unchanged.
- **No "project edit overwritten" row for a path upstream added after the
  lock cursor.** A file with no base copy at the cursor (`status A`, no
  `templateOldSha`) cannot be told apart from one that arrived another way;
  a migrated Claude-era repo had every moved skill in that state and got one
  false row each. Unknown is never reported as an edit.
- **`.context/PBI/` migration is one parity row.** A repo that still tracks
  the Jira cache in git gets one Componentes row (`N tracked path(s) still in
  git ...; migration recipe saved to .agents/prompts/pbi-cache-migration.md`)
  and the full recipe in that file; the terminal no longer receives the path
  list (370 lines on one live run, next to eight parity rows). The 8.2 file
  name `pbi-cache-migration-prompt.md` is removed when the recipe is written.
  `--dry-run` shows the row without writing the file.
- **A freshly protected path gets no residual row.** A path just declared in
  `updater.protected_paths` (any project-declared entry with no marker yet)
  has its upstream marker seeded silently, with a one-line note; the drift
  row fires on the next upstream change. Before, the first dry-run and the
  first real run after declaring it both showed a `content differs` row that
  only went away once a real run had persisted the marker.
- **The `cli` lock cursor advances after a self-update.** The re-exec child
  found `cli/` identical to upstream (its parent had just written it), walked
  no entry for the component and never moved its cursor, so the lock kept
  `cli@<scaffold sha>` release after release. The parent now hands the sha it
  refreshed `cli/` to through `UPEX_UPDATER_SELF_UPDATED` and the child
  settles the component at it (only when it equals the HEAD the child
  fetched; otherwise the files differ again and sync as usual).
- **MCP registries are compared per server.** `.mcp.json`, `opencode.jsonc`
  and `.codex/config.toml` rows no longer say `same keys and values` when a
  server's args, env, url or command differ: a nested server object is
  compared whole and the evidence names it (`context7: args differ`,
  `supabase: env keys differ`), at most three servers named, the rest
  counted.

### Fixed (updater 8.2, after the second live run)

`CLI_VERSION` 8.1 -> 8.2. Three findings from re-running `bun run up --auto`
on the same downstream repo after its parity decisions were committed.

- **Project-customized synced files converge.** `.husky/pre-commit` and
  `.husky/pre-push` join the protected watchlist (`project gates live here`):
  delivered once when missing, never overwritten (`--auto` and `--force`
  included), one drift row per upstream change with the hunks as evidence.
  Before, every run force-applied upstream's copy over a committed merge and
  re-raised the identical "project edit overwritten" row. The `_/` helpers
  under `.husky/` keep syncing.
- **`updater.protected_paths` in `.agents/project.yaml`.** A project lists
  any other synced file it merged by hand (repo-relative file paths; shipped
  empty, documented in `.agents/README.md`, allowlisted for `vars:check`).
  Listed paths join the watchlist at runtime with the same semantics and the
  sparse checkout. A path outside the repo, under `.git`, a directory or a
  non-string is reported (`entrada ignorada "...": <reason>`) and ignored.
  The overwritten-edit row now ends with `add the path to
  updater.protected_paths in .agents/project.yaml so the next sync keeps your
  merge`, and the saved prompt repeats the fix under the row as YAML.
- **Cost signal on config rows.** A watched file with keys (JSON / JSONC /
  TOML / YAML) or headings (markdown) never suggests a bare `merge`:
  `port upstream additions only: <keys>; keep project-only key(s): <keys>`
  when both sides have something of their own, `keep project` when only the
  project has extra keys, `take upstream` only when upstream added keys and
  nothing else differs, and shared keys whose values differ are named.
  `tsconfig.json` in a Next.js host now says what to port and that `jsx`,
  `lib` and `paths` stay.
- **Identity files compare structure only.** `.agents/project.yaml` and
  `.agents/jira-required.yaml` (bootstrap-only, project-owned) fire an
  `informational` row listing the keys upstream added (`merge = add the new
  keys`), and no row at all for value-only differences.

### Fixed (updater 8.1, after the first live run against a Next.js project)

`CLI_VERSION` 8.0 -> 8.1. Every item below comes from
`bun run up` v8 running against a real downstream repo (upex-bunkai-tms).

- **Never a destructive suggestion for project-only content.** The parity
  table suggests `take upstream` only where the project lacks the content
  entirely. An MCP host holding servers that exist only in the project
  (`only here: dbhub, postman (not in .mcp.json): declare them in .mcp.json
  and .codex/config.toml, or remove them`) and a watched file with
  project-only keys or headings now suggest `merge`, still BLOCKING when a
  compat contract is broken. Applying the old row literally would have
  deleted four working integrations.
- **`--dry-run` previews with the NEW updater.** With a self-update pending,
  the preview no longer runs the old code's opinion: `cli/` stays untouched,
  the fetched updater runs from the upstream clone against the project
  (`UPEX_UPDATER_UPSTREAM_DIR` hands the clone to the child) and shows its
  migration plan, component preview and parity table; nothing is written and
  the prompt is not saved (`[dry-run] prompt not saved`).
- **Non-TTY defaults to `--auto`.** Without a terminal on stdin and without
  `--auto` or the new `--interactive`, the run assumes `--auto` and prints one
  notice instead of hanging on the Phase 3 multi-select.
- **Post-sync gates.** After the apply, the project's `types:check` and
  `lint:check` run (120 s each, `--no-gates` to skip). A failure is a
  "Verificación" row (exit code, first error lines, which of the failing
  files this run applied) plus a `Gates:` line in the closing box; never an
  abort, never blocking.
- **`package.json` rows.** Each key kept at the project's value while
  upstream differs is one `package.json` row (`scripts.repo:check: project
  value kept; upstream differs`), both values in the saved file.
- **Overwritten project edits get a row.** A synced file the project had
  edited (3-way against the lock cursor) and the run overwrote is a `merge`
  row on Skills or Componentes: `project edit overwritten; backup:
  .backups/update-<ts>/<path>; N hunks vs applied`, full diff in the file.
- **Re-run after an uncommitted sync no longer aborts.** The run records
  what it wrote in `.template/last-apply.json` (gitignored, sha256 per path);
  the dirty-tree guard exempts a recorded path whose hash still matches. An
  unrelated file, or a synced file edited by hand since, still aborts and
  names `Commit sugerido` plus the prompt path. A re-run before the migration
  commit keeps the `.claude/skills` alias deferred, and a no-op re-run keeps
  the previous prompt file.
- **Alias status independent of the verdict.** `bun run agents:compat:check`
  and `setup:doctor` always print the alias line (created / OK / deferred
  until the migration commit / missing) and group errors per surface
  (instructions, alias, wrappers, hooks, MCP).
- **Host-agnostic synced tests.** `cli/lib/updater-core.test.ts` and
  `cli/updater-harness-migration.test.ts` no longer cast plain objects to
  `NodeJS.ProcessEnv` (TS2352 under Next.js, whose `ProcessEnv` requires
  `NODE_ENV`); `cli/updater-host-types.test.ts` compiles `cli/**` with that
  augmentation on every `bun test`.

### Breaking

**One source, three harnesses** (`refactor(agents)!`, 2026-09-03). The
boilerplate now runs on Claude Code, OpenCode and Codex (CLI + Desktop) from
exactly one copy of every instruction and every skill, mirroring the model the
sibling `agentic-qa-boilerplate` shipped. Decision record:
`.context/ADR/ADR-0002-multi-harness-single-source.md`.

- **BREAKING: `AGENTS.md` is the canonical AI memory.** `CLAUDE.md` is now a
  generated one-line shim (`@AGENTS.md` plus a newline) and never holds prose;
  the compatibility check enforces it byte-for-byte. Every reference to
  `CLAUDE.md` as the instruction body has been rewritten.
- **BREAKING: the skill store moved from `.claude/skills/` to
  `.agents/skills/`.** OpenCode and Codex read it natively; Claude Code reaches
  it through a generated, gitignored `.claude/skills` alias (POSIX symlink,
  Windows junction). Project-level community skills (`bunx skills add`) install
  into the same store. `scripts/lint-skills.ts`, `scripts/build-skill-registry.ts`,
  the `test` script and the husky globs follow the new path.
- **BREAKING: slash commands are generated transport aliases.** The six
  commands that carried a workflow body (`business-data-map`,
  `business-feature-map`, `business-api-map`, `master-implementation-plan`,
  `dev-roadmap`, `sync-ai-memory`) now live as skill modes: new skill
  `project-context` (modes `data`, `features`, `api`, `master-plan`,
  `dev-roadmap`, `refresh-all`) and new skill `sync-ai-memory`. All eight
  wrappers under `.claude/commands/` and `.opencode/commands/` are generated
  from `.agents/compatibility/command-aliases.json`; a wrapper that grows a
  body fails the check as `contains workflow prose`. Codex has no wrapper layer
  and invokes the skill plus mode directly.
- The personality hook is one emitter, `.agents/hooks/personality-reinject.mjs`,
  with three adapters: `.claude/settings.json` (`UserPromptSubmit`),
  `.codex/hooks.json` (`UserPromptSubmit`, POSIX + PowerShell command) and
  `.opencode/plugins/personality-reinject.js`. The former
  `.claude/hooks/personality-reinject.js` is gone.
- New Codex adapter `.codex/config.toml` with the same four MCP servers as
  `.mcp.json` and `opencode.jsonc`. Parity across the three formats is checked
  semantically on the `.env` variables each server depends on. Codex cannot
  expand `${VAR}` in `args`, so it reaches `tavily` over HTTP with
  `bearer_token_env_var` and passes `supabase` env-only auth. `docs/mcp/*.template.*`
  remain opt-in templates for Gemini CLI and Cursor (no runtime adapter).
  **Superseded**: every stdio server now starts through the `.env` loader on
  all three hosts and web search runs at harness level (2026-10-05, ADR-0012).
- Commit provenance (Critical Rule #3): the harness session trailer
  (`Claude-Session:`) is emitted only when the running harness exposes a
  transcript pointer; OpenCode and Codex sessions omit it. The AI-attribution
  ban is unchanged on every harness. **Superseded**: `Claude-Session:` is
  forbidden; every commit ends with `Worktree:` + `Session:` (ADR-0004).

### Added

- `bun run up` ends with one "Estado por superficie" table (8 rows:
  Instrucciones y config / Skills / Comandos / Hooks / MCP / Env / Componentes
  / Git, ok or warn per row) and ONE parity prompt, printed and saved to
  `.agents/prompts/parity-plan.md` (gitignored, single-use). Every row cites a
  surface, a file and concrete evidence (headings added or removed plus hunk
  counts, a server missing from a host, a wrapper no manifest produced, an
  archived skill collision, a held-back component, a drifted env key) and
  awaits a per-row decision, `keep project | take upstream | merge`, before the
  AI edits anything. One row per path: a stray wrapper is a single blocking
  `add to overlay` row, and a watched file that also fails a compat contract
  (`.codex/config.toml` missing a declared server) is one blocking row that
  carries the contract evidence first and the drift evidence after it,
  suggestion `take upstream`. Archived skills nudge once: what this run
  archived (the migration result travels to the self-update re-exec child
  through `UPEX_UPDATER_MIGRATION_RESULT`) plus any archive entry never
  reported, each with a one-nudge marker under `.template/upstream-sha/`. The
  commit suggestion is part of the closing box.
- An aborted run is reported as one. When a preflight refuses (dirty tree,
  corrupt lock, failed clone, declined migration or self-update) `runUpdate`
  returns `aborted: true`, the closing line is `Abortado.` and the exit code
  is 1 in every mode; Ctrl-C on a prompt keeps exit 130. `CLI_VERSION` is
  `8.0` (it stamps the lock's `cliVersion` and the ignore-file sentinel, which
  is matched by prefix; the lock schema stays at 7).
- `bun run up --strict`: exit 1 when the compat check fails or a blocking
  parity finding is present. Default stays warn and exit 0. Documented in
  `--help`.
- Project overlay for slash commands:
  `.agents/compatibility/command-aliases.project.json` (same schema as the
  upstream manifest, optional, bootstrap-only so `bun run up` never overwrites
  it). Upstream aliases are read first; an overlay entry overrides by `alias`
  name or adds a new one; `wrapperHosts` always come from upstream.
  `validateCommandAliases`, `repairCommandWrappers`, `commandWrapperCounts`
  and the doctor wrapper row use the merged list. A wrapper file under
  `.claude/commands/` or `.opencode/commands/` that no manifest produced now
  fails by name (`Command wrapper not declared in any manifest: <path>; add it
  to .agents/compatibility/command-aliases.project.json or delete it`) instead
  of being ignored; the repair never deletes it.
- `bun run agents:compat` regenerates every derived harness artifact (shim,
  alias, both wrapper sets) and then checks; `bun run agents:compat:check`
  validates the whole contract (shim bytes, alias target, wrappers byte-for-byte
  against the manifest, hook adapters, MCP parity). It runs in `repo:check`,
  unconditionally in pre-push, and in pre-commit when a harness surface is
  staged. Engine: `cli/lib/agent-compatibility.ts` +
  `cli/lib/agent-compatibility-contracts.ts`; CLI: `scripts/agent-compatibility.ts`.
- `bun run codex` dotenv wrapper next to `bun run claude` / `bun run opencode`.
  **Superseded**: the three scripts are retired; a harness opens as its own
  binary (2026-10-05, ADR-0016).
- Installer: detects Claude Code, OpenCode and Codex (config directory, binary
  on PATH, or `.codex/config.toml` in the repo), multi-select prompt,
  `INSTALL_AGENTS=claude-code,opencode,codex` override, hard exit with three
  docs URLs when none is found, and a compatibility repair (alias + wrappers +
  verify) at the end of every run.
- Doctor: reports instructions, alias, wrapper counts per host, the three hook
  adapters, MCP parity across the three configs, and Codex repository trust as
  WARN (runtime state no file read can verify).
- `AGENTS.md` §5.5 "Multi-harness" and Critical Rule #15 ("harness surfaces are
  generated"); README, CONTEXT, INSTALLER and `docs/README.md` describe the
  model; Spanish visual walkthrough published at
  <https://upex-galaxy.github.io/agentic-dev-boilerplate/harnesses.es.html>
  (source `packages/pages-home/harnesses.es.html`).

### Changed

- `.claude/settings.json` joins the protected watchlist: the updater never
  overwrites it, project permissions and hook edits survive, and drift from
  upstream shows up as a row in the parity prompt (a stale hook command is
  still caught by `agents:compat:check`). Component `agent-root-config`
  delivers it ONCE when the project lacks it (bootstrap-only, the same rule as
  `.codex/`) and never touches it afterwards.
- On the run that applies the cross-harness migration the `.claude/skills`
  alias is NOT created: the migration unindexes the committed
  `.claude/skills/*` tree and git refuses to rewrite index entries behind a
  symlink, so the alias would break `lint-staged` on the migration commit
  itself (`'.claude/skills/REGISTRY.md' is beyond a symbolic link`). The run
  prints the next step and repeats it in the closing box (`Siguiente: commit
  de la migración, luego bun run agents:compat (crea el alias .claude/skills)`);
  the compat check (and the pre-commit gate that runs it) treats the missing
  alias as expected while the marker
  `.template/upstream-sha/claude-skills-alias.deferred` exists, and the self-update
  re-exec child learns about the migration through the same env var as the
  archived skills. `repairAgentSurfaces` in `cli/lib/agent-compatibility.ts`
  is the shared repair with that switch; `repairClaudeSkillsAlias` removes the
  marker once the alias exists.
- Real-repo tests in `cli/lib/agent-compatibility.test.ts` assert the server
  set `.mcp.json` declares and the merged alias list, never the literal
  boilerplate four or the literal count of eight wrappers, so a downstream
  project with a different set passes them unchanged. Docs (`README`,
  `INSTALLER`, `CONTEXT`, `AGENTS.md` §5.5,
  ADR-0002, `docs/mcp/*`, `docs/setup/mcp/*`, `docs/onboarding.html`) describe
  the same project-neutral rule: the canonical set is whatever `.mcp.json`
  declares; the four boilerplate-known ids get an extra strict shape check
  only when present.
- `bun run up` runs a migration preflight before any component sync on a
  project created before this change: promotes `CLAUDE.md` to `AGENTS.md` and
  leaves the shim, moves every `.claude/skills/*` skill (project-authored ones
  included) into `.agents/skills/`, archives name collisions under
  `.template/pre-agents-migration/`, never deletes, and is idempotent. A shim
  found without `AGENTS.md` is reported as an orphaned shim with a recovery
  command. Updater components renamed: `claude` becomes `agent-compatibility`
  (`.agents/skills`, `.agents/hooks`, `.agents/compatibility`); new
  `codex-config` (`.codex/`), `commands` (`.claude/commands`,
  `.opencode/commands`), `agent-root-config` (`.claude/settings.json`,
  `.opencode/plugins`). `AGENTS.md` joins the never-synced watchlist.
- Scaffolder `create-agentic-dev` stays harness-neutral; the manifest documents
  `AGENTS.md`, `.codex/` and `.opencode/`, and `bun run setup` generates the
  alias after scaffold (nothing generated ships in the tarball).

### Migration — for downstream repos cloned before this change

1. `bun run up` (the preflight above migrates instructions and skills; nothing
   is deleted). Commit what it staged: the pre-commit hook passes because the
   `.claude/skills` alias does not exist yet on purpose.
2. `bun run agents:compat` (creates the alias), then
   `bun run agents:compat:check` and `bun run setup:doctor` to see the
   per-harness rows.
3. If you had hand-written a `.claude/commands/*.md` with a body, move that body
   into a skill under `.agents/skills/` and declare the alias in
   `.agents/compatibility/command-aliases.json`.
4. Codex users: mark the repository trusted in Codex, or `.codex/` config and
   hooks will not load.

### Fixed

- Self-update vs dirty-tree guard: `bun run up --auto` aborted on the dirty
  `cli/` tree the self-update itself had just produced and needed `--force`
  to continue. The re-exec child now ignores paths inside the self-update
  component, and the parent no longer leaves the tree in a state the child
  rejects. The lock file (`.template/boilerplate.lock.json`) and `.backups/`
  are updater-owned in the parent too, so a lock left uncommitted by the
  previous run never aborts the next one.
- A run that applied nothing rewrote the lock only to bump `lastSyncedAt`,
  leaving `git status` dirty after a no-op sync. The lock is now written only
  when its content (timestamp excluded) changed, so a second run on a synced
  tree is byte-identical.
- A bootstrapped component with nothing to deliver (its only file is
  bootstrap-only and the project already owns it, e.g. `agent-root-config`
  with `.claude/settings.json`, or `codex-config` on a repo that already had
  `.codex/`) never got a lock cursor, so every later run repeated
  "Componentes sin sincronizar previamente: ... bootstrap parcial". It now
  advances like any component that skipped nothing.
- Windows: the `project/` and `upstream/` relabel of the saved diffs matched
  the backslash caller paths against git's forward-slash headers and left the
  temp-dir paths in the file. Both forms are normalized before the relabel.
- `scripts/lint-skills.ts` raised `TIER-MISMATCH` on community skills committed
  as real directories inside `.agents/skills/` (downstream projects commit
  their `bunx skills add` output; one repo hit five errors). A skill that
  `cli/install.ts` lists as T2 / T3 / T4 keeps that tier even when present in
  the store and is no longer reclassified as T1. The scan line reports how
  many committed community skills were seen. Regression fixture in
  `scripts/lint-skills.test.ts` (`LINT_SKILLS_ROOT` override for fixture
  repos).

Cross-platform defects across the whole bootstrap path, found by an audit run
against the sibling `agentic-qa-boilerplate` after the same defects were fixed
there. Windows PowerShell and cmd are now supported directly; WSL and Git Bash
still work but are no longer required.

**Installer (`cli/install.ts`)**

- Nine prompts bypassed `NON_INTERACTIVE` entirely, so any run without a TTY
  hung forever instead of using defaults — clack and inquirer both render and
  never resolve on a non-TTY stdin. `promptAgentSelection` is reached
  unconditionally from `main()`, so the hang was guaranteed in CI, under an AI
  agent with piped stdin, and in Git Bash on Windows (MSYS ptys are named pipes
  and report `isTTY` false). It now defaults to the detected agents, with an
  `INSTALL_AGENTS=claude-code,opencode` override; the remaining prompts route
  through `maybeConfirm` or return an empty value.
- The "no agents detected" hard exit now runs before the non-interactive guard.
  It is a validation, not a prompt — skipping it let an unattended install
  proceed with zero agents and configure nothing.
- Step 12.4 (acli auth) aborted the whole installer with `process.exit(1)` when
  the `ATLASSIAN_*` vars were absent. Because that branch is gated on
  `AUTO_NON_INTERACTIVE`, it fired for real interactive users on Git Bash and
  stranded every re-run before the later steps that write the Jira catalog
  placeholders. It now records the outcome, warns loudly, and continues — a
  visible skip rather than a silent one.
- The manual `acli` recovery command it prints was POSIX-only. Pasted into
  PowerShell, `$ATLASSIAN_URL` expands as an undefined PowerShell variable and
  acli authenticates with an empty site and token. It is now platform-aware.

**Scaffolder (`create-agentic-dev` 1.0.3)**

- `rewriteProjectYaml` patched a field named `name`, but `.agents/project.yaml`
  declares `project_name` — so **every scaffold since the CLI shipped left
  `project_name: null`** while the CLI logged that it had written the name. The
  field name is fixed, and a miss is now reported instead of swallowed.
- `--force-local` was passed to tar on every win32 run. The flag is GNU-only and
  Windows 10 1803+ / Windows 11 resolve `tar` to the bsdtar at
  `C:\Windows\System32\tar.exe`, which rejects it, so extraction always failed
  in PowerShell and cmd. Tar now runs with `cwd` at the tarball and takes a bare
  relative filename, so GNU tar's `host:path` heuristic (which only applies to
  the `-f` argument) never triggers and both flavours accept the same argv.
- `bun` could not be launched when installed via `npm i -g bun`, which writes a
  `bun.cmd` shim and no `bun.exe`. `where` honours PATHEXT so the preflight
  passed green, but libuv only appends `.com`/`.exe`, so the spawn hit ENOENT.
  Both bun spawns now pass `shell` on win32.
- A spawn that never launched was misread as a failed exit code (`spawnSync`
  reports it as `status: null`, and `null !== 0` is true), discarding the real
  OS error and reporting `exit null`.
- `bun install` failures aborted with no recovery path. The scaffolder now wipes
  `node_modules` and retries once with `--force`, then prints recovery steps and
  the WSL `/mnt/c` caveat.
- `git init -b main` requires git >= 2.28, newer than Ubuntu 20.04 (2.25),
  Debian 10 (2.20) and Catalina's Command Line Tools (2.24). Replaced with
  `git init` plus `git symbolic-ref HEAD refs/heads/main`.
- The doctor's `node >= 18` check read `process.versions.node`, which Bun
  emulates, so it reported OK on machines with no Node. It now probes the real
  binary.
- `CHANGELOG.md` is now in `TEMPLATE_EXCLUDES`. The boilerplate's own release
  history was being copied into every scaffolded consumer project.

### Changed

- `bun run claude` and `bun run opencode` no longer shell out to
  `bash -c 'set -a; . ./.env; set +a; exec <bin> "$@"' --`, which cannot run in
  PowerShell or cmd (Bun executes package.json scripts through Bun Shell, which
  has no `bash`, `set` or `source`). They now use `dotenv -e .env -- <bin>` via
  the `dotenv-cli` devDependency — which the README, INSTALLER and the doctor's
  own probe already described as the mechanism. Argument forwarding is
  unchanged. **Superseded**: `dotenv-cli` gave way to a varlock launcher
  (ADR-0010), itself retired with the scripts (2026-10-05, ADR-0016).
- `README.md` and the scaffolder README document the real Windows story and the
  WSL `/mnt/c` caveat, and the scaffolder README gains an npm release runbook.

### Removed

- The `env` npm script (`set -a; source .env; set +a`). It failed outright in
  PowerShell and was a no-op everywhere else: `bun run env` exports into a child
  subshell that exits immediately.

### Breaking

- Hardcoded `customfield_NNNNN` references in the `product-management` skill replaced by `{{jira.<slug>}}` slug references. Downstream repos must re-run `bun run jira:sync-fields` to refresh `.agents/jira-fields.json`.
- "Wave" terminology retired across the `product-management` skill, the `master-implementation-plan` slash command, and the `.context/master-implementation-plan.md` template. Replaced with "Sprint" / "Master Sprint" / "Execution Sprint" (see Glossary in `SKILL.md` for disambiguation).
- Acceptance Criteria, Scope, and Out-of-Scope content removed from story description templates. Those now live exclusively in dedicated Jira custom fields (`{{jira.acceptance_criteria_gherkin}}`, `{{jira.scope}}`, `{{jira.out_of_scope}}`). Existing stories with duplicated content require a manual dedup pass.
- Workflow skill content is now tool-agnostic — every literal `acli ...`, `mcp__atlassian__...`, or `curl ... /rest/api/3/...` command stripped and replaced with `[ISSUE_TRACKER_TOOL]` pseudo-code per the `CLAUDE.md` Tool Resolution table.

### Added

- New slugs in `.agents/jira-required.yaml`:
  - `out_of_scope` (required custom field — explicit exclusions, complementary to `scope`).
  - Top-level `statuses:` section with `epic_default` (literal default `Planning`) and `story_default` (literal default `Shift-Left QA`).
  - Top-level `link_types:` section with `required.dependencies` (outward `depends on`, inward `is dependency for`, fallback `relates`) and `required.blocks` (Jira built-in synonym), plus optional `relates`, `causes`, `tested_by`.
- Five new reference files under `.claude/skills/product-management/references/`:
  - `jira-operations.md` — tool-routing decision table for every Jira operation.
  - `dependency-linking.md` — when / how / direction semantics for issue links.
  - `description-custom-field-dedup.md` — single-source-of-truth contract.
  - `sprint-sequencing.md` — Kahn's topological sort over the dependency graph.
  - `jira-publishing-gotchas.md` — two known ADF bugs and workarounds.
- 14 explicit anti-patterns enumerated in `SKILL.md` (I1–I14).
- New top-level workflow `H — Sprint sequencing (topological execution order)` in `SKILL.md`.
- New script binding `bun run jira:sync-link-types` (stub — full implementation deferred to follow-up PR).
- New CI lint checks: hardcoded `customfield_NNNNN` blocked; `FR-XXX —` summary prefix blocked; literal tool commands blocked; `{{jira.*}}` slug references validated against `.agents/jira-required.yaml`; "Wave" terminology blocked.

### Changed

- Workflows A (initial backlog seed), B (incremental feature), and C (epic creation) now mandate post-create status transitions (epic → `Planning`, story → `Shift-Left QA`), the dependency-linking phase after multiple stories exist, the cross-story Scope overlap check per epic, and the sprint-sequencing terminal phase.
- Workflow D (story refinement) ready-for-dev checklist now includes the deduplication audit and dependency-link verification.
- `master-implementation-plan` slash command and template renamed "Wave N" headers to "Master Sprint N".

### Migration — for downstream repos cloned from earlier boilerplate

1. Pull the boilerplate update: `bun run boilerplate:update` (or your repo's equivalent sync command).
2. Refresh the custom-field catalog: `bun run jira:sync-fields`.
3. Validate the workspace declares all required slugs: `bun run jira:check`. Expect a WARN for missing `.agents/jira-link-types.json` until the follow-up PR ships.
4. Audit existing Jira stories: run the dedup audit per `references/description-custom-field-dedup.md` — strip Acceptance Criteria / Scope / Out-of-Scope H2 sections from descriptions where the content already lives in the dedicated custom fields.
5. Rename `## Wave N` headers in existing `.context/master-implementation-plan.md` outputs to `## Master Sprint N`.
6. Re-read `.claude/skills/product-management/SKILL.md` glossary for the Master Sprint vs Execution Sprint distinction before running `/master-implementation-plan` or `/product-management` again.

### Deferred (next PR)

- Implementation of `scripts/sync-jira-link-types.ts` (binding declared as a stub in this PR).
- Fix for the `md-to-adf.ts` `code` + `strong` mark combination bug (lives in the `acli` skill).
- Execution Sprint visualization (Gantt / dependency-graph render).
