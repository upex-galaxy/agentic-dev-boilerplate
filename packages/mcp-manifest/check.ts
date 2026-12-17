#!/usr/bin/env bun
/**
 * @fileoverview Anti-drift check for the MCP manifest (owner decision D5,
 * 2026-12-17). Boilerplate-maintenance tooling only: it lives under `packages/`,
 * which the scaffold prunes and no updater component delivers, so a project
 * never receives it (see README.md and the boundary test).
 *
 * Compares `mcp-manifest.json` with the four project MCP files, the installer
 * and doctor constants, the harness-level lists, the variable manifest,
 * `.env.example` and the installer docs. Prints one line per drift, exits 1.
 */

import { existsSync, readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

import { MCP_SERVER_SECRETS } from '../../cli/install.ts';
import { stripJsonComments, stripTrailingCommas } from '../../cli/lib/agent-compatibility-contracts.ts';
import { HARNESS_LEVEL_MCPS, OPT_IN_REMOTE_MCPS } from '../../cli/lib/harness-level-mcps.ts';
import { criticalVars, VAR_MANIFEST } from '../../cli/lib/variables-manifest.ts';

export const WHY_MAX_LENGTH = 90;

export interface McpManifest {
  version: number
  shippedLocal: Array<{ id: string, transport: string, command: string, args: string[], envVars: string[], why: string }>
  notShipped: string[]
  optInRemote: Array<{ id: string, optIn: string, capability: string, url: string | null, auth: string, formerEnvVar: string, source: string }>
  harnessLevel: Array<{ id: string, capability: string, urlHost: string }>
  installerAsks: Array<{ name: string, why: string }>
  neverAsked: Array<{ name: string, reason: string }>
}

const HERE = dirname(fileURLToPath(import.meta.url));
export const DEFAULT_ROOT = resolve(HERE, '..', '..');

export function readManifest(): McpManifest {
  return JSON.parse(readFileSync(join(HERE, 'mcp-manifest.json'), 'utf8')) as McpManifest;
}

interface HostServer { command?: string, args?: string[], envKeys: string[] }

function readText(root: string, rel: string): string | null {
  const abs = join(root, rel);
  return existsSync(abs) ? readFileSync(abs, 'utf8') : null;
}

function hostServers(root: string, errors: string[]): Record<string, Record<string, HostServer>> {
  const out: Record<string, Record<string, HostServer>> = {};
  const json = (rel: string, key: string, jsonc: boolean): Record<string, HostServer> => {
    const text = readText(root, rel);
    if (text === null) { errors.push(`${rel} is missing`); return {}; }
    const parsed: Record<string, Record<string, Record<string, unknown>>> = JSON.parse(jsonc ? stripTrailingCommas(stripJsonComments(text)) : text);
    const servers: Record<string, HostServer> = {};
    for (const [id, s] of Object.entries(parsed[key] ?? {})) {
      const cmd = s.command;
      const list = Array.isArray(cmd) ? (cmd as string[]) : undefined;
      servers[id] = {
        command: list ? list[0] : (cmd as string | undefined),
        args: list ? list.slice(1) : (s.args as string[] | undefined),
        envKeys: Object.keys((s.env ?? s.environment ?? {})),
      };
    }
    return servers;
  };
  out['.mcp.json'] = json('.mcp.json', 'mcpServers', false);
  out['.pi/mcp.json'] = json('.pi/mcp.json', 'mcpServers', false);
  out['opencode.jsonc'] = json('opencode.jsonc', 'mcp', true);
  const toml = readText(root, '.codex/config.toml');
  if (toml === null) { errors.push('.codex/config.toml is missing'); out['.codex/config.toml'] = {}; }
  else {
    const parsed = Bun.TOML.parse(toml) as { mcp_servers?: Record<string, { command?: string, args?: string[], env?: object }> };
    out['.codex/config.toml'] = Object.fromEntries(Object.entries(parsed.mcp_servers ?? {}).map(([id, s]) => [id, { command: s.command, args: s.args, envKeys: Object.keys(s.env ?? {}) }]));
  }
  return out;
}

export function checkMcpManifest(root: string = DEFAULT_ROOT, manifest: McpManifest = readManifest()): string[] {
  const errors: string[] = [];
  const shipped = manifest.shippedLocal.map(s => s.id).sort();

  for (const [file, servers] of Object.entries(hostServers(root, errors))) {
    const ids = Object.keys(servers).sort();
    for (const id of manifest.notShipped) {
      if (ids.includes(id)) { errors.push(`${file} declares ${id}, which the manifest lists as not shipped`); }
    }
    for (const id of ids.filter(i => !shipped.includes(i) && !manifest.notShipped.includes(i))) { errors.push(`${file} declares ${id}, absent from the manifest's shippedLocal`); }
    for (const spec of manifest.shippedLocal) {
      const s = servers[spec.id];
      if (!s) { errors.push(`${file} lacks ${spec.id}, declared in the manifest`); continue; }
      if (s.command !== spec.command || JSON.stringify(s.args ?? []) !== JSON.stringify(spec.args)) {
        errors.push(`${file}: ${spec.id} launches ${s.command} ${(s.args ?? []).join(' ')}, the manifest says ${spec.command} ${spec.args.join(' ')}`);
      }
    }
  }

  const secretIds = Object.keys(MCP_SERVER_SECRETS).sort();
  if (JSON.stringify(secretIds) !== JSON.stringify(shipped)) { errors.push(`MCP_SERVER_SECRETS in cli/install.ts lists [${secretIds.join(', ')}], the manifest ships [${shipped.join(', ')}]`); }
  for (const spec of manifest.shippedLocal) {
    const vars = [...(MCP_SERVER_SECRETS[spec.id] ?? [])].sort();
    if (JSON.stringify(vars) !== JSON.stringify([...spec.envVars].sort())) { errors.push(`MCP_SERVER_SECRETS.${spec.id} is [${vars.join(', ')}], the manifest says [${spec.envVars.join(', ')}]`); }
  }
  const installer = readText(root, 'cli/install.ts') ?? '';
  const canonical = /const CANONICAL_MCPS = \[([^\]]*)\]/.exec(installer)?.[1].split(',').map(s => s.trim().replace(/['"]/g, '')).filter(Boolean).sort();
  if (JSON.stringify(canonical) !== JSON.stringify(shipped)) { errors.push(`CANONICAL_MCPS in cli/install.ts is [${(canonical ?? []).join(', ')}], the manifest ships [${shipped.join(', ')}]`); }

  const same = (label: string, actual: unknown, expected: unknown): void => {
    if (JSON.stringify(actual) !== JSON.stringify(expected)) { errors.push(`${label} differs from the manifest: ${JSON.stringify(actual)} vs ${JSON.stringify(expected)}`); }
  };
  same('HARNESS_LEVEL_MCPS', HARNESS_LEVEL_MCPS.map(m => ({ id: m.id, capability: m.capability, urlHost: m.urlHost })), manifest.harnessLevel);
  same('OPT_IN_REMOTE_MCPS', OPT_IN_REMOTE_MCPS.map(m => ({ id: m.id, optIn: m.optIn, capability: m.capability, url: m.url, auth: m.auth.startsWith('OAuth') ? 'oauth' : m.auth, formerEnvVar: m.formerEnvVar, source: m.source })), manifest.optInRemote);

  same('the variables the installer asks (critical in VAR_MANIFEST)', criticalVars('jira').map(v => v.name).sort(), manifest.installerAsks.map(a => a.name).sort());
  for (const ask of manifest.installerAsks) {
    const spec = VAR_MANIFEST.find(v => v.name === ask.name);
    if (!spec) { errors.push(`installerAsks names ${ask.name}, unknown to VAR_MANIFEST`); continue; }
    if (spec.why !== ask.why) { errors.push(`why of ${ask.name} differs: VAR_MANIFEST "${spec.why}" vs manifest "${ask.why}"`); }
  }
  for (const spec of VAR_MANIFEST.filter(v => v.critical || v.optIn !== undefined)) {
    if (!spec.why || spec.why.length > WHY_MAX_LENGTH) { errors.push(`${spec.name} needs a "why we ask" line of at most ${WHY_MAX_LENGTH} characters`); }
  }

  const doctor = readText(root, 'cli/doctor.ts') ?? '';
  const example = readText(root, '.env.example') ?? '';
  for (const never of manifest.neverAsked) {
    if (Object.values(MCP_SERVER_SECRETS).flat().includes(never.name)) { errors.push(`${never.name} is in MCP_SERVER_SECRETS but the manifest says it is never asked`); }
    if (criticalVars('jira').some(v => v.name === never.name)) { errors.push(`${never.name} is critical in VAR_MANIFEST but the manifest says it is never asked`); }
    if (doctor.includes(`'${never.name}'`)) { errors.push(`cli/doctor.ts lists '${never.name}', which the manifest says is never asked`); }
    if (new RegExp(`^${never.name}=`, 'm').test(example)) { errors.push(`.env.example sets ${never.name} as an active key; keep it commented (optional CI secret)`); }
  }

  const docs = readText(root, 'INSTALLER.md') ?? '';
  for (const m of manifest.optInRemote) {
    const marker = m.url ?? '/mcp-server/http';
    if (!docs.includes(marker)) { errors.push(`INSTALLER.md does not document the ${m.id} remote MCP (${marker})`); }
  }
  for (const a of manifest.installerAsks) {
    if (!docs.includes(a.why)) { errors.push(`INSTALLER.md does not carry the why-we-ask line of ${a.name}`); }
  }
  return errors;
}

if (import.meta.main) {
  const errors = checkMcpManifest();
  if (errors.length === 0) { console.log('mcp-manifest: no drift'); }
  else {
    for (const e of errors) { console.error(`mcp-manifest: ${e}`); }
    process.exit(1);
  }
}
