/**
 * Shared file: byte-identical in agentic-qa-boilerplate and agentic-dev-boilerplate.
 */
import type { GitFailure } from './git-errors.ts';

import { describe, expect, test } from 'bun:test';

import { activateSchannel, classifyGitFailure, gitFailureMessage, gitWithSchannelRetry, isCertificateError } from './git-errors.ts';

/** The stderr of the incident that opened this module. */
const INCIDENT = 'fatal: unable to access \'https://github.com/acme/app.git/\': SSL certificate problem: unable to get local issuer certificate\n';
const HOOK = 'error: failed to push some refs to \'https://github.com/acme/app.git\'\n';

const CASES: [string, GitFailure][] = [
  [INCIDENT, 'tls'],
  ['fatal: unable to access \'https://github.com/a/b.git/\': SSL certificate problem: self-signed certificate in certificate chain', 'tls'],
  ['fatal: unable to access \'x\': schannel: next InitializeSecurityContext failed: SEC_E_UNTRUSTED_ROOT (0x80090325)', 'tls'],
  ['fatal: unable to access \'x\': schannel: next InitializeSecurityContext failed: CRYPT_E_NO_REVOCATION_CHECK (0x80092012)', 'tls-revocation'],
  ['remote: Permission to acme/app.git denied to someone.\nfatal: unable to access \'x\': The requested URL returned error: 403', 'auth'],
  ['fatal: could not read Username for \'https://github.com\': terminal prompts disabled', 'auth'],
  [' ! [remote rejected] main -> main (refusing to allow an OAuth App to create or update workflow `.github/workflows/ci.yml` without `workflow` scope)', 'workflow-scope'],
  [` ! [rejected] main -> main (non-fast-forward)\n${HOOK}`, 'rejected'],
  ['fatal: unable to access \'x\': Could not resolve host: github.com', 'network'],
  [`lint failed\n${HOOK}`, 'hook'],
  [`fatal: the remote end hung up unexpectedly\n${HOOK}`, 'unknown'],
  ['something else entirely', 'unknown'],
];

describe('classifyGitFailure', () => {
  test.each(CASES)('%s', (stderr, expected) => {
    expect(classifyGitFailure(stderr, false)).toBe(expected);
  });

  test('a timeout wins over whatever was printed', () => {
    expect(classifyGitFailure(INCIDENT, true)).toBe('timeout');
  });

  test('only a hook failure names pre-push, in both languages', () => {
    const all: GitFailure[] = ['tls', 'tls-revocation', 'auth', 'workflow-scope', 'rejected', 'network', 'timeout', 'unknown'];
    for (const lang of ['es', 'en'] as const) {
      for (const f of all) { expect(gitFailureMessage(f, lang)).not.toContain('pre-push'); }
      expect(gitFailureMessage('hook', lang)).toContain('pre-push');
    }
  });

  test('the evidence shown carries no credential from a URL', () => {
    const message = gitFailureMessage('unknown', 'en', 'fatal: https://x-access-token:abc123@github.com/a/b.git broke');
    expect(message).toContain('https://github.com/a/b.git');
    expect(message).not.toContain('abc123');
  });
});

describe('isCertificateError', () => {
  test('reads the code, the message and the cause', () => {
    expect(isCertificateError({ code: 'UNABLE_TO_GET_ISSUER_CERT_LOCALLY' })).toBe(true);
    expect(isCertificateError(new Error('self signed certificate in certificate chain'))).toBe(true);
    expect(isCertificateError(new TypeError('fetch failed', { cause: { code: 'UNABLE_TO_VERIFY_LEAF_SIGNATURE' } }))).toBe(true);
    expect(isCertificateError({ code: 'ConnectionRefused', message: 'Unable to connect' })).toBe(false);
  });
});

describe('activateSchannel', () => {
  test('appends after the pairs already declared, once', () => {
    const env: Record<string, string | undefined> = { GIT_CONFIG_COUNT: '1', GIT_CONFIG_KEY_0: 'core.quotepath', GIT_CONFIG_VALUE_0: 'false' };
    activateSchannel(env);
    activateSchannel(env);
    expect(env).toMatchObject({ GIT_CONFIG_COUNT: '2', GIT_CONFIG_KEY_0: 'core.quotepath', GIT_CONFIG_KEY_1: 'http.sslBackend', GIT_CONFIG_VALUE_1: 'schannel' });
  });
});

describe('gitWithSchannelRetry', () => {
  const fake = (results: { code: number, stderr: string }[]) => {
    const calls: string[][] = [];
    return { calls, run: async (args: string[]) => { calls.push(args); return { ...results[calls.length - 1], timedOut: false }; } };
  };
  const TLS = { code: 128, stderr: INCIDENT };

  test('on Windows a certificate failure is retried with schannel and it stays active', async () => {
    const env: Record<string, string | undefined> = {};
    const git = fake([TLS, { code: 0, stderr: '' }]);
    const res = await gitWithSchannelRetry(git.run, ['push'], { platform: 'win32', env });
    expect(res.code).toBe(0);
    expect(git.calls).toEqual([['push'], ['-c', 'http.sslBackend=schannel', 'push']]);
    expect(env.GIT_CONFIG_VALUE_0).toBe('schannel');
  });

  test('a retry that still fails to connect activates nothing; one that reaches the hook does', async () => {
    const stuck: Record<string, string | undefined> = {};
    await gitWithSchannelRetry(fake([TLS, TLS]).run, ['push'], { platform: 'win32', env: stuck });
    expect(stuck).toEqual({});
    const reached: Record<string, string | undefined> = {};
    await gitWithSchannelRetry(fake([TLS, { code: 1, stderr: HOOK }]).run, ['push'], { platform: 'win32', env: reached });
    expect(reached.GIT_CONFIG_VALUE_0).toBe('schannel');
  });

  test('no retry outside Windows or for any other failure', async () => {
    for (const [platform, first] of [['darwin', TLS], ['win32', { code: 1, stderr: HOOK }]] as const) {
      const git = fake([first]);
      await gitWithSchannelRetry(git.run, ['push'], { platform, env: {} });
      expect(git.calls).toHaveLength(1);
    }
  });
});
