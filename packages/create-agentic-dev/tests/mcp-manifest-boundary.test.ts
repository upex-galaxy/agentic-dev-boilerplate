import { cpSync, existsSync, mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, statSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';

import { afterEach, describe, expect, test } from 'bun:test';

import { COMPONENTS } from '../../../cli/update-boilerplate.ts';
import { pruneBootstrapExcludes, TEMPLATE_EXCLUDES } from '../src/prepare.ts';

const REPO = resolve(import.meta.dir, '..', '..', '..');
const MANIFEST_DIR = 'packages/mcp-manifest';
const dirs: string[] = [];

function tmp(): string {
  const d = mkdtempSync(join(tmpdir(), 'mcp-boundary-'));
  dirs.push(d);
  return d;
}

function trackedFiles(): string[] {
  const r = Bun.spawnSync(['git', 'ls-files', '--cached', '--others', '--exclude-standard'], { cwd: REPO });
  return r.stdout.toString().split('\n').filter(f => f !== '' && existsSync(join(REPO, f)) && statSync(join(REPO, f)).isFile());
}

function walk(root: string, rel = ''): string[] {
  return readdirSync(join(root, rel)).flatMap((n) => {
    const p = rel === '' ? n : `${rel}/${n}`;
    return statSync(join(root, p)).isDirectory() ? walk(root, p) : [p];
  });
}

afterEach(() => {
  for (const d of dirs.splice(0)) { rmSync(d, { recursive: true, force: true }); }
});

describe('the MCP manifest never reaches a downstream project (owner decision D5)', () => {
  test('install dry run: the repo as a new project is scaffolded and no manifest file, check or workflow step is left', async () => {
    const project = tmp();
    for (const f of trackedFiles()) {
      mkdirSync(join(project, dirname(f)), { recursive: true });
      cpSync(join(REPO, f), join(project, f));
    }
    expect(existsSync(join(project, MANIFEST_DIR, 'mcp-manifest.json'))).toBe(true);

    await pruneBootstrapExcludes(project);

    const left = walk(project).filter(f => f.includes('mcp-manifest'));
    expect(left).toEqual([]);
    expect(existsSync(join(project, MANIFEST_DIR))).toBe(false);
    expect(existsSync(join(project, '.github/workflows/ci.yml'))).toBe(false);
    const mentions = walk(project).filter(f => !f.startsWith('node_modules/') && /\.(?:ts|json|ya?ml|md|sh|toml|jsonc)$/.test(f) && readFileSync(join(project, f), 'utf8').includes('mcp-manifest'));
    expect(mentions).toEqual([]);
  });

  test('the workflow that runs the check is itself pruned, and no other workflow, script or package script names it', () => {
    expect(TEMPLATE_EXCLUDES).toContain('packages');
    expect(TEMPLATE_EXCLUDES).toContain('.github/workflows/ci.yml');
    expect(readFileSync(join(REPO, '.github/workflows/ci.yml'), 'utf8')).toContain('packages/mcp-manifest/check.ts');
    const outside = trackedFiles().filter(f => !f.startsWith(`${MANIFEST_DIR}/`) && f !== '.github/workflows/ci.yml' && !f.startsWith('packages/') && !/^CHANGELOG\.md$/.test(f) && !/\.test\.[cm]?[jt]s$/.test(f));
    const offenders = outside.filter(f => readFileSync(join(REPO, f), 'utf8').includes('mcp-manifest'));
    expect(offenders).toEqual([]);
  });

  test('no synced updater component covers packages/mcp-manifest or lists its files', () => {
    for (const c of COMPONENTS) {
      for (const p of c.paths) {
        expect(`${MANIFEST_DIR}/`.startsWith(`${p === '.' ? '' : `${p}/`}`) && p !== '.').toBe(false);
      }
      for (const f of c.files ?? []) { expect(f.includes('mcp-manifest')).toBe(false); }
      expect(c.paths).not.toContain('packages');
    }
  });

  test('the installer never reads the manifest at runtime', () => {
    for (const f of ['cli/install.ts', 'cli/doctor.ts', 'cli/lib/harness-level-mcps.ts', 'cli/lib/mcp-optin.ts', 'scripts/git-policy.ts']) {
      expect(readFileSync(join(REPO, f), 'utf8').includes('mcp-manifest')).toBe(false);
    }
  });
});
