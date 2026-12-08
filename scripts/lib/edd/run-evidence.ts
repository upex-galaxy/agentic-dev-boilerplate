import type { AgenticCheck } from './contract.ts';

export const PLAN_SCHEMA = 'edd-plan/1';
export const CI_ENV = 'local';
const ATTESTABLE = new Set(['test-run', 'screenshots']);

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
