import type { ArtifactRef, AttestedCheck } from './attest.ts';
import type { AgenticCheck, LoadedContract } from './contract.ts';
import type { AgenticVerdict } from './verify.ts';

import { existsSync, lstatSync, readdirSync, readFileSync } from 'node:fs';
import { join, relative } from 'node:path';

import { claimFor } from './attest.ts';
import { sha256 } from './contract.ts';
import { globMatch } from './depth.ts';
import { changedFiles, rangeCount } from './git.ts';
import { DiffTooLarge, MAX_DIFF_BYTES, patchId } from './patch-id.ts';
import { changeDepthWithKeys, coverageProblems, findEvidenceCommit, MAX_COMMITS } from './verify.ts';

export const PLAN_SCHEMA = 'edd-plan/1';
export const RUN_SCHEMA = 'edd-run/1';
export const RUN_WORKFLOW = '.github/workflows/edd-run.yml';
export const RUN_MANIFEST = 'run-manifest.json';
export const RUN_CHECKS_DIR = 'checks';
export const RUNNER_FILES = [RUN_WORKFLOW, 'scripts/edd.ts', 'scripts/lib/edd/**'];
export const REVIEW_CONTEXT = 'edd/review';
export const JUDGE = 'edd-judge';
export const CI_ENV = 'local';
const ATTESTABLE = new Set(['test-run', 'screenshots']);
const MAX_MANIFEST_BYTES = 1024 * 1024;

export interface PlanEntry { id: string, kind: string, env: string, cmd: string | null, run: string | null, out: string, runnable: boolean, why: string | null }

export function notRunnable(c: AgenticCheck, env: string): string | null {
  if (env !== CI_ENV) { return `runs against the ${env} deployment, which the CI run does not reach yet`; }
  if (!ATTESTABLE.has(c.kind)) { return `a ${c.kind} check is not attestable by a tool`; }
  if (!c.cmd) { return 'the contract declares no cmd for it, so CI has nothing to run'; }
  return null;
}

export function ciEnvs(c: AgenticCheck, deep: boolean): string[] {
  if (deep) { return c.envs; }
  return [c.envs.includes(CI_ENV) ? CI_ENV : c.envs[0]].filter((e): e is string => typeof e === 'string');
}

export interface RunManifestCheck { id: string, env: string, exit: number }
export interface RunManifest { schema: string, head_sha: string, base_sha: string, run_id: string, run_attempt: string, event: string, plan: { patch_id: string, contract_digest: string } | null, checks: RunManifestCheck[] }

const str = (v: unknown): v is string => typeof v === 'string';

export function readManifest(dir: string): { manifest: RunManifest } | { problem: string } {
  const path = join(dir, RUN_MANIFEST);
  if (!existsSync(path)) { return { problem: `the run artifact has no ${RUN_MANIFEST}` }; }
  const st = lstatSync(path);
  if (!st.isFile()) { return { problem: `${RUN_MANIFEST} is not a regular file` }; }
  if (st.size > MAX_MANIFEST_BYTES) { return { problem: `${RUN_MANIFEST} is over ${MAX_MANIFEST_BYTES} bytes` }; }
  let raw: unknown;
  try { raw = JSON.parse(readFileSync(path, 'utf8')); }
  catch { return { problem: `${RUN_MANIFEST} is not JSON` }; }
  if (raw === null || typeof raw !== 'object' || Array.isArray(raw)) { return { problem: `${RUN_MANIFEST} is not a JSON object` }; }
  const o = raw as Record<string, unknown>;
  if (o.schema !== RUN_SCHEMA) { return { problem: `${RUN_MANIFEST} schema is not ${RUN_SCHEMA}` }; }
  for (const k of ['head_sha', 'base_sha', 'run_id', 'run_attempt', 'event']) {
    if (!str(o[k])) { return { problem: `${RUN_MANIFEST} ${k} is not a string` }; }
  }
  if (!Array.isArray(o.checks)) { return { problem: `${RUN_MANIFEST} checks is not a list` }; }
  const checks: RunManifestCheck[] = [];
  for (const [i, c] of o.checks.entries()) {
    const e = c as Record<string, unknown> | null;
    if (e === null || typeof e !== 'object' || !str(e.id) || !str(e.env) || typeof e.exit !== 'number') { return { problem: `${RUN_MANIFEST} checks[${i}] needs a string id and env and a number exit` }; }
    checks.push({ id: e.id, env: e.env, exit: e.exit });
  }
  const p = o.plan as Record<string, unknown> | null | undefined;
  const plan = p && typeof p === 'object' && str(p.patch_id) && str(p.contract_digest) ? { patch_id: p.patch_id, contract_digest: p.contract_digest } : null;
  return { manifest: { schema: RUN_SCHEMA, head_sha: o.head_sha as string, base_sha: o.base_sha as string, run_id: o.run_id as string, run_attempt: o.run_attempt as string, event: o.event as string, plan, checks } };
}

