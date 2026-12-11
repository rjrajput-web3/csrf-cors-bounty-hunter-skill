# CSRF token missing, unbound, or bypassable (cross-site state change)

Severity: High (account takeover via email/password change, fund transfer)

## Root cause

A state-changing request — password change, email change,
transfer, settings update — is accepted without a token that
proves the request came from the site itself. The classic gaps:
no token at all (relying on the session cookie alone); a token
that is not bound to the session (any valid token works for any
user, or a static token); a token checked only on some methods
while a GET endpoint performs the same change; a token sent in
the URL where it leaks via Referer to third parties. The
browser happily sends the victim's cookies to the target from
any site, so the attacker only needs the victim to visit a page
that auto-submits the form.

## Detection

- For each state-changing endpoint, replay the request
  cross-origin (a form on a page you control) with your own
  test account A logged in and no CSRF token; does it succeed?
- Test token binding: take account B's token and use it in
  account A's request. A bound token must fail.
- Test method coverage: does a GET to the same path perform
  the change? Does the token check vanish when the
  `Content-Type` is changed (form vs JSON vs text/plain)?
- Check token transport: in a URL query string (leaks), in a
  cookie without HttpOnly, or echoed in a response the attacker
  can read cross-origin.

## Proof sketch

Host a page on a domain you control that auto-submits the
state-changing request as your own logged-in test account A
(no token, or account B's token); show the change applied
(email changed, transfer executed). Control: the same page
against a bound-token flow is rejected.

## Fix

Per-session unpredictable token, verified server-side on every
state-changing request, never in the URL, bound to the session
and rotated on privilege changes. SameSite=Lax (or Strict)
session cookies as defence in depth, never as the only control.
No state changes on GET.

## Audit checklist

1. Tested only on accounts you control, in scope?
2. Token binding tested across accounts A and B?
3. GET variant and content-type variants tested?
4. Mitigations traced (SameSite, token, origin check)?
5. Control case shown (bound token rejected cross-origin)?
