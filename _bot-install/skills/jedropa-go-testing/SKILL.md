---
name: jedropa-go-testing
description: >-
  Go only (Jedropa Go bot). Use when adding or changing a Go test, on any
  kind. Table-driven tests with the standard testing package; one test for the
  behavior in the slice; fakes, httptest, and fixtures with invented text;
  kind api hits the route through httptest. Race detector always on. Do not
  run the suite (that is jedropa-go-qa).
---

# jedropa-go-testing

Write the test. Do not run the verify bar. `jedropa-go-qa` runs the full suite with `-race`, the audits, and the documentation check.

Read this before adding or changing a test, on every kind. A missing kind line is `api`.

## Source of truth

1. Project `AGENTS.md` — kind, and the test command.
2. This skill — how the test is shaped.
3. Existing tests in the same app — match their fakes and helpers.
4. `jedropa-go-api` when the slice calls outbound HTTP.
5. `jedropa-go-security` when kind is `api` and the slice is auth.
6. `jedropa-go-concurrency` when the slice starts goroutines or shares state.

## What to test

One test for the behavior in this slice. Assert the current behavior. Do not demand edge cases the slice did not introduce.

- Use the standard `testing` package. Table-driven tests when there is more than one case.
- `t.Parallel()` where the test does not share state.
- `t.Context()` gives a context cancelled when the test ends.
- `t.Cleanup` for teardown (servers, temp dirs).
- `library`: call the function.
- `cli`: call the function behind the command. Do not spawn a subprocess unless the slice is about process behavior.
- `worker`: cancel the context or pass a limit. Do not sleep for real time.
- `api`: hit the route through `httptest` (`httptest.NewServer` or `httptest.NewRecorder` with the router). A changed request path without that is not covered.

Do not change the public behavior, the route, or the return value to make a test green.

## Fakes

- Outbound HTTP (Azure OpenAI, the reranker container, any vendor): `httptest.NewServer` returning a fixture from disk (`testdata/` or this app's fixture dir), or a fake client behind an interface. No live calls. No tokens or real data text in fixtures; use invented text.
- Database: a fake store behind an interface. Real SQL only against a disposable local Postgres when `AGENTS.md` says so. Never a shared, production, or read-only database.
- Time: inject a clock or use short timeouts. Do not make tests depend on wall-clock sleeps.

## Race detector

Tests run with `-race` (`go test -race -cover ./...`). A data race is a failure. Fix the code, not the test.

## Do not

- Add a third-party test, assertion, or mock framework without Ropa's approval. The standard library is the default.
- Skip a test (`t.Skip`), or narrow the suite so this slice looks green.
- Put secrets, real users, or real data text in the test or the fixture.
- Commit coverage files, `runs/`, or `reports/`.

## Out of scope

- Running the suite and the verify bar — `jedropa-go-qa`
- Benchmarks and load tests — `jedropa-go-performance`
- Handler shape — `jedropa-go-framework`
- Package layout — `jedropa-go-layout`
