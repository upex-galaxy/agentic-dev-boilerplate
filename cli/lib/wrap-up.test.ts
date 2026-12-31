import { describe, expect, test } from 'bun:test';
import { agentOpeners, pendingMcps } from './wrap-up.ts';

describe('agentOpeners', () => {
  test('lists only the selected agents, none preferred over the others', () => {
    expect(agentOpeners(['codex'])).toEqual([{ label: 'Codex', cmd: 'codex' }]);
    expect(agentOpeners(['antigravity', 'claude-code']).map(a => a.cmd)).toEqual(['claude', 'agy']);
    expect(agentOpeners([])).toEqual([]);
  });
});

describe('pendingMcps', () => {
  const required = { context7: [], alpha: ['ALPHA_HOST', 'ALPHA_USER'], beta: ['BETA_URL'] };

  test('names each server that is not ready with the variables it still lacks', () => {
    const pending = pendingMcps(
      ['context7', 'alpha', 'beta'],
      { context7: 'configured-no-key', alpha: 'placeholder', beta: 'placeholder' },
      required,
      name => name === 'ALPHA_HOST',
    );
    expect(pending.map(p => [p.id, p.missing])).toEqual([['alpha', ['ALPHA_USER']], ['beta', ['BETA_URL']]]);
  });

  test('nothing is pending when every server is ready', () => {
    expect(pendingMcps(['context7'], { context7: 'configured-no-key' }, required, () => false)).toEqual([]);
  });
});
