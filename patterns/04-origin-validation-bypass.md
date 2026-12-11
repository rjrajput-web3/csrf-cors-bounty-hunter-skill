# Origin validation bypass (regex, suffix, and null-origin tricks)

Severity: High (attacker origin treated as trusted)

## Root cause

Origin allowlists are often implemented as a regex or a string
check that looks right and fails open. Common breaks: a regex
like `^https://.*\.example\.com$` that also matches
`evil-example.com` or `example.com.evil.com` (missing anchor or
escaped dot); a suffix check (`endsWith(".example.com")`) that
accepts `attackerexample.com` when the dot is not required;
an allowlist that trusts the `Origin: null` value (sandboxed
iframes, data: URLs, redirects) and pairs it with credentials;
a check on the `Referer` header instead of `Origin`, which an
attacker can suppress or spoof in some flows. Each turns an
attacker-controlled origin into a "trusted" one, and combined
with credentials (pattern 01) it becomes a cross-origin read.

## Detection

- Test the allowlist with: `https://example.com.evil.com`,
  `https://evilexample.com`, `https://evil-example.com`,
  `https://example.com@evil.com`, `Origin: null`, a subdomain
  you control, and case/encoding variants
  (`HTTPS://EXAMPLE.COM`, trailing dot, trailing slash).
- Check which header is actually validated: `Origin`,
  `Referer`, or none. A `Referer`-only check is bypassable by
  suppressing the header.
- Trace where the allowlist lives: middleware, per-route config,
  a regex in a config file. One route with a looser list is
  enough.

## Proof sketch

Send a request with `Origin: https://example.com.evil.com` (or
`null`) and your own session cookie; show the response carries
`Access-Control-Allow-Origin` for that attacker origin with
credentials. Control: the same origin against an exact-match
allowlist is rejected.

## Fix

Exact string match against a registered list of origins, no
regex, no suffix matching, no `null` origin, no `Referer`
fallback. Validate the full origin (scheme + host + port).
Keep the allowlist in one place and test it with hostile
origins in CI.

## Audit checklist

1. Hostile origins tested (suffix, subdomain, null, encoding)?
2. Which header is validated (Origin vs Referer)?
3. Allowlist location found (one place, or per-route drift)?
4. Credentials paired with the bypass shown?
5. Control case shown (exact-match list rejects it)?