export function linksIn(dir: string): string[] {
  const out: string[] = [];
  const scan = (d: string): void => {
    for (const name of readdirSync(d).sort()) {
      const p = join(d, name);
      const st = lstatSync(p);
      if (st.isSymbolicLink()) { out.push(relative(dir, p)); }
      else if (st.isDirectory()) { scan(p); }
    }
  };
  if (lstatSync(dir).isSymbolicLink()) { return ['.']; }
  scan(dir);
  return out;
}

function filesIn(dir: string): string[] {
  const out: string[] = [];
  for (const name of readdirSync(dir).sort()) {
    const p = join(dir, name);
    const st = lstatSync(p);
    if (st.isDirectory()) { out.push(...filesIn(p)); }
    else if (st.isFile()) { out.push(p); }
  }
  return out;
}

export function isRunWorkflow(path: string): boolean {
  return path === RUN_WORKFLOW || path.startsWith(`${RUN_WORKFLOW}@`);
}

export function runnerFilesChanged(files: string[]): string[] {
  return files.filter(f => RUNNER_FILES.some(p => globMatch(p, f)));
}

export type ReviewState = 'success' | 'failure' | 'error' | 'pending' | 'absent' | 'unknown';
export interface RunMeta { id: string, attempt: number, path: string, event: string, headSha: string }
export interface RunEvidenceInput {
  cwd: string
  base: string
  head: string
  loaded: LoadedContract
  dir: string | null
  run: RunMeta
  review?: () => ReviewState
  limits?: { commits?: number, diffBytes?: number }
}
export interface RunVerdict extends AgenticVerdict { source: 'ci-run' | 'evidence-commit', run: RunMeta, runnerFiles: string[] }

export function verifyRunEvidence(input: RunEvidenceInput): RunVerdict {
  const { cwd, base, head, loaded, run } = input;
  const v: RunVerdict = { ok: false, required: [], depth: 'none', depthReasons: [], patchId: 'unknown', evidenceCommit: null, signature: 'absent', signer: null, checks: [], problems: [], source: 'ci-run', run, runnerFiles: [] };
  const problems = v.problems;
  if (!isRunWorkflow(run.path)) {
    problems.push(`the run came from ${run.path || 'an unnamed workflow'}, not ${RUN_WORKFLOW}: only that workflow's runs are judged`);
    return v;
  }
  if (run.headSha !== head) {
    problems.push(`the run is of ${run.headSha.slice(0, 12)}, the judged head is ${head.slice(0, 12)}`);
    return v;
  }
  const maxCommits = input.limits?.commits ?? MAX_COMMITS;
  const count = rangeCount(cwd, base, head);
  if (count > maxCommits) {
    problems.push(`the range has ${count} commits, over the ${maxCommits}-commit cap: verification refused, split the change`);
    return v;
  }
  try { v.patchId = patchId(cwd, base, head, input.limits?.diffBytes ?? MAX_DIFF_BYTES); }
  catch (e) {
    if (!(e instanceof DiffTooLarge)) { throw e; }
    problems.push(`${e.message}; verification refused`);
    return v;
  }
  const files = changedFiles(cwd, base, head);
  const keyed = changeDepthWithKeys(cwd, base, files, head, loaded);
  v.depth = keyed.depth;
  v.depthReasons = [...keyed.reasons];
  v.required = keyed.required.map(r => r.id);
  v.runnerFiles = runnerFilesChanged(files);
  if (v.runnerFiles.length > 0) {
    const state = input.review ? input.review() : 'absent';
    const list = v.runnerFiles.slice(0, 5).join(', ');
    v.depthReasons.push(`the change edits the CI runner's own files (${list}), so the run executed the change's runner and its output alone proves nothing`);
    if (state !== 'success') { problems.push(`the change edits the CI runner's own files (${list}) and the head has no ${REVIEW_CONTEXT} success (it reads ${state}): the review agent must pass it`); }
  }
  if (keyed.required.length > 0) { problems.push(...checkProblems(input, v, keyed.required)); }
  v.problems = [...new Set(problems)];
  v.ok = v.problems.length === 0;
  return v;
}

