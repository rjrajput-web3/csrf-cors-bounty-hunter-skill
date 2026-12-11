# Report Template

Title: <one line, asset + bug + impact>

## Summary
<What is wrong, in two or three plain sentences.>

## Affected flow
<Endpoint / origin, exact URLs.>

## Steps to reproduce
1. <Account A ...>
2. <Request ...>
3. <Result ...>

## Proof
<Request/response pairs, secrets and session cookies redacted,
timestamps. Control case: same sequence rejected when the check
applies. For CSRF/CORS, describe the cross-origin page you
controlled and what it received as your own test account.>

## Impact
<What the attacker gains that they did not have, in one sentence.
Who is affected, what is the worst realistic outcome.>

## Fix
<Concrete patch, not a generic recommendation.>

## Mitigation hunt
<Other layers checked and why they do not block the attack.>

## Duplicate check
<Disclosed reports, audits, known issues searched, with result.>
