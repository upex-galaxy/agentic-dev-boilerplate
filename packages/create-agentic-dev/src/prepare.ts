import { spawnSync } from 'node:child_process';
import { existsSync, readdirSync } from 'node:fs';
import { copyFile, mkdir, readFile, rm, writeFile } from 'node:fs/promises';
import { join } from 'node:path';

import { CliError } from './errors.ts';
import { log } from './log.ts';

/**
 * Project-name sanitization rules:
 * - lowercase
 * - replace non [a-z0-9._-] with '-'
 * - collapse repeated '-'
 * - trim leading/trailing '-'
 * - clamp to 214 chars (npm pkg name limit)
 */
export function sanitizeProjectName(raw: string): string {
  return raw
    .toLowerCase()
    .replace(/[^a-z0-9._-]+/g, '-')
    .replace(/-+/g, '-')
    .replace(/^[-._]+|[-._]+$/g, '')
    .slice(0, 214);
}

export async function scrubGitHistory(projectDir: string): Promise<void> {
  const gitDir = join(projectDir, '.git');
  if (existsSync(gitDir)) {
    await rm(gitDir, { recursive: true, force: true });
    log.dim('  Removed inherited .git history.');
  }
}

export async function rewritePackageJson(projectDir: string, projectName: string): Promise<void> {
  const pkgPath = join(projectDir, 'package.json');
  if (!existsSync(pkgPath)) {
    throw new CliError('BOOTSTRAP', `package.json missing at ${pkgPath}.`);
  }
  const raw = await readFile(pkgPath, 'utf8');
  const pkg = JSON.parse(raw) as Record<string, unknown>;

  pkg.name = projectName;
  pkg.version = '0.1.0';
  pkg.description = '';
  if (pkg.author === '') { delete pkg.author; }
  if (pkg.keywords && Array.isArray(pkg.keywords) && pkg.keywords.length === 0) {
    delete pkg.keywords;
  }
  // Drop "main" if it points at a non-existent default entrypoint.
  if (pkg.main === 'index.js' && !existsSync(join(projectDir, 'index.js'))) {
    delete pkg.main;
  }

  await writeFile(pkgPath, `${JSON.stringify(pkg, null, 2)}\n`, 'utf8');
  log.dim(`  Wrote package.json (name=${projectName}, version=0.1.0).`);
}

/**
 * Patch top-level keys in `.agents/project.yaml`. We do regex line edits rather
 * than full YAML parsing to keep this package zero-dep and to preserve comments.
 *
 * Updates supported:
 *   - project.project_name (always set if found)
 *   - project.project_key  (only if projectKey provided)
 *
 * Field names must match `.agents/project.yaml` exactly. A miss is reported,
 * never swallowed: this function used to target a field called `name`, which
 * the template does not have, so every scaffold left `project_name: null`
 * while the CLI logged that it had written the name.
 */
export async function rewriteProjectYaml(projectDir: string, opts: {
  projectName: string
  projectKey?: string
}): Promise<void> {
  const yamlPath = join(projectDir, '.agents', 'project.yaml');
  if (!existsSync(yamlPath)) {
    // Boilerplate ships .agents/project.yaml; if missing the template is older
    // than expected — surface a non-fatal warning.
    log.warn('  .agents/project.yaml not found in template; skipping rename.');
    return;
  }

  let content = await readFile(yamlPath, 'utf8');
  const written: string[] = [];
  const missed: string[] = [];

  for (const [field, value] of [
    ['project_name', opts.projectName],
    ...(opts.projectKey ? [['project_key', opts.projectKey]] : []),
  ] as Array<[string, string]>) {
    const next = replaceYamlField(content, field, value);
    if (next === null) { missed.push(field); }
    else {
      content = next;
      written.push(`${field}=${value}`);
    }
  }

  await writeFile(yamlPath, content, 'utf8');

  if (written.length > 0) {
    log.dim(`  Wrote .agents/project.yaml (${written.join(', ')}).`);
  }
  for (const field of missed) {
    log.warn(`  .agents/project.yaml has no \`${field}:\` field — left unset. Fill it in manually.`);
  }
}

/**
 * Replace the value of a top-level field inside the `project:` map of the YAML.
 * Matches the first occurrence of `^  <field>: <anything>$`.
 *
 * Returns `null` when the field is absent, so the caller can report the miss
 * rather than silently reporting success.
 */
