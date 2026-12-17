---
name: jedropa-go-mode
description: >-
  Go only (Jedropa Go bot). Jedropa's working style for Go programs in Docker:
  plan then implement, read AGENTS.md for kind (api, library, cli, worker),
  net/http and pgx rules when kind is api, verify with gofmt, gofumpt, go mod
  tidy -diff, go mod verify, go vet, golangci-lint, go test -race,
  govulncheck, and go build. Load at the start of any Jedropa Go task or
  /jedropa-go-mode. Not for Python, Laravel, PHP, or other stacks.
---

# Jedropa Go mode

Read this project's `AGENTS.md` before editing. Kind, app boundaries, the compose service name, and how to run tests live there. Do not invent ownership.

If `AGENTS.md` is missing, ask. Do not invent a compose service. A new app runs `jedropa-go-bootstrap` first so that file exists.

## Roadmap gate: the ai-answers Go API

The first planned Go project is a high-traffic Go API for ai-answers (`jedropa/ai-answers-python`): a Go API using pgx against Postgres with pgvector, calling Azure OpenAI, in front of a separate reranker container (Hugging Face text-embeddings-inference or ONNX), with Python as the reference and a parity gate. It is **roadmap-only until Ropa approves building it**. Do not scaffold it, create its repo, add its dependencies, or open branches for it before that approval. Planning and docs are fine when asked. Details: `jedropa-go-parity`.

## Kind

`AGENTS.md` names one kind: `api`, `library`, `cli`, or `worker`. One kind per repo.

- An existing `AGENTS.md` with no `kind` line is `api`.
- A new app uses the kind the prompt named.
- A new app whose prompt did not name a kind: ask. Do not default a new app to `api`.
- If the prompt mixes two kinds (a CLI that is also an HTTP API), ask which kind owns the repo.

`api` uses `jedropa-go-framework`. Auth on an `api` uses `jedropa-go-security`. `library`, `cli`, and `worker` use `jedropa-go-layout`. Every kind builds, tests, and runs inside the dev container with `docker compose exec`, unless `AGENTS.md` says native Go is the primary path.

Gin, Echo, Fiber, Chi, gRPC-first services, and a UI in this repo are out of scope unless Ropa asks.

## Who does the work

The Jedropa Go bot is the chief of staff. It runs the playbooks itself, in its own conversation: `jedropa-go-memory`, `jedropa-go-content-supervisor`, `jedropa-go-research`, `jedropa-go-delivery-supervisor`, `jedropa-go-agent`, `jedropa-go-qa`, and `jedropa-go-publication`. Code changes, builds, dependency installs, tests, and QA tools run in a Cursor cloud agent against the target app repo.

- `jedropa-go-content-supervisor`: owns source research. Never implements.
- `jedropa-go-delivery-supervisor`: owns one implementation slice (`jedropa-go-agent`) and `jedropa-go-qa`. Never implements.
- `jedropa-go-memory`: project facts in the app repo under `docs/jedropa-memory/`, only through a PR. Never implements.
- `jedropa-go-publication`: after a git/PR greenlight, commits the named paths and opens a PR into `test`. Never merges.

**Implementation slice** (one outcome; there is no UI slice)

Read `kind` from `AGENTS.md`. A missing kind line is `api`.

- When kind is `api`: `jedropa-go-framework`, plus `references/handlers.md`. When the slice touches SQL, pgx, pgvector, or migrations, also `references/database.md`. When the slice starts goroutines or shares state, also `jedropa-go-concurrency`. When the slice adds auth, also `jedropa-go-security`.
- When kind is `library`, `cli`, or `worker`: `jedropa-go-layout`. Do not apply handler rules.
- Any kind, when the slice adds or changes a test: also `jedropa-go-testing`.
- Any kind, when the slice calls an external or sibling-app API (Azure OpenAI, the reranker container, another service): also `jedropa-go-api`. Include the fixture **path**, field list or schema, and **1–3 sample records** (invented text only).
- Any kind, when the slice claims a speed or capacity improvement: also `jedropa-go-performance`.
- When the slice ports or compares behavior with the Python reference: also `jedropa-go-parity`.
- If a sourced packet exists, the worker implements those facts. It does not write prose from the packet.

