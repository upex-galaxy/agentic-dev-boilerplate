/**
 * @fileoverview Why a git (or HTTPS) call failed, and the Windows `schannel`
 * recovery for a certificate Git's own CA bundle does not know (a corporate
 * proxy or an antivirus that inspects HTTPS signs with a CA installed only in
 * the Windows certificate store).
 *
 * `schannel` keeps full certificate verification: only the trust store changes.
 * Nothing here ever turns verification off.
 *
 * No imports: the preflight loads this on a fresh clone with no `node_modules`.
 *
 * Shared file: byte-identical in agentic-qa-boilerplate and agentic-dev-boilerplate.
 */

export type GitFailure
  = | 'tls'
    | 'tls-revocation'
    | 'auth'
    | 'workflow-scope'
    | 'rejected'
    | 'network'
    | 'timeout'
    | 'hook'
    | 'unknown';

export function classifyGitFailure(stderr: string, timedOut: boolean): GitFailure {
  if (timedOut) { return 'timeout'; }
  if (/CRYPT_E_NO_REVOCATION_CHECK|CRYPT_E_REVOCATION_OFFLINE/i.test(stderr)) { return 'tls-revocation'; }
  if (/SSL certificate problem|unable to get local issuer|self[- .]signed certificate|certificate verif(?:y|ication) failed|SEC_E_UNTRUSTED_ROOT/i.test(stderr)) { return 'tls'; }
  if (/without `?workflow`? scope/i.test(stderr)) { return 'workflow-scope'; }
  if (/Authentication failed|could not read Username|terminal prompts disabled|error: 403|Permission [^\n]* denied|Permission denied \(publickey/i.test(stderr)) { return 'auth'; }
  if (/\[(?:remote )?rejected\]|non-fast-forward|GH013/i.test(stderr)) { return 'rejected'; }
  if (/Could not resolve host|Failed to connect|Couldn't connect|Connection (?:timed out|was reset|reset)/i.test(stderr)) { return 'network'; }
  // A push that reached the refs and printed no `fatal:` of its own was stopped by the local pre-push hook.
  if (/failed to push some refs/i.test(stderr) && !/^fatal:/m.test(stderr)) { return 'hook'; }
  return 'unknown';
}

/** The last lines git printed, with any credential embedded in a URL removed. */
export function gitErrorTail(stderr: string, lines = 3): string {
  return stderr
    .replace(/(https?:\/\/)[^/\s@]+@/g, '$1')
    .split(/\r?\n|\r/)
    .map(l => l.trim())
    .filter(Boolean)
    .slice(-lines)
    .join(' | ')
    .slice(0, 400);
}

const MESSAGES: Record<'es' | 'en', Record<Exclude<GitFailure, 'unknown'>, string>> = {
  es: {
    'tls': 'Git no pudo validar el certificado HTTPS (proxy corporativo, VPN o antivirus que inspecciona HTTPS). En Windows prueba <code>git config --global http.sslBackend schannel</code>, que usa el almacén de certificados de Windows.',
    'tls-revocation': 'La red bloquea la comprobación de revocación del certificado. Pide a IT que permita el acceso a los servidores de revocación; no desactives la verificación.',
    'auth': 'GitHub rechazó las credenciales. Corre <code>gh auth login</code> y después <code>gh auth setup-git</code>.',
    'workflow-scope': 'Tu sesión de GitHub no puede subir archivos de <code>.github/workflows</code>. Corre <code>gh auth refresh -s workflow</code>.',
    'rejected': 'GitHub rechazó la subida.',
    'network': 'No se pudo conectar con GitHub. Revisa tu conexión, VPN o proxy.',
    'timeout': 'Git tardó demasiado y se canceló. Revisa tu conexión o proxy, y si se abrió una ventana pidiendo credenciales.',
    'hook': 'El hook <code>pre-push</code> detuvo la subida. Arregla lo que reporta arriba.',
  },
  en: {
    'tls': 'Git could not validate the HTTPS certificate (a corporate proxy, VPN or antivirus that inspects HTTPS). On Windows try <code>git config --global http.sslBackend schannel</code>, which uses the Windows certificate store.',
    'tls-revocation': 'The network blocks the certificate revocation check. Ask IT to allow the revocation servers; do not turn verification off.',
    'auth': 'GitHub refused the credentials. Run <code>gh auth login</code>, then <code>gh auth setup-git</code>.',
    'workflow-scope': 'Your GitHub session cannot push files under <code>.github/workflows</code>. Run <code>gh auth refresh -s workflow</code>.',
    'rejected': 'GitHub rejected the push.',
    'network': 'Could not connect to GitHub. Check your connection, VPN or proxy.',
    'timeout': 'Git took too long and was stopped. Check your connection or proxy, and whether a credential window opened.',
    'hook': 'The <code>pre-push</code> hook stopped the push. Fix what it reports above.',
  },
};

/** The diagnosis of a failure; git's own last lines follow it when they are the evidence. */
export function gitFailureMessage(failure: GitFailure, lang: 'es' | 'en', stderr = ''): string {
  const tail = gitErrorTail(stderr);
  if (failure === 'unknown') {
    const head = lang === 'es' ? 'Git falló sin una causa reconocida.' : 'Git failed for a reason this tool does not recognise.';
    return tail ? `${head} <code>${tail}</code>` : head;
  }
  return failure === 'rejected' && tail ? `${MESSAGES[lang][failure]} <code>${tail}</code>` : MESSAGES[lang][failure];
}

/** A `fetch` error that is about trusting the certificate, not about reaching the server. */
export function isCertificateError(error: unknown): boolean {
  const e = error as { code?: unknown, message?: unknown, cause?: unknown } | null | undefined;
  if (!e) { return false; }
  const text = `${String(e.code ?? '')} ${String(e.message ?? '')}`;
  if (/CERT_|_CERT|certificate|UNABLE_TO_VERIFY_LEAF_SIGNATURE/i.test(text)) { return true; }
  return e.cause !== undefined && e.cause !== error && isCertificateError(e.cause);
}

type Env = Record<string, string | undefined>;

const SCHANNEL_MARKER = 'UPEX_GIT_SCHANNEL';

export const SCHANNEL_ARGS = ['-c', 'http.sslBackend=schannel'];

export function schannelActivated(env: Env): boolean {
  return env[SCHANNEL_MARKER] === '1';
}

/**
 * Makes every git child that inherits `env` (ours, `gh repo clone`, `bunx skills add`)
 * use `schannel`, appending after any `GIT_CONFIG_*` pairs the shell already set.
 */
export function activateSchannel(env: Env): void {
  if (schannelActivated(env)) { return; }
  const declared = Number.parseInt(env.GIT_CONFIG_COUNT ?? '', 10);
  const count = declared > 0 ? declared : 0;
  env[`GIT_CONFIG_KEY_${count}`] = 'http.sslBackend';
  env[`GIT_CONFIG_VALUE_${count}`] = 'schannel';
  env.GIT_CONFIG_COUNT = String(count + 1);
  env[SCHANNEL_MARKER] = '1';
}

/** Failures git only reaches after the TLS handshake succeeded. */
const PAST_HANDSHAKE = new Set<GitFailure>(['auth', 'workflow-scope', 'rejected', 'hook']);

export function handshakeSucceeded(res: { code: number | null, stderr: string, timedOut: boolean }): boolean {
  return res.code === 0 || PAST_HANDSHAKE.has(classifyGitFailure(res.stderr, res.timedOut));
}

/**
 * Runs `git <args>`; on Windows, a certificate failure is retried once with
 * `schannel`, which then stays active in `env` when the handshake worked.
 */
export async function gitWithSchannelRetry<R extends { code: number | null, stderr: string, timedOut: boolean }>(
  run: (args: string[]) => Promise<R>,
  args: string[],
  o: { platform: string, env: Env },
): Promise<R> {
  const first = await run(args);
  if (first.code === 0 || o.platform !== 'win32' || classifyGitFailure(first.stderr, first.timedOut) !== 'tls') { return first; }
  const retry = await run([...SCHANNEL_ARGS, ...args]);
  if (handshakeSucceeded(retry)) { activateSchannel(o.env); }
  return retry;
}
