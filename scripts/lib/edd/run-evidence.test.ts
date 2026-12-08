import type { Repo } from './fixture.ts';

import { join, resolve } from 'node:path';
import { afterEach, describe, expect, test } from 'bun:test';

import { makeRepo, projectYaml } from './fixture.ts';
import { PLAN_SCHEMA } from './run-evidence.ts';

const EDD = resolve(import.meta.dir, '..', '..', 'edd.ts');

const repos: Repo[] = [];
function repo(): Repo {
  const r = makeRepo();
  repos.push(r);
  return r;
}
afterEach(() => {
  while (repos.length > 0) { repos.pop()?.cleanup(); }
});

const CONTRACT = `evidence:
  static:
    - { id: lint, cmd: 'true', where: [pre-push, ci] }
  agentic:
    - { id: specs, kind: test-run, tool: bun, envs: [local], min_depth: standard, cmd: 'bun test {changed} --reporter=junit --reporter-outfile={out}/junit.xml' }
    - { id: smoke, kind: test-run, tool: playwright, envs: [staging], min_depth: standard, cmd: 'run-smoke {url}' }
  depth:
    default: none
    rules:
      - { paths: ['**/*.md'], depth: none }
      - { paths: ['tests/**'], depth: standard }
  human:
    paths: ['.github/workflows/**', 'scripts/edd.ts']
    keys: [evidence, git_strategy.policy]
`;

function run(cwd: string, args: string[]): { code: number, out: string, err: string } {
  const p = Bun.spawnSync(['bun', EDD, ...args], { cwd, stdout: 'pipe', stderr: 'pipe' });
  return { code: p.exitCode ?? 1, out: p.stdout.toString(), err: p.stderr.toString() };
}

describe('edd plan --json', () => {
  test('prints the base contract\'s required checks with the commands CI runs and whether it can run each', () => {
    const r = repo();
    const base = r.commit('chore: base', { '.agents/project.yaml': projectYaml(CONTRACT) });
    r.git('update-ref', 'refs/remotes/origin/main', base);
    const head = r.commit('test: a spec', { 'tests/a.test.ts': '1\n' });
    const out = join(r.dir, '..', 'run', 'checks');
    const res = run(r.dir, ['plan', '--json', '--base', base, '--out', out]);
    expect(res.code).toBe(0);
    const plan = JSON.parse(res.out.trim()) as { schema: string, base: string, head: string, depth: string, patch_id: string, contract_digest: string, protected: string[], checks: { id: string, env: string, run: string | null, runnable: boolean, why: string | null }[] };
    expect(plan).toMatchObject({ schema: PLAN_SCHEMA, base, head, depth: 'standard', protected: ['main'] });
    expect(plan.patch_id).toMatch(/^[0-9a-f]{40}$/);
    expect(plan.contract_digest).toMatch(/^sha256:/);
    const specs = plan.checks.find(c => c.id === 'specs');
    expect(specs).toMatchObject({ env: 'local', runnable: true, why: null });
    expect(specs?.run).toBe(`bun test 'tests/a.test.ts' --reporter=junit --reporter-outfile=${join(out, 'specs', 'local')}/junit.xml`);
    expect(plan.checks.find(c => c.id === 'smoke')).toMatchObject({ env: 'staging', runnable: false, run: null });
  });

  test('a docs-only change plans no check', () => {
    const r = repo();
    const base = r.commit('chore: base', { '.agents/project.yaml': projectYaml(CONTRACT) });
    r.git('update-ref', 'refs/remotes/origin/main', base);
    r.commit('docs: x', { 'README.md': 'x\n' });
    const res = run(r.dir, ['plan', '--json', '--base', base, '--out', join(r.dir, '..', 'run')]);
    expect(res.code).toBe(0);
    expect(JSON.parse(res.out.trim())).toMatchObject({ depth: 'none', checks: [] });
  });
});