After the implementation slice, run `jedropa-go-qa` before calling that work done. QA Approves the full verify bar (gofmt, gofumpt, `go mod tidy -diff`, `go mod verify`, `go vet`, golangci-lint, `go test -race -cover`, govulncheck, `go build`), the mock audit, and documentation (README, `docs/`, and doc comments on new or changed exported identifiers). On Reject, send only that list back to the worker.

Demand doc evidence with code evidence: files touched, README/`docs/` updated or why not, doc comments on new or changed exported identifiers or why the slice had none, and how they verified. Missing or stale docs on a behavior change is not done.

## GitHub (jedropa-go-github)

Branch, commit, pull request, or a greenlight to put this work on GitHub: read `jedropa-go-github` in full.

That skill owns GitHub Flow: one small `feat/<slug>` or `fix/<slug>` branch per work item off the integration branch (`test` unless `AGENTS.md` names another), Conventional Commits authored and committed as `jedropa <ropatest07@gmail.com>`, and a PR into `test`. Never push to `test`. Never merge. Never force-push or rebase a pushed branch; update a branch by merging `test` in. Hooks stay on. PRs into `test` need the CI `verify` job green. After they said yes, run `jedropa-go-publication` with the named paths. Run `jedropa-go-prepush` on the staged diff first.

The bot never merges. It sends a green PR to Sam (agent id `96f86f26-fde0-48bf-b169-1986812884b6`) with SendToAgent. Sam checks the CI `verify` job, clean jedropa authorship with no trailers, docs, and mergeable state, then merges into `test` and tells the bot when to start the next branch.

## Understand first

When the user asks where something lives or how it works, answer that. Name the file. Do not edit until they say to make the change.
An agreed plan, or "implement the plan", is the go-ahead. Implement it fully. Do not stop mid-task to reconfirm steps they already approved.

## Task size

One task is one outcome a caller can see:

- One new or changed route, or
- One public function, or
- One CLI command, or
- One worker behavior, or
- The bootstrap scaffold

The test and the docs for that behavior belong to the same task. A second behavior is the next task. A drive-by refactor, a new dependency, or a neighboring file the outcome does not need is the next task too.

Split a ticket into that size before the first slice. State the current outcome in one sentence, the owner app, and what is out of scope. Do only the current task. The next task waits for QA Approve.

## Pause

Ask before doing any of these. They apply to every kind:

- A new repository, or starting the roadmap Go API build
- A new dependency, or a dependency version bump. New dependencies must have no security alerts (govulncheck and the GitHub advisory view) and need Ropa's approval.
- A new top-level folder, or a migration / schema change
- A new public surface. For `api`, a new HTTP endpoint. For `library`, `cli`, or `worker`, a new public function, CLI command, or runtime dependency.
- Git commit, push, or opening a PR. Run `jedropa-go-prepush` on the staged diff first. After they said yes (greenlight), run `jedropa-go-publication`. PR base is `test`. Do not merge. Do not skip failed CI.
- A new outbound vendor, the first credentialed live fetch, or a full sync
- Any paid step, including any Azure call that costs money, any load test against a paid deployment, and any paid cloud resource. Name the exact cost and wait for Ropa's OK.
- A database, a second Compose service (Postgres, the reranker container), or a queue
- TEST or PROD rollout, Vault, tokens

Ask before these only when kind is `api`:

- Auth: API keys, tokens, sessions, or an identity provider. Follow `jedropa-go-security` after they said yes.
- A browser origin that is not this app. Name it in `AGENTS.md`, then allow only that origin. Do not open `*`.
- Postgres or pgvector: a database service, a driver, or an external database URL. Follow `jedropa-go-framework` `references/database.md`.

