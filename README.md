# Jedropa Go Mode

Working style for **Go programs** built with Go modules, Docker, and Cursor: checked by free CI, with the same structure, working style, and QA level as Jedropa Python and Jedropa Laravel.

This is the Go sibling of `jedropa-python-mode`, the hosted **Jedropa** (Laravel) plugin, `jedropa-desktop-mode`, and `jedropa-roblox-mode`. Do not load more than one mode on the same ticket. These skills apply only to the Jedropa Go bot.

It follows the same house shape: a mode (policy), skills (constraints), playbooks (who does the work), a chief of staff, supervisors, a QA gate, and publication only after a greenlight.

It does not replace Go's own docs (`go.dev/doc`, `pkg.go.dev`). Where a skill and the docs conflict on a fact, the docs win; where they conflict on house style, this repo wins.

## First planned project (roadmap only)

A high-traffic Go API for ai-answers (`jedropa/ai-answers-python`): a Go API using pgx against Postgres with pgvector, calling Azure OpenAI, in front of a separate reranker container (Hugging Face text-embeddings-inference or ONNX), with Python as the reference and a parity gate. **It stays roadmap-only until Ropa approves building it.** Nothing here starts that build.

## What you get

Twelve skills and eight agents (playbooks):

| Piece | Kind | Role |
| --- | --- | --- |
| `jedropa-go-mode` | Mode (`/jedropa-go-mode`) | Policy. Plan, pauses, kind, task size, verification, new-app sequence, roadmap gate. |
| `jedropa-go-bootstrap` | Skill | Scaffold a new Go app from the starter template. |
| `jedropa-go-framework` | Skill | net/http API: handlers, middleware, pgx, pgvector, migrations, slog, timeouts, doc comments. |
| `jedropa-go-layout` | Skill | `library`, `cli`, and `worker` layout and entry points. |
| `jedropa-go-testing` | Skill | Standard `testing`, table-driven tests, fakes, `httptest`, fixtures, `-race`. |
| `jedropa-go-api` | Skill | Outbound HTTP: Azure OpenAI, the reranker container, fixtures, timeouts, retries. |
| `jedropa-go-security` | Skill | Auth, secrets, input limits, CORS, dependency security. |
| `jedropa-go-concurrency` | Skill | Goroutine ownership, bounded concurrency, shared state, cancellation, shutdown. |
| `jedropa-go-performance` | Skill | Benchmarks, pprof, manual k6 / vegeta load tests, honest reporting. |
| `jedropa-go-parity` | Skill | Parity gate against the Python reference; roadmap gate. |
| `jedropa-go-github` | Skill | GitHub Flow. `feat/` and `fix/` branches, PRs into `test`, jedropa authorship. Never merge. |
| `jedropa-go-prepush` | Skill | Review the staged git diff before commit or push. |
| `jedropa-go-cos` | Agent | Chief of staff. Plans and sequences. Never writes code. |
| `jedropa-go-memory` | Agent | Recall, Record, Correct. Project facts in `docs/jedropa-memory/`. |
| `jedropa-go-content-supervisor` | Agent | Owns source research. Never implements. |
| `jedropa-go-research` | Agent | Sourced packet from official docs and named pages. |
| `jedropa-go-delivery-supervisor` | Agent | One implementation slice, then QA. |
| `jedropa-go-agent` | Agent | Implementation worker. |
| `jedropa-go-qa` | Agent | Full verify bar, mock audit, docs audit. Report only. |
| `jedropa-go-publication` | Agent | After a greenlight, commits and opens a PR into `test`. Never merges. |

The app repo owns `AGENTS.md`. Kind, module path, service name, commands, and boundaries live there. If that file is missing, stop and ask. A starter `AGENTS.md` lives at `skills/jedropa-go-mode/references/AGENTS.template.md`, and a verified starter app (Docker dev image, compose, golangci-lint config, health route, test, verify script, CI `verify` job, docs) lives at `skills/jedropa-go-mode/references/app-template/`.

## The toolchain (all free)

Go 1.27.5, Go modules, Docker with a dev Dockerfile and docker-compose, gofmt plus gofumpt v0.12.0, `go vet`, golangci-lint v2.16.0 (standard set plus gosec, revive, and others), `go test -race -cover`, govulncheck v1.11.0, `go mod tidy -diff`, `go mod verify`, and `go build`. Benchmarks (`go test -bench`) and load tests (k6 or vegeta) are manual and not in CI. Versions and install commands: `skills/jedropa-go-mode/references/toolchain.md`.

## Layout

```text
jedropa-go-mode/
├── .cursor-plugin/
│   ├── marketplace.json
│   └── plugin.json
├── .github/workflows/ci.yml        (job "verify": runs the starter's verify bar)
├── agents/
│   ├── documents/README.md
│   └── jedropa-go-*.md
├── skills/
│   ├── documents/README.md
│   ├── jedropa-go-mode/            (references: AGENTS.template.md, toolchain.md, go-extensions.md, app-template/)
│   ├── jedropa-go-framework/       (references: handlers.md, database.md, doc-comments.md)
│   ├── jedropa-go-github/          (references: ci.yml)
│   └── jedropa-go-*/
├── FLOW.md
├── BOT_PERSONA.md                  (text for the Jedropa Go bot)
└── README.md
```

## Architecture

```text
you → Jedropa Go bot (chief of staff)
        jedropa-go-memory
        jedropa-go-content-supervisor → jedropa-go-research
        jedropa-go-delivery-supervisor → jedropa-go-agent → jedropa-go-qa
        jedropa-go-publication   (after git/PR greenlight)
              → PR into test → Sam verifies and merges
```

## House rules

- Commits are authored and committed as `jedropa <ropatest07@gmail.com>`. `cursor[bot]` never appears. No co-author or other trailers. Hooks stay on: no `--no-verify`, no `hooksPath` changes.
- One small branch per work item: `feat/` for features, `fix/` for fixes, separate PRs, into `test`. Never force-push or rebase a pushed branch; merge `test` in.
- The bot never merges. It sends a green PR to Sam, who checks the CI `verify` job, authorship, docs, and mergeable state, merges, and says when to start the next branch.
- Before handoff, the full `verify` bar is green. Docs (README, `docs/`, doc comments on exported identifiers) are in the same PR and accurate. Stale docs fail like missing ones. Any commit that changes a script, process, or behavior updates its docs in that same commit. Every command and process is linked from `docs/README.md`.
- New dependencies, new top-level folders, and migrations need the user's approval. Dependencies must have no security alerts.
- Free tiers and low cost only. Paid steps need the user's OK on the exact cost. Never ask for, print, or hunt for credentials or `.env` values.
- No real data text in git; tests use invented text.

## Pause items

Ask, then wait: a new repository or the roadmap Go API build, a new dependency or bump, a new top-level folder or migration, a new public surface, git commit/push/PR, a new outbound vendor or credentialed fetch, any paid step, a database or second Compose service, auth, a new browser origin, TEST or PROD rollout.
