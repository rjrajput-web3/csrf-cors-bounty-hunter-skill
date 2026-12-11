# CORS reflected origin with credentials (cross-origin data read)

Severity: High (authenticated data read from any site)

## Root cause

The server answers a cross-origin request with
`Access-Control-Allow-Origin` set to the exact `Origin` header
value sent, plus `Access-Control-Allow-Credentials: true`.
Any website the victim visits can then read the victim's
authenticated API responses in the victim's browser. The
reflection is usually a convenience shortcut ("echo the origin
back") that turns the entire API into a public read for any
site, because the browser attaches the victim's cookies and
the server hands the response back to the attacker's origin.
A wildcard `*` with credentials is rejected by browsers, so
reflection is how this bug ships in practice.

## Detection

- Send a request with `Origin: https://evil.example` and your
  own session cookie; check whether the response echoes that
  origin and sets `Allow-Credentials: true`. Test every
  sensitive endpoint, not just one: CORS is often configured
  per-route, and one loose route is enough.
- Vary the origin: a subdomain, an unrelated domain, a
  `null` origin. A policy that echoes anything is broken;
  one that echoes only listed origins is fine.
- Check error paths too: CORS headers are sometimes added by
  middleware on errors as well as successes.

## Proof sketch

Host a page on a domain you control that fetches the target API
with `credentials: include` as your own logged-in test account
A; show the response body arriving cross-origin (account A's
private data). Control: the same page against a strict
allowlist origin gets no data (browser blocks the read).

## Fix

Allowlist exact origins, never echo the request origin; keep
`Allow-Credentials` off unless a specific trusted origin needs
it; prefer token auth with an explicit origin list over
cookie auth on cross-origin APIs.

## Audit checklist

1. Tested only on accounts you control, in scope?
2. Reflection tested on every sensitive endpoint, not one?
3. Control case shown (strict origin blocked)?
4. Impact in one sentence: what the attacker gains?
5. Duplicate check done (disclosed reports, known issues)?
