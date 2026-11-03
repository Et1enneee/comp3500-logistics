# ADR-006 — Evidence and reproducibility

- **Status:** Accepted
- **Date:** 2026-11-12
- **Deciders:** Tang Yi Jie, Chung Ngon Man, Li Mu Qiu
- **Related:** NFR-02, NFR-05, RK-04, RK-05; `SHA256SUMS.txt`, `tests/integrity.check.mjs`, `prisma/seed.ts`, `scripts/run-verification.mjs`, `.github/workflows/ci.yml`

## Context

The project is assessed against claims: a test count, a latency, a screenshot, a version. A claim is
usable only if a reader can reproduce it from the tree. Three failure modes were live: a package
that differs from the source tested, a seed run that wipes the demo database, and a count quoted
after the suite changed.

## Decision

**Manifest.** `SHA256SUMS.txt` in the application root lists every packaged source file (208 entries at v0.4.2)
with its SHA-256, and CI verifies it before install, so a modified file fails before a test runs.
`BASELINE-v<version>.json` records the set per release, and `npm run test:integrity` asserts that
packaged and verified copies have identical digests, excluding runtime files such as `prisma/dev.db`
and `.next/`.

**Reset guard.** `prisma/seed.ts` and `scripts/run-verification.mjs` refuse to run unless
`RESET_DEMO_DATA=YES` is set; the evidence flow works inside a temporary source copy, checks the
digest before and after, and never connects to the project database.

**Deterministic seed.** `createRandom(20261030)` fixes the generator, so every rebuild has the same
56 orders, 10 products and 5 users across 4 roles; `tests/seed.integration.ts` asserts its
timestamps are ordered and never in the future.

**Per-commit CI.** The workflow runs on every pull request and on pushes to `main`, `chore/**` and
`feat/**` through manifest, install, migrate, seed, typecheck, unit, integration, integrity,
migration preservation, lint and build, then one server lifecycle for the probe and the browser
suite.

## Consequences

Every number in the report traces to a dated log, and a version rebuilds to the same shape. The cost
is accepted friction: the manifest is regenerated on each source change, the evidence flow needs an
explicit variable, and the seed's absolute timestamps vary per run while its shape does not. A claim
without a path is rejected in review.

## Alternatives considered

- **Rejected:** no manifest, because nothing would distinguish the tested tree from the archive.
- **Rejected:** a seed that resets whenever it runs; one careless command destroys a database.
- **Rejected:** a random or clock-derived seed, because screenshots and validation rows could not be reproduced.
- **Rejected:** local runs as the release gate; NFR-02 needs a green run per commit with its commit named.
