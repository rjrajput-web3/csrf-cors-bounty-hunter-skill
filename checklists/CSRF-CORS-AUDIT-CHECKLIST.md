# CSRF + CORS Audit Checklist

## Scope and safety
- [ ] Web origin and state-changing endpoints in program scope; known issues read
- [ ] Two test accounts only; no real user sessions or data
- [ ] Fee/credit cost and reply channel verified

## Origin surface
- [ ] Origin map complete (trusted origins, CORS per route, cookies, CSRF tokens)
- [ ] CORS reflection with credentials tested (pattern 01)
- [ ] CSRF token presence, binding, method coverage (pattern 02)
- [ ] Cookie attributes: SameSite, Secure, HttpOnly, Domain, Path (03)
- [ ] Origin allowlist tested with hostile origins (04)
- [ ] Preflight and Allow-Headers on sensitive/internal routes (05)

## Before reporting
- [ ] Mitigation hunt across the full flow done
- [ ] Working request sequence on own accounts + control case
- [ ] Impact one sentence; honest severity
- [ ] Duplicate check: disclosed reports, audits, known issues
- [ ] Secrets and session cookies redacted; accounts labelled A/B
