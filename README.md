# CSRF + CORS Bounty Hunter Skill

A focused audit skill for the browser trust boundary: Cross-Site
Request Forgery and Cross-Origin Resource Sharing policy, built
for AI agents and humans hunting in authorized bug-bounty
programs. Request-based proof only: every pattern is provable
with your own two test accounts and plain HTTP requests, no
live-cluster or destructive testing.

## Why

Browser-trust bugs pay because impact is account takeover and
data theft, and they hide in policy details: an origin reflected
with credentials, a CSRF token never bound to the session, a
session cookie set SameSite=None without Secure. Generic
checklists list these; this skill turns each into a test you can
run in minutes, with the control case that proves the fix.

## Quickstart

1. Read [`SKILL.md`](SKILL.md) for the hunt workflow and scope rules.
2. Map the target's origins with [`templates/ORIGIN-MAP.md`](templates/ORIGIN-MAP.md).
3. Run the patterns in `patterns/` against your own test accounts.
4. Score with [`checklists/CSRF-CORS-AUDIT-CHECKLIST.md`](checklists/CSRF-CORS-AUDIT-CHECKLIST.md).
5. Report with [`templates/REPORT-TEMPLATE.md`](templates/REPORT-TEMPLATE.md).

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | Agent workflow: scope gate, origin mapping, passes, scoring |
| `patterns/` | 5 patterns: CORS credentials, CSRF token, cookie scope, origin bypass, preflight abuse |
| `checklists/` | Pre-report audit checklist |
| `templates/` | Origin map + report template |
| `tests/` | Self-tests that every pattern keeps its required sections |

## House rules

- Authorized targets only, your own test accounts only, never
  real users' data or sessions.
- A pattern match is a lead. Prove cross-origin read or
  state change on your own accounts before reporting.
- Hunt mitigations across the full flow first. Blocked elsewhere
  means no report.

## License

MIT — see [LICENSE](LICENSE).
