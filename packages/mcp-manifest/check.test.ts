import { cpSync, mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

import { afterEach, describe, expect, test } from 'bun:test';

import { checkMcpManifest, DEFAULT_ROOT, readManifest, WHY_MAX_LENGTH } from './check.ts';

const dirs: string[] = [];

function copyOfRepoFiles(): string {
  const root = mkdtempSync(join(tmpdir(), 'mcp-manifest-'));
  dirs.push(root);
  for (const rel of ['.mcp.json', '.pi/mcp.json', 'opencode.jsonc', '.codex/config.toml', 'cli/install.ts', 'cli/doctor.ts', '.env.example', 'INSTALLER.md']) {
    mkdirSync(join(root, rel, '..'), { recursive: true });
    cpSync(join(DEFAULT_ROOT, rel), join(root, rel));
  }
  return root;
}

afterEach(() => {
  for (const d of dirs.splice(0)) { rmSync(d, { recursive: true, force: true }); }
});

describe('mcp manifest check', () => {
  test('the repository matches its manifest', () => {
    expect(checkMcpManifest()).toEqual([]);
  });

  test('every why-we-ask line is short', () => {
    for (const ask of readManifest().installerAsks) { expect(ask.why.length).toBeLessThanOrEqual(WHY_MAX_LENGTH); }
  });

  test('a server added to one host file only is reported', () => {
    const root = copyOfRepoFiles();
    writeFileSync(join(root, '.mcp.json'), JSON.stringify({ mcpServers: { context7: { command: 'bunx', args: ['-y', '@upstash/context7-mcp'] }, supabase: { command: 'bunx', args: [] } } }));
    const errors = checkMcpManifest(root);
    expect(errors.some(e => e.startsWith('.mcp.json declares supabase'))).toBe(true);
  });

  test('a shipped server whose launch line changed is reported', () => {
    const root = copyOfRepoFiles();
    writeFileSync(join(root, '.pi/mcp.json'), JSON.stringify({ mcpServers: { context7: { command: 'npx', args: ['context7'] } } }));
    expect(checkMcpManifest(root).some(e => e.includes('.pi/mcp.json: context7 launches npx'))).toBe(true);
  });

  test('a manifest that ships a second server makes every host file drift', () => {
    const manifest = readManifest();
    manifest.shippedLocal.push({ id: 'extra', transport: 'stdio', command: 'bunx', args: [], envVars: [], why: 'x' });
    const errors = checkMcpManifest(DEFAULT_ROOT, manifest);
    expect(errors.filter(e => e.includes('lacks extra')).length).toBe(4);
    expect(errors.some(e => e.includes('MCP_SERVER_SECRETS'))).toBe(true);
  });

  test('a changed remote endpoint or a changed why line is reported', () => {
    const manifest = readManifest();
    manifest.optInRemote[0].url = 'https://example.invalid/mcp';
    manifest.installerAsks[0].why = 'Something else.';
    const errors = checkMcpManifest(DEFAULT_ROOT, manifest);
    expect(errors.some(e => e.startsWith('OPT_IN_REMOTE_MCPS differs'))).toBe(true);
    expect(errors.some(e => e.startsWith('why of ATLASSIAN_URL differs'))).toBe(true);
  });

  test('an access token made active in .env.example or listed by the doctor is reported', () => {
    const root = copyOfRepoFiles();
    writeFileSync(join(root, '.env.example'), 'SUPABASE_ACCESS_TOKEN=\n');
    writeFileSync(join(root, 'cli/doctor.ts'), 'const DAY_ZERO_VARS = [\'SUPABASE_ACCESS_TOKEN\'];\n');
    const errors = checkMcpManifest(root);
    expect(errors.some(e => e.includes('.env.example sets SUPABASE_ACCESS_TOKEN'))).toBe(true);
    expect(errors.some(e => e.includes('cli/doctor.ts lists \'SUPABASE_ACCESS_TOKEN\''))).toBe(true);
  });
});
