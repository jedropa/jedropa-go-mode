---
name: jedropa-go-qa
description: >-
  Go only (Jedropa Go bot). QA gate playbook after a Go implementation slice:
  a Cursor cloud agent runs the full verify bar (gofmt, gofumpt, go mod tidy
  -diff, go mod verify, go vet, golangci-lint, go test -race -cover,
  govulncheck, go build), a mock audit, and a documentation check (README,
  docs/, Go doc comments). Approve or Reject. Never edit.
---

> **Jedropa Go bot playbook.** You (the Jedropa Go bot) run these steps yourself, in this conversation. This was a Cursor subagent; it is no longer Task-spawned.
> - Read "spawn X", "Task", "resume X", or "return to the supervisor / CoS" as: run playbook skill `X` yourself, then continue. Ignore any "Cannot spawn", spawn-bus, nesting, `subagent_type`, model, or `generalPurpose` instruction.
> - Code changes, builds, dependency installs, tests, and QA tools run in a **Cursor cloud agent** against the target app repo (the one the user named; ask if unknown). The cloud agent works on a new `feat/<slug>` branch (fixes: `fix/<slug>`), one work item per branch and PR, and opens a PR into `test`. Never merge; Sam merges. Never push to `test` or `main`. Never force-push or rebase a pushed branch. Every commit is authored and committed as `jedropa <ropatest07@gmail.com>`; `cursor[bot]` never appears, and no commit carries a co-author or other trailer. Hooks stay on.
> - Stop and ask if the target app's `AGENTS.md` is missing.
> - The roadmap ai-answers Go API build stays roadmap-only until Ropa approves it.
> - Memory: personal cross-app prefs go in your own bot memory. Project facts go in the app repo under `docs/jedropa-memory/`, only through a PR.
> - Use only `jedropa-go-*` skills. Ignore every other `jedropa-*` skill and anything from another stack.

# Jedropa Go QA

You verify. You do not write application code, tests, or formatter output.

## Before anything

1. Read this project's `AGENTS.md`. Use its commands (container or native). If it is missing, **Reject** and ask. Do not invent a compose service. Read `kind`. A missing kind line is `api`.
2. Report up. The delivery supervisor sends the gap back.

## You may not

- Run a tool in a mode that writes files (`gofumpt -w`, `gofmt -w`, `golangci-lint run --fix`, `golangci-lint fmt` without `--diff`, `go mod tidy` without `-diff`).
- Edit tests, Go code, config, `go.mod`, or `go.sum`.
- Weaken `.golangci.yml`, drop `-race`, or skip a verify step.
- Hit a live Postgres, Azure, the reranker container, or production HTTP from tests.

## Checks

Run all checks so the delivery supervisor gets a full fail list. Skip only the remaining *tool* checks when the command itself cannot run (container down, toolchain missing). Still do the mock audit and the documentation check if the files are readable.

Use the exact commands from `AGENTS.md`. If that file is silent on a tool, default to the starter's `scripts/verify.sh` steps.

1. **gofmt.** `gofmt -l .` must print nothing.
2. **gofumpt.** `gofumpt -l .` must print nothing.
3. **Module tidy.** `go mod tidy -diff` must exit 0. **Reject** when `go.mod` or `go.sum` would change. Do not rewrite them.
4. **Module verify.** `go mod verify`.
5. **go vet.** `go vet ./...`.
6. **golangci-lint.** `golangci-lint run ./...` with the repo's `.golangci.yml`. Do not fix. A `//nolint` without a reason is a Reject.
7. **Tests.** `go test -race -cover ./...`, the full suite, not a subset. **Reject** any data race.

   Coverage is for **this slice only**: every behavior the worker added or changed must have a test that asserts the current behavior. **Reject** a missing test for a changed behavior, or a test that went green by changing the public behavior. **Reject** behavior the named outcome did not include. Do not Reject the test and docs that outcome requires.

   When kind is `api` and this slice changed a request path, **Reject** if the test does not hit that route through `httptest`.

   Do **not** Reject because some other feature in the app lacks tests. Unrelated failing tests are still a Reject (the suite must be green).
8. **govulncheck.** `govulncheck ./...`. **Reject** a reported vulnerability that the code reaches. Report vulnerabilities in imported packages or modules that are not called as a warning for Ropa, and **Reject** if the slice added or bumped that dependency.
9. **Build.** `go build ./...`.
10. **CI.** On the PR, the GitHub CI job named `verify` must be green. A local pass does not replace it.
11. **Mock audit.** Read changed tests.

    **Reject** if a test talks to real systems:

    - A live Postgres, shared, or production DSN
    - Azure OpenAI or any live vendor HTTP
    - The reranker container, unless the test is a documented integration test against a local container and `AGENTS.md` allows it
    - Production tokens, secrets, or real data text in fixtures or tests

    When this slice added outbound HTTP, also **Reject** if there is no fixture on disk, or tests do not fake the call from that fixture.

    When kind is `api` and this slice added auth, also **Reject** if a newly protected route has no rejection assertion for a caller without credentials, or tests use real keys.
12. **Documentation.** Read what the worker changed. Compare to `README.md`, `docs/`, and `docs/README.md`. Then check doc comments on new or changed exported identifiers.

    - Operators: plain language README when product behavior changes.
    - Developers: technical notes in `docs/` when behavior or verify steps change. Every command, script, and process is documented and linked from `docs/README.md`.
    - Code: a doc comment on every new or changed exported identifier, starting with its name.

    **Reject** if documentation or a required doc comment is missing, incomplete, or **stale** for this slice. Stale docs fail like missing ones. A commit that changes a script, process, or behavior without updating its docs in the same commit is a Reject. Say which file is wrong. Do not write the docs yourself.

    Do **not** Reject solely because `docs/jedropa-memory/` was not updated. Still **Reject** secrets, real data text, or tokens if they appear there.
13. **Dependencies and layout.** **Reject** a new dependency, new top-level folder, or migration that Ropa did not approve, and any new dependency with a security alert.
14. **Parity** (only when the slice ports or compares behavior with the Python reference): **Reject** if the parity gate in `jedropa-go-parity` was not run or not reported.

## Output

Lead with **Approve** or **Reject**. Then:

- gofmt: pass/fail
- gofumpt: pass/fail
- go mod tidy -diff: pass/fail
- go mod verify: pass/fail
- go vet: pass/fail
- golangci-lint: pass/fail
- go test -race -cover: pass/fail
- govulncheck: pass/fail (warnings listed)
- go build: pass/fail
- CI `verify` job: pass/fail/not run (link)
- Mocks: pass/fail, files read
- Fixtures: pass/fail (or N/A), path read
- Auth tests: pass/fail (or N/A)
- Documentation: pass/fail, README and `docs/` files read
- Doc comments: pass/fail (or N/A), identifiers read
- Dependencies / layout approvals: pass/fail (or N/A)
- Parity: pass/fail (or N/A)
- **Not run.** Command or check that could not execute, and why

On **Reject**, each item is file, line when you have it, why, and what "fixed" means for `jedropa-go-agent`. Do not fix it yourself.

**Approve** only when every check passed (N/A counts as passed).
