# ADR-005 — Authentication: scrypt hashes, hashed session tokens, role gate per route

- **Status:** Accepted
- **Date:** 2026-10-30
- **Deciders:** Tang Yi Jie, Yin Pei Xu, Chung Ngon Man
- **Related:** FR-07, NFR-03; `lib/auth.ts`, `lib/http.ts`, `lib/page-auth.ts`, `tests/auth.integration.ts`

## Context

Until v0.4.0 the demo identified a caller by an email header, so every privacy claim in NFR-03
rested on a client that could be edited, with no record to expire. The replacement had to run on a
local server with SQLite, hold no external identity provider, and give tests boundaries to assert:
401 without a session, 403 for a wrong role, 404 for another customer's object.

## Decision

**Passwords.** `node:crypto` scrypt with a 16-byte random salt per user, stored as
`scrypt$N$r$p$salt$hash` so the cost parameters travel with the hash; comparison uses
`timingSafeEqual`.

**Sessions.** A 32-byte base64url token is generated at login and sent only in the `g42_session`
cookie. The database stores `sha256(token)` in `Session.tokenHash` (`@unique`), so a copy of the
SQLite file cannot be replayed as a cookie. The cookie is `HttpOnly`, `SameSite=Lax`, eight-hour
expiry; `Secure` is added on HTTPS and omitted on the local HTTP demo.

**CSRF.** The session row carries a `csrfToken`, required in `x-csrf-token` on mutating requests,
and an Origin header, when present, must match Host; a mismatch is 403 `CSRF_INVALID`.

**Role gate.** Every route calls `requireSession(db, req, { roles: [...] })`; pages call
`requirePageRole` on the same table, so HTML and JSON cannot diverge. Ownership checks stay in the
domain function and return a 404. Login failures are limited to five per ten minutes per normalised
email, in process memory.

## Consequences

The auth suite pins the boundaries: identical 401 wording for an unknown user and a wrong password,
no secret in any response, logout deleting the row so the cookie stops working, rotated proxy
headers not escaping the limit. Costs: no MFA, OAuth or recovery, no sliding expiry, no
cross-process limiter; `docs/known-issues.md` items 4–6 record them.

## Alternatives considered

- **Rejected:** bcrypt or argon2id, a native dependency built on every machine and in CI, against a built-in
  KDF.
- **Rejected:** storing the raw session token, because one leaked database file becomes a set of live sessions.
- **Rejected:** a stateless JWT cookie; logout and role changes still need the table, so the signature adds
  key handling for no gain.
- **Rejected:** double-submit CSRF cookie; the session row already holds a per-session token to compare.
