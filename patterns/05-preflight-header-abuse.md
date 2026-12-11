# CORS preflight and header abuse (credentials on public APIs, internal exposure)

Severity: Medium to High (internal endpoints reachable cross-origin)

## Root cause

CORS is configured once, globally, and then forgotten. The
typical failures: `Access-Control-Allow-Headers: *` (or a long
list including `Authorization`) on endpoints that accept bearer
tokens, so any site can make credentialed requests with custom
headers; `Allow-Credentials: true` on a public, unauthenticated
API, which trains the browser to send cookies where none are
needed; CORS headers on internal/admin endpoints that were
never meant to be called from a browser at all, so an intranet
or localhost service becomes reachable from any website the
victim visits; and preflight (`OPTIONS`) responses that grant
more than the real handler enforces, because the middleware
adds headers before the route's own auth check runs.

## Detection

- Send `OPTIONS` preflight requests to every sensitive route
  with `Access-Control-Request-Method` and
  `Access-Control-Request-Headers: authorization, x-custom`;
  record what is allowed, and whether credentials are allowed
  with it.
- Compare preflight vs actual: does the real handler enforce
  auth, or does the middleware's CORS grant arrive before auth?
- Look for CORS on internal paths: `/admin`, `/internal`,
  health/debug endpoints, localhost-only services proxied
  behind the same origin. A public site that proxies an
  internal service with permissive CORS exposes it to the web.
- Check `Allow-Headers: *` with credentials: browsers block
  `*` with credentials for some headers, but a reflected list
  achieves the same effect.

## Proof sketch

From a page you control, make a credentialed cross-origin call
to an internal or sensitive endpoint as your own logged-in test
account A, using a custom header the preflight allowed; show
the response arriving. Control: the same call with a strict
per-route CORS policy is blocked by the browser.

## Fix

Per-route CORS, not global: public APIs get no credentials and
a minimal header list; authenticated APIs get an exact origin
allowlist and no wildcard headers; internal endpoints get no
CORS headers at all. Authenticate before CORS middleware
grants anything, and never proxy internal services behind a
public origin with CORS enabled.

## Audit checklist

1. Preflight tested on every sensitive and internal route?
2. `Allow-Headers` list minimal, no wildcard with credentials?
3. Credentials enabled only where a trusted origin needs them?
4. Internal/admin endpoints free of CORS headers?
5. Control case shown (strict per-route policy blocks it)?
