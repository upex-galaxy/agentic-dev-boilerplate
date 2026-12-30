import type { StreamResult } from './install.ts';

import { describe, expect, test } from 'bun:test';

import { pushBranch } from './install.ts';
import { cloneFailure } from './lib/updater-core.ts';

const TLS = 'fatal: unable to access \'https://github.com/acme/app.git/\': SSL certificate problem: unable to get local issuer certificate';
const ok = (stdout = ''): StreamResult => ({ code: 0, stdout, stderr: '', timedOut: false });
const fail = (stderr: string): StreamResult => ({ code: 128, stdout: '', stderr, timedOut: false });

/** A scripted `runStreamed`: answers in order and records each git argv. */
function fake(results: StreamResult[]) {
  const calls: string[] = [];
  const run = async (_cmd: string, args: string[]): Promise<StreamResult> => {
    calls.push(args.join(' '));
    return results[calls.length - 1] ?? ok();
  };
  return { calls, run };
}

describe('the installer push step', () => {
  test('a Windows certificate failure is retried with schannel, saved for this repo only', async () => {
    const env: Record<string, string | undefined> = {};
    const git = fake([fail(TLS), ok(), ok(), ok('abc\trefs/heads/main')]);
    const r = await pushBranch('main', { run: git.run, platform: 'win32', env });
    expect(r).toMatchObject({ landed: true, verified: true, schannel: true });
    expect(git.calls).toEqual([
      'push -u origin main',
      '-c http.sslBackend=schannel push -u origin main',
      'config --local http.sslBackend schannel',
      'ls-remote --heads origin main',
    ]);
    expect(env.GIT_CONFIG_KEY_0).toBe('http.sslBackend');
    expect(git.calls.join('\n')).not.toMatch(/sslVerify|--global/);
  });

  test('a push that succeeded is not a failure when the remote cannot be asked', async () => {
    const git = fake([ok(), fail('fatal: unable to access: Could not resolve host: github.com')]);
    expect(await pushBranch('main', { run: git.run, platform: 'linux', env: {} })).toMatchObject({ landed: true, verified: false, schannel: false });
  });

  test('a branch the remote does not have is a failure', async () => {
    const git = fake([ok(), ok('')]);
    expect(await pushBranch('main', { run: git.run, platform: 'linux', env: {} })).toMatchObject({ landed: false });
  });

  test('a failed push is returned with its stderr and asks the remote nothing', async () => {
    const git = fake([fail(TLS)]);
    const r = await pushBranch('main', { run: git.run, platform: 'linux', env: {} });
    expect(r).toMatchObject({ landed: false, push: { stderr: TLS } });
    expect(git.calls).toEqual(['push -u origin main']);
  });
});

describe('the updater clone failure', () => {
  test('keeps stderr and says why', () => {
    const error = cloneFailure(TLS, { LANG: 'en_US.UTF-8' });
    expect(error.stderr).toBe(TLS);
    expect(error.message).toStartWith('CLONE_FAILED: Git could not validate the HTTPS certificate');
  });
});
