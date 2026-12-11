# Session cookie scope: SameSite=None, missing SameSite, over-broad Domain

Severity: Medium to High (session usable cross-site, CSRF surface)

## Root cause

The session cookie's attributes decide when the browser sends
it. `SameSite=None` without `Secure` (or with `Secure` but on a
site that needs cross-site auth) means the cookie rides along
on every cross-site request — the CSRF token becomes the only
defence, and any gap in it is immediately exploitable. A missing
`SameSite` attribute defaults to Lax in modern browsers, which
is safer, but older behaviour and explicit `None` still ship.
An over-broad `Domain=.example.com` shares the session with
every subdomain, so a single vulnerable subdomain (an old
staging app, a user-content host) can read or fixate the
session for the main app. A missing `Secure` flag sends the
session over plain HTTP where it can be sniffed or set by a
network attacker.

## Detection

- Read `Set-Cookie` on login: `SameSite`, `Secure`, `HttpOnly`,
  `Domain`, `Path`. Flag `SameSite=None` (especially without
  `Secure`), missing `Secure` on an HTTPS site, `Domain` wider
  than the app needs, `Path=/` on a shared host.
- Test cross-site sending: from a page you control, trigger a
  request to the target while logged in as account A; does the
  session cookie arrive? With SameSite=Lax, top-level GETs send
  it but POSTs do not; with None, everything sends it.
- Check subdomain exposure: any subdomain serving user content
  or an old app under the same parent domain can set or read
  cookies for the parent.

## Proof sketch

With `SameSite=None`, host a page on a domain you control that
POSTs a state-changing request as your own logged-in test
account A with no CSRF token; show the session cookie attached
and the change applied (combine with pattern 02). Control: the
same request with `SameSite=Lax` sends no cookie on the POST
and is rejected as unauthenticated.

## Fix

`SameSite=Lax` by default (Strict for high-value flows),
`Secure` always, `HttpOnly` always, `Domain` as narrow as
possible, `Path` scoped to the app. Treat cookie attributes as
defence in depth: the CSRF token is still required.

## Audit checklist

1. `Set-Cookie` attributes recorded for every session cookie?
2. Cross-site sending tested from a page you control?
3. Subdomain trust reviewed (user-content hosts, staging)?
4. SameSite=None justified by a real cross-site need?
5. Control case shown (Lax/Strict blocks the cross-site POST)?