function replaceYamlField(content: string, field: string, value: string): string | null {
  const pattern = new RegExp(`^(\\s{2}${escapeReg(field)}:)\\s*.*$`, 'm');
  if (!pattern.test(content)) { return null; }
  return content.replace(pattern, `$1 ${value}`);
}

function escapeReg(s: string): string {
  return s.replace(/[-/\\^$*+?.()|[\]{}]/g, '\\$&');
}

/**
 * The index where a YAML comment starts on `line`, or -1. A `#` opens a comment
 * only at the start of the line or after whitespace, and never inside a quoted
 * scalar; a quote opens a scalar only where a token can start, so the
 * apostrophe in `it's` is not one.
 */
function commentStart(line: string): number {
  let quote: string | null = null;
  for (let i = 0; i < line.length; i += 1) {
    const ch = line[i];
    if (quote !== null) {
      if (quote === '"' && ch === '\\') { i += 1; continue; }
      if (ch === quote) {
        // `''` inside a single-quoted scalar is an escaped quote, not the end.
        if (quote === '\'' && line[i + 1] === '\'') { i += 1; continue; }
        quote = null;
      }
      continue;
    }
    const prev = i === 0 ? ' ' : line[i - 1];
    if ((ch === '"' || ch === '\'') && /[\s[{,:]/.test(prev)) { quote = ch; continue; }
    if (ch === '#' && /\s/.test(prev)) { return i; }
  }
  return -1;
}

/**
 * YAML text with every comment removed and its values untouched: whole-line
 * comments dropped, trailing comments cut with the whitespace before them,
 * block scalars (`>` / `|`) passed through verbatim, blank lines kept only as
 * one separator before each top-level key. TWIN of `stripYamlComments` in
 * the boilerplate's `cli/lib/agents-schema.ts` (this package has no `yaml`
 * dependency, so it cannot import that one): a test there keeps the two
 * byte-identical in behaviour on the real schema.
 */
export function stripYamlComments(text: string): string {
  const out: string[] = [];
  let scalarIndent = -1;
  let pendingBlanks = 0;
  for (const line of text.split('\n')) {
    const indent = line.length - line.trimStart().length;
    if (scalarIndent >= 0) {
      if (line.trim() === '') { pendingBlanks += 1; continue; }
      if (indent > scalarIndent) {
        for (; pendingBlanks > 0; pendingBlanks -= 1) { out.push(''); }
        out.push(line);
        continue;
      }
      scalarIndent = -1;
    }
    pendingBlanks = 0;
    const cut = commentStart(line);
    const kept = (cut === -1 ? line : line.slice(0, cut)).trimEnd();
    if (kept.trim() === '') { continue; }
    if (indent === 0 && /^[\w"']/.test(kept) && out.length > 0) { out.push(''); }
    out.push(kept);
    if (/:\s*[|>][-+\d]*$/.test(kept) || /^\s*-\s+[|>][-+\d]*$/.test(kept)) { scalarIndent = indent; }
  }
  return `${out.join('\n')}${text.endsWith('\n') ? '\n' : ''}`;
}

/**
 * The header a CONSUMER's `.agents/project.yaml` opens with. Twin of
 * `CONSUMER_YAML_HEADER` in `cli/lib/agents-schema.ts` (this package is
 * published separately and cannot import from the repo): keep the two
 * identical, a test in the boilerplate reads both.
 *
 * The schema's own banner addresses the boilerplate's maintainers, and the
 * copy a project edits every week is values only: the seed swaps the banner
 * for this one and strips every comment.
 */
const CONSUMER_YAML_HEADER = `# Project configuration read by AI agents. VALUES ONLY: every key is documented in
# .agents/project.schema.yaml, the template this file was seeded from. Edit by hand or
# run \`bun run agents:setup\`. \`bun run agents:schema --project\` lists keys added upstream.
`;

/**
 * Seed a scaffolded `.agents/project.yaml` from `.agents/project.schema.yaml`.
 *
 * What travels to a new project is upstream's TEMPLATE, not the maintainer's
 * filled file, so the scaffold no longer has to hunt down the boilerplate's
 * provenance field by field and hope it found all of them. It did not: the
 * field-by-field reset cleared the `meta.*` stamps and the divergence list,
 * and left `git_strategy.description` narrating the boilerplate's admin-bypass
 * push flow, `direct_push_to_protected: allowed`, `admin_bypass: true` and a
 * `require_pr_reviews` comment citing its host ruleset in every new project.
 *
 * The schema is already blanked, already carries `strategy_source: inherited`,
 * and already ships the safe `confirm` / `admin_bypass: false` pair.
 *
 * Returns false when the template predates the schema, so the caller can fall
 * back to the old field-by-field reset.
 */
export async function seedProjectYamlFromSchema(projectDir: string): Promise<boolean> {
  const schemaPath = join(projectDir, '.agents', 'project.schema.yaml');
  const yamlPath = join(projectDir, '.agents', 'project.yaml');
  if (!existsSync(schemaPath) || !existsSync(yamlPath)) { return false; }

  const schema = await readFile(schemaPath, 'utf8');
  // Drop the schema's banner: its leading comment run, plus the blank line
  // after it. Every other comment goes with `stripYamlComments`.
  const lines = schema.split('\n');
  let i = 0;
  while (i < lines.length && lines[i].startsWith('#')) { i += 1; }
  while (i < lines.length && lines[i].trim() === '') { i += 1; }
  if (i === 0 || i >= lines.length) { return false; } // not the shape we emit: leave it alone.

  await writeFile(yamlPath, `${CONSUMER_YAML_HEADER}\n${stripYamlComments(lines.slice(i).join('\n'))}`, 'utf8');
  log.dim('  Seeded .agents/project.yaml from the upstream schema (no maintainer values travel).');
  return true;
}

/** The project-owned overlay of the project instructions, and the generic stub that stands in for it. */
const PROJECT_INSTRUCTIONS = ['.agents', 'instructions', 'agent-project.md'] as const;
const PROJECT_INSTRUCTIONS_TEMPLATE = ['.agents', 'instructions', 'agent-project.md.template'] as const;

/**
 * Text only the boilerplate's OWN `agent-project.md` has any reason to carry. Twin of
 * `STUB_LEAK_PATTERNS` + `findStubLeaks` in `cli/lib/updater-instructions.ts`
 * (this package is published separately and cannot import from the repo):
 * `tests/smoke.test.ts` runs both gates over the same inputs and requires the
 * same verdict, so change them together.
 */
const STUB_LEAK_PATTERNS: readonly RegExp[] = [
  /accepted[ _]divergences?/i,
  /\bthe boilerplate itself\b/i,
  /\bbypass list\b/i,
  /\badmin credential\b/i,
  /\bstanding authorization\b/i,
];
const LEAK_LINE_MIN = 40;

function stubBodyLines(text: string): string[] {
  const lines = text.replace(/\r\n/g, '\n').split('\n');
  let start = 0;
  if (lines[0]?.trim() === '---') {
    const end = lines.findIndex((l, i) => i > 0 && l.trim() === '---');
    if (end !== -1) { start = end + 1; }
  }
  return lines.slice(start).map(l => l.trim()).filter(t => t !== '' && !t.startsWith('#'));
}

/** Number of stub lines that would leak the boilerplate's own overlay (0 = safe to ship). */
export function countStubLeaks(stub: string, ownProjectMd: string | null): number {
  const own = new Set(ownProjectMd === null ? [] : stubBodyLines(ownProjectMd).filter(t => t.length >= LEAK_LINE_MIN));
  return stubBodyLines(stub).filter(t => STUB_LEAK_PATTERNS.some(re => re.test(t)) || own.has(t)).length;
}

/**
 * Replace the boilerplate's OWN `.agents/instructions/agent-project.md` (it carries
 * this repository's git-strategy exception) with the generic stub the
 * template ships as `agent-project.md.template`. Same idea as
 * `seedProjectYamlFromSchema`: a new project inherits the template, never the
 * maintainer's file.
 *
 * Fail closed: a stub that fails the leak gate is not written, and the
 * maintainer's file is removed instead, so the project starts with no overlay
 * (`bun sync` delivers the stub later) rather than with someone else's
 * exception. A template that predates the split has neither file: no-op.
 */
export async function seedProjectInstructions(projectDir: string): Promise<'seeded' | 'removed' | 'absent'> {
  const target = join(projectDir, ...PROJECT_INSTRUCTIONS);
  const templatePath = join(projectDir, ...PROJECT_INSTRUCTIONS_TEMPLATE);
  const own = existsSync(target) ? await readFile(target, 'utf8') : null;
  if (existsSync(templatePath)) {
    const stub = await readFile(templatePath, 'utf8');
    if (countStubLeaks(stub, own) === 0) {
      await writeFile(target, stub, 'utf8');
      log.dim('  Seeded .agents/instructions/agent-project.md from the upstream stub (no maintainer rules travel).');
      return 'seeded';
    }
    log.warn('  .agents/instructions/agent-project.md.template carries the boilerplate\'s own text: not seeded.');
  }
  if (own === null) { return 'absent'; }
  await rm(target, { force: true });
  log.warn('  Removed the boilerplate\'s own .agents/instructions/agent-project.md; `bun sync` delivers the generic stub.');
  return 'removed';
}

/**
 * Reset the git-strategy PROVENANCE in a freshly scaffolded `.agents/project.yaml`.
 *
 * FALLBACK ONLY: `seedProjectYamlFromSchema` replaces it whenever the template
 * ships `.agents/project.schema.yaml`. A template tagged before the schema
 * existed still needs this, so it is kept rather than deleted.
 *
 * The boilerplate repo ships its `git_strategy:` block with the maintainer's own
 * provenance stamps: `meta.strategy_source: chosen`, `meta.policy_source:
 * accepted`, a `meta.policy_verified` date, and a `policy.accepted_divergences`
 * list whose entries name THIS repo's GitHub ruleset — all of which are false in
 * any other repository. The strategy itself (`solo-main`) and the policy VALUES
 * are kept as a sane shipped default; only the "someone decided and verified
 * this" claims are reset. With `strategy_source: inherited`, git-flow-master's
 * bootstrap offer fires on the consumer's first git action and they define
 * their own strategy explicitly.
 *
 * Same regex-line-edit pattern as the project_name rewrite: zero-dep, preserves
 * comments and formatting, and a template without the block (older tag) is a
 * silent no-op per field.
 *
 * Twin of `resetGitStrategyProvenance` in `cli/lib/git-strategy-provenance.ts`,
 * which the updater's `--adopt` path uses (this package is published
 * separately and cannot import from the repo). `tests/smoke.test.ts` runs both
 * over the same input and requires the same output: change them together.
 */
export async function resetGitStrategyMeta(projectDir: string): Promise<void> {
  const yamlPath = join(projectDir, '.agents', 'project.yaml');
  if (!existsSync(yamlPath)) { return; } // older template — rewriteProjectYaml already warned.

  let content = await readFile(yamlPath, 'utf8');
  if (!/^git_strategy:/m.test(content)) { return; } // template predates the block.

  const reset: string[] = [];
  for (const [field, value] of [
    ['strategy_source', 'inherited'],
    ['policy_source', 'declared'],
    ['policy_verified', 'null'],
  ] as Array<[string, string]>) {
    const next = resetYamlLeafValue(content, field, value);
    if (next !== null) {
      content = next;
      reset.push(`${field}=${value}`);
    }
  }

  const withoutDivergences = removeYamlBlock(content, 'accepted_divergences');
  if (withoutDivergences !== content) {
    content = withoutDivergences;
    reset.push('accepted_divergences removed');
  }

  await writeFile(yamlPath, content, 'utf8');
  if (reset.length > 0) {
    log.dim(`  Reset git_strategy provenance (${reset.join(', ')}).`);
  }
}

/**
 * Replace a scalar leaf's VALUE anywhere in the YAML (first occurrence),
 * preserving indentation and any trailing `#` comment. Returns null when the
 * field is absent.
 */
function resetYamlLeafValue(content: string, field: string, value: string): string | null {
  const pattern = new RegExp(`^([ \\t]*${escapeReg(field)}:)[^#\\n]*(#.*)?$`, 'm');
  if (!pattern.test(content)) { return null; }
  // Function replacer: a `$` inside the preserved comment must stay literal.
  return content.replace(pattern, (_m, head: string, comment?: string) =>
    `${head} ${value}${comment ? ` ${comment}` : ''}`);
}

/**
 * Remove a mapping key, its indented body, and the contiguous same-indent
 * comment header immediately above it. Returns the content unchanged when the
 * key is absent.
 */
function removeYamlBlock(content: string, field: string): string {
  const lines = content.split('\n');
  const keyRe = new RegExp(`^[ \\t]*${escapeReg(field)}:`);
  const keyIdx = lines.findIndex(l => keyRe.test(l));
  if (keyIdx === -1) { return content; }
  const indent = lines[keyIdx].match(/^[ \t]*/)![0];

  // Contiguous comment header at the same indent (documents the removed key).
  let start = keyIdx;
  while (start - 1 >= 0 && lines[start - 1].startsWith(`${indent}#`)) { start -= 1; }

  // Body: every line more indented than the key (blank lines tolerated).
  let end = keyIdx;
  for (let i = keyIdx + 1; i < lines.length; i += 1) {
    const line = lines[i];
    if (line.trim() === '') { continue; }
    const leading = line.match(/^[ \t]*/)![0];
    if (leading.length > indent.length) { end = i; continue; }
    break;
  }

  return [...lines.slice(0, start), ...lines.slice(end + 1)].join('\n');
}

export function initGitRepo(projectDir: string): void {
  // `git init -b <branch>` needs git >= 2.28 (Jul 2020). Ubuntu 20.04 ships
  // 2.25, Debian 10 ships 2.20, Catalina's CLT ship 2.24 — on those it exits
  // with "unknown switch `b`" and the caller's rollback deletes the whole
  // freshly scaffolded project over a branch name. Init plain, then point HEAD
  // at main via symbolic-ref, which every git version understands.
  const initRes = spawnSync('git', ['init'], { cwd: projectDir, stdio: ['ignore', 'pipe', 'pipe'] });
  if (initRes.status !== 0) {
    throw new CliError('BOOTSTRAP', 'git init failed.', initRes.stderr.toString());
  }

  // Before the first commit HEAD is an unborn ref, so this just renames the
  // branch the initial commit will land on. Non-fatal: a repo on `master` is
  // still a working repo.
  const headRes = spawnSync('git', ['symbolic-ref', 'HEAD', 'refs/heads/main'], {
    cwd: projectDir,
    stdio: ['ignore', 'pipe', 'pipe'],
  });
  if (headRes.status !== 0) {
    log.warn('  Could not set the default branch to main; continuing on git\'s default.');
  }

  const addRes = spawnSync('git', ['add', '.'], { cwd: projectDir, stdio: ['ignore', 'pipe', 'pipe'] });
  if (addRes.status !== 0) {
    throw new CliError('BOOTSTRAP', 'git add failed.', addRes.stderr.toString());
  }

  const commitRes = spawnSync(
    'git',
    ['commit', '-m', 'chore: initial commit from agentic-dev-boilerplate', '--no-verify'],
    { cwd: projectDir, stdio: ['ignore', 'pipe', 'pipe'] },
  );
  if (commitRes.status !== 0) {
    // Most likely: no git user.email/name configured. Surface a clear hint.
    throw new CliError(
      'BOOTSTRAP',
      'git commit failed.',
      `Stderr: ${commitRes.stderr.toString().trim()}\nHint: configure your git identity:\n  git config --global user.email "you@example.com"\n  git config --global user.name "Your Name"`,
    );
  }
  log.dim('  git init + initial commit done.');
}

/**
 * Paths that exist in the boilerplate repo but MUST NOT land in a freshly
 * bootstrapped consumer project. Examples: this CLI's own source under
 * `packages/`, and business/data maps specific to the template's own product.
 *
 * Updating the list requires republishing `create-agentic-dev`. That's the
 * intended cost: the scaffolder owns its own exclusion contract, no separate
 * `.template/manifest.json` to drift out of sync.
 */
export const TEMPLATE_EXCLUDES: readonly string[] = [
  'packages',
  // The boilerplate's own release history, versioned against the boilerplate
  // and the create-agentic-dev npm package. A fresh consumer project starts its
  // own history at 0.1.0 and would only be confused by ours.
  'CHANGELOG.md',
  // Boilerplate-only docs-hub workflow: publishes the "Planos" deck site
  // (homepage + decks under packages/, already excluded above) to
  // gh-pages. A consumer project has none of that content.
  '.github/workflows/pages.yml',
  // Boilerplate-only CI workflow: runs the template's own quality gates
  // (installer tests, registry checks) against the boilerplate repo. A consumer
  // project defines its own CI for its own stack.
  '.github/workflows/ci.yml',
  '.context/master-implementation-plan.md',
  // Jira catalogs are cached from the boilerplate's source workspace and must
  // not travel to a new project (otherwise `jira:sync-fields` errors with
  // "already populated" on first install).
  '.agents/jira-fields.json',
  '.agents/jira-workflows.json',
  // The maintainers' evidence signer: a project gets its own user's key from bun run edd signers.
  '.agents/edd/allowed_signers',
  // The boilerplate's own test fixtures. Mirrors BOILERPLATE_TEST_PATHS
  // (cli/lib/boilerplate-only.ts); a test holds the two lists equal.
  'scripts/lib/fixtures/git-policy-plan/bunkai-qa-engineering.plan.txt',
  'scripts/lib/fixtures/git-policy-plan/bunkai-qa-engineering.project.yaml',
  'scripts/lib/fixtures/git-policy-plan/dev-boilerplate.plan.txt',
  'scripts/lib/fixtures/git-policy-plan/dev-boilerplate.project.yaml',
  'scripts/lib/fixtures/git-policy-plan/qa-boilerplate.plan.txt',
  'scripts/lib/fixtures/git-policy-plan/qa-boilerplate.project.yaml',
  'scripts/lib/heavy-e2e.ts',
  'scripts/ui-setup-fixture.ts',
  'scripts/ui-up-fixture.ts',
];

/**
 * Repo-relative file paths the scaffold prunes at any depth: the tooling's own
 * unit tests and snapshots under `cli/` and `scripts/`, and the skills' tests
 * (they verify THIS repo; in a project the test runner picks them up).
 * Mirrors BOILERPLATE_TEST_PATTERNS (cli/lib/boilerplate-only.ts).
 */
export const TEMPLATE_EXCLUDE_PATTERNS: readonly RegExp[] = [
  /^(?:cli|scripts)\/.*\.test\.[cm]?[jt]s$/,
  /^(?:cli|scripts)\/(?:.*\/)?__snapshots__\//,
  /^\.agents\/skills\/[^/]+\/.*\.test\.[cm]?[jt]s$/,
];

/** Every file below `dir` (repo-relative, POSIX separators); empty when it is missing. */
function filesUnder(projectDir: string, dir: string): string[] {
  const abs = join(projectDir, dir);
  if (!existsSync(abs)) { return []; }
  const out: string[] = [];
  for (const entry of readdirSync(abs, { withFileTypes: true })) {
    const rel = `${dir}/${entry.name}`;
    if (entry.isDirectory()) { out.push(...filesUnder(projectDir, rel)); }
    else { out.push(rel); }
  }
  return out;
}

export const GUARD_EXAMPLE_DIR = 'packages/guard-example';

/**
 * First install only: copy the GUARD reference feature (`packages/guard-example/src/**`)
 * into the project's `src/` and its `guard-manifest.json` to the project root.
 * Runs BEFORE `pruneBootstrapExcludes` removes `packages/`. Never overwrites an
 * existing file. Adoption and `bun sync` never call it: the updater does not
 * sync `packages/` or `src/`. Returns the project-relative paths it created.
 */
export async function copyGuardExample(projectDir: string): Promise<string[]> {
  const copied: string[] = [];
  const pairs = [
    ...filesUnder(projectDir, `${GUARD_EXAMPLE_DIR}/src`).map(from => [from, from.slice(GUARD_EXAMPLE_DIR.length + 1)]),
    ...(existsSync(join(projectDir, GUARD_EXAMPLE_DIR, 'guard-manifest.json')) ? [[`${GUARD_EXAMPLE_DIR}/guard-manifest.json`, 'guard-manifest.json']] : []),
  ];
  for (const [from, to] of pairs) {
    const dest = join(projectDir, to);
    if (existsSync(dest)) { continue; }
    await mkdir(join(dest, '..'), { recursive: true });
    await copyFile(join(projectDir, from), dest);
    copied.push(to);
  }
  if (copied.length > 0) { log.dim(`  GUARD example copied: ${copied.join(', ')}`); }
  return copied;
}

/**
 * Delete every path in TEMPLATE_EXCLUDES from the freshly extracted
 * project. Security: paths are restricted to project-relative (no absolute
 * paths, no `..` traversal). Unsafe entries are skipped with a warning.
 */
export async function pruneBootstrapExcludes(projectDir: string): Promise<void> {
  let pruned = 0;
  for (const rel of TEMPLATE_EXCLUDES) {
    if (rel.startsWith('/') || rel.split(/[\\/]/).includes('..')) {
      log.warn(`  Skipped unsafe exclude path: ${rel}`);
      continue;
    }
    const abs = join(projectDir, rel);
    if (existsSync(abs)) {
      await rm(abs, { recursive: true, force: true });
      pruned++;
    }
  }
  // The tooling's own unit tests and snapshots, at any depth.
  for (const rel of ['cli', 'scripts', '.agents/skills'].flatMap(dir => filesUnder(projectDir, dir))) {
    if (!TEMPLATE_EXCLUDE_PATTERNS.some(re => re.test(rel))) { continue; }
    await rm(join(projectDir, rel), { force: true });
    pruned++;
  }
  log.dim(`  Pruned ${pruned} bootstrap-only path(s) from extracted project.`);
}