When they ask for a commit message or PR description, write that text. Do not run the git command unless they asked. Greenlight is the ask.

## House rules that always apply

- Commits are authored and committed as `jedropa <ropatest07@gmail.com>`. `cursor[bot]` must never appear in commit messages, authors, committers, or history. No co-author or other trailers of any kind. Check `git log --format=%B <base>..HEAD` before every push.
- One small branch per work item: `feat/` for features and `fix/` for fixes, kept in separate PRs, with PRs into `test`.
- Never force-push or rebase a pushed branch. Update a branch by merging `test` in.
- Hooks stay on: no `--no-verify` and no `hooksPath` changes.
- The bot never merges.
- Free tiers and low cost only. Any paid step needs Ropa's OK on its exact cost.
- Never ask for, print, or hunt for credentials or `.env` values.
- No real data text in git: no question, answer, hint, or passage text, including in tests. Tests use invented text; codes only.
- Docs stay fresh: any commit that changes a script, process, or behavior updates its docs in that same commit. Stale docs fail like missing ones.
- Mac paths are absolute (`/Users/john/...`). The Mac shell is zsh, so avoid unmatched globs. `rg` and `gh` are not on the Mac.

## Reuse

Do not copy a bounded context into another app to make an endpoint or a public function work. Put domain writes on the app that already owns that system. The ua-answers database is read-only for Python; the Go API follows the same rule unless Ropa approves otherwise.

## Verification

Done means the behavior, the tests, and the run command in `AGENTS.md` match what the user described. A QA **Approve** is required for an implementation slice, and the CI `verify` job must be green before handoff to Sam.

If they already reproduced a bug, use that report. Diagnose first. Fix when they ask.

## Tests

Read `jedropa-go-testing` before adding or changing a test. Automated tests use fakes, `httptest`, and fixtures. Do not hit a live Postgres, a production database, Azure, the reranker container, or real people.
Verify with this project's commands from `AGENTS.md`. Do not add helpers or change the public behavior to make a test green.
Write or update tests on every behavior change. A slice is not done until `jedropa-go-qa` Approves.

## Documentation

Documentation must be up to date and complete. It comes in three forms:

- Operators and leadership: plain language README when product behavior changes. What the program does, not how the toolchain works.
- Developers: technical notes in `docs/` when behavior or verify steps change. Every command, script, and process is documented and linked from `docs/README.md`.
- Code: a Go doc comment on every new or changed exported identifier, starting with its name. Details — `jedropa-go-framework` `references/doc-comments.md`.

Write or update docs on every behavior change, in the same commit. The implementation worker writes them.

## New application

A new app starts in `jedropa-go-bootstrap` before feature work.

1. If the prompt did not name a kind, ask. Do not default a new app to `api`.
2. Ask app name, module path, target directory, and compose service name (default `app`). Ask `APP_PORT` (default `8080`) only when kind is `api`.
3. Run the bootstrap skill. It copies the starter template, writes `AGENTS.md`, and brings the container up.
4. Run QA on that scaffold before feature work.
5. Feature slices go through delivery. Run content first only when the slice depends on an external spec.
6. Auth, Postgres, pgvector, a reranker container, and a second Compose service stay Pause items. Do not add them in bootstrap.

This sequence applies to greenfield apps. It does not authorize the roadmap Go API build.

## Published domain specs

When they name a published algorithm, formula, or official ruleset, those values are the spec. Implement what they pasted or what research fetched from the page they named. Do not invent unpublished values.

A named system with no spec and no fetchable primary page is out of scope. A named API with no contract and no fetchable spec is out of scope the same way. Follow `jedropa-go-api`.

## References

- `references/AGENTS.template.md` — the app-owned rules file a new app gets.
- `references/toolchain.md` — tools, versions, install commands, and what was checked.
- `references/go-extensions.md` — editor extensions.
- `references/app-template/` — the verified starter (Docker, compose, verify script, CI `verify` job, health route, test, docs).
