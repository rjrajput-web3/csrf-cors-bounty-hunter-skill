# CSRF + CORS Bounty Hunter — Skill

Use when auditing an authorized target's browser trust boundary:
Cross-Site Request Forgery, Cross-Origin Resource Sharing policy,
cookie scope, and SameSite handling. Request-based proof only.

## Gate 0 — before any request

1. Confirm the program scope includes the web origin and the
   state-changing endpoints you will test.
2. Read known issues / out-of-scope (self-XSS, missing security
   headers, and logout CSRF are commonly excluded).
3. Create two test accounts you control (A and B). Never touch
   real users' sessions or cookies.
4. Note the reply channel and fee/credit cost before hunting.

## Workflow

1. **Map the origin surface** (templates/ORIGIN-MAP.md): trusted
   origins, CORS policy per endpoint, cookie attributes, CSRF
   token placement, state-changing methods.
2. **Pass 1 — CORS policy:** pattern 01. Reflected origin with
   credentials, wildcard with credentials, null origin.
3. **Pass 2 — CSRF tokens:** pattern 02. Missing, not bound to
   session, GET state changes, token leak via GET/referer.
4. **Pass 3 — cookie scope:** pattern 03. SameSite=None without
   Secure, missing SameSite, over-broad Domain/Path.
5. **Pass 4 — origin validation bypass:** pattern 04. Regex and
   suffix tricks, null origin, subdomain takeover chains.
6. **Pass 5 — preflight and header abuse:** pattern 05.
   Over-permissive Allow-Headers, credentials on public APIs,
   CORS on internal endpoints.
7. **Mitigation hunt:** for every hit, trace the full flow. Does
   a SameSite=Lax session cookie, a bound CSRF token, or a strict
   origin allowlist already block it? Blocked = no report.
8. **Score:** Impact / Proof / Duplicate-risk, 1-5 each. Report
   only Impact 4+ and Proof 4+ with a working request sequence
   on your own accounts and a control case.

## Proof standard

- Exact requests and responses (secrets and session cookies
  redacted), account A/B clearly labelled, timestamps.
- One sentence: what the attacker gains that they did not have.
- Control: the same sequence fails when the check is present
  (or on the fixed flow), so the report proves cause, not luck.
- CSRF proof is a cross-origin page you control submitting the
  request as your own logged-in test account; never a victim.