function checkProblems(input: RunEvidenceInput, v: RunVerdict, required: AgenticCheck[]): string[] {
  const { head, loaded, run, dir } = input;
  const ids = required.map(r => r.id).join(', ');
  if (dir === null || !existsSync(dir)) { return [`depth ${v.depth} requires ${ids} and the run ${run.id} left no artifact to read: rerun EDD Run`]; }
  const links = linksIn(dir);
  if (links.length > 0) { return [`the run artifact holds symbolic links (${links.slice(0, 5).join(', ')}): refused, the judge reads only regular files`]; }
  const read = readManifest(dir);
  if ('problem' in read) { return [read.problem]; }
  const m = read.manifest;
  const out: string[] = [];
  if (m.head_sha !== head) { out.push(`${RUN_MANIFEST} names head ${m.head_sha.slice(0, 12)}, the run is of ${head.slice(0, 12)}`); }
  if (m.run_id !== run.id) { out.push(`${RUN_MANIFEST} names run ${m.run_id}, the artifact was downloaded from run ${run.id}`); }
  if (m.plan?.contract_digest !== loaded.digest) { out.push(`the run planned against contract ${m.plan?.contract_digest ?? 'none'}; the base contract is ${loaded.digest}: rerun EDD Run`); }
  if (m.plan?.patch_id !== v.patchId) { out.push(`the run measured patch id ${m.plan?.patch_id ?? 'none'}, the change is ${v.patchId}: rerun EDD Run`); }
  for (const c of required) {
    for (const env of ciEnvs(c, v.depth === 'deep')) {
      const why = notRunnable(c, env);
      if (why !== null) { out.push(`${c.id}/${env}: ${why}`); continue; }
      const ran = m.checks.find(x => x.id === c.id && x.env === env);
      if (!ran) { out.push(`${c.id}/${env}: ${RUN_MANIFEST} lists no run of this check`); continue; }
      const envDir = join(dir, RUN_CHECKS_DIR, c.id, env);
      if (!existsSync(envDir)) { out.push(`${c.id}/${env}: the run left no ${RUN_CHECKS_DIR}/${c.id}/${env}/ folder`); continue; }
      const claim = claimFor(c, env, envDir);
      if (ran.exit !== 0) { out.push(`${c.id}/${env}: its command exited ${ran.exit}`); }
      if ('problem' in claim) { out.push(`${c.id}/${env}: ${claim.problem}`); }
      const artifacts: ArtifactRef[] = filesIn(envDir).map((f) => {
        const bytes = readFileSync(f);
        return { path: relative(envDir, f), sha256: sha256(bytes), bytes: bytes.length };
      });
      const check: AttestedCheck = { id: c.id, verdict: ran.exit === 0 && !('problem' in claim) ? 'pass' : 'fail', verdict_by: JUDGE, env, artifacts, ...('claim' in claim ? { claim: claim.claim } : {}) };
      v.checks.push(check);
    }
  }
  out.push(...coverageProblems(required, v.checks, v.depth));
  return out;
}

export function judgeRange(input: RunEvidenceInput & { legacy: () => AgenticVerdict }): RunVerdict {
  const evidence = findEvidenceCommit(input.cwd, input.base, input.head);
  if (evidence === null) { return verifyRunEvidence(input); }
  const legacy = input.legacy();
  return { ...legacy, source: 'evidence-commit', run: input.run, runnerFiles: runnerFilesChanged(changedFiles(input.cwd, input.base, input.head)) };
}
