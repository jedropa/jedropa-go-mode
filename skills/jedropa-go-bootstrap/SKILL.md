---
name: jedropa-go-bootstrap
description: >-
  Go only (Jedropa Go bot). Scaffold a greenfield Go program with a custom
  Docker dev image, docker-compose, Go modules, gofmt, gofumpt, go vet,
  golangci-lint, go test -race, govulncheck, and AGENTS.md (kinds api,
  library, cli, worker). Use for a new Go app, bootstrap, scaffold, or
  initializing a Go project. Not for the roadmap ai-answers Go API until Ropa
  approves that build.
disable-model-invocation: true
---

# jedropa-go-bootstrap

Scaffold a new Go program using a **custom Docker dev image** and docker-compose. No frontend. No database container. One `app` service. Dev commands run with `docker compose exec` unless `AGENTS.md` says native Go is the primary path.

Read `jedropa-go-mode` pause rules and the kind rules. Auth, Postgres, pgvector, and a reranker container come **after** this scaffold, and only after Ropa said yes. The roadmap ai-answers Go API build does not start from this skill until Ropa approves it.

## When this skill applies

- Greenfield repo or empty directory
- User asks to bootstrap, scaffold, or "create the app"
- Step 0 of the new-application sequence in `jedropa-go-mode`

Load after this skill (do not skip) when the next slice needs them:

- Kind `api`: `jedropa-go-framework` — handlers after the health route
- Kind `library`, `cli`, or `worker`: `jedropa-go-layout`
- `jedropa-go-api` — outbound HTTP, any kind
- `jedropa-go-security` — auth, kind `api` only, and only after they said yes

## Ask first

- A new repository is a Pause.
- Kind, if the prompt did not name one: `api`, `library`, `cli`, or `worker`. Do not default a new app to `api`. If they named two kinds, ask which one owns the repo.
- App name and target directory. The name is a slug: letters, numbers, hyphens.
- Module path (for example `github.com/jedropa/<app-name>`).
- Compose **service name** (default: `app`)
- `APP_PORT` (default: `8080`) only when kind is `api`

Do not scaffold a UI, Node, Postgres, pgvector, a reranker, Gin, Echo, Fiber, or Chi. Do not copy org-specific images unless the user names them.

## Starter (mode repo)

The verified starter is `skills/jedropa-go-mode/references/app-template/` in the jedropa-go-mode repo. It is kind `api`.

| File | Role |
| --- | --- |
| `go.mod` | Module path and Go version (`go 1.27.5`) |
| `Dockerfile` | Dev image `golang:1.27.5-bookworm` with gofumpt, golangci-lint, govulncheck; `sleep infinity` |
| `docker-compose.yml` | One `app` service, code bind-mounted, port `APP_PORT` |
| `.golangci.yml` | golangci-lint v2 config: standard set plus bodyclose, contextcheck, errorlint, gosec, noctx, revive, rowserrcheck, sqlclosecheck; formatters gofmt and gofumpt |
| `cmd/server/main.go` | HTTP server with timeouts, slog, graceful shutdown |
| `internal/httpapi/router.go` | `GET /health`, request logging |
| `internal/httpapi/router_test.go` | Health test through `httptest` |
| `scripts/verify.sh` | Full verify bar |
| `.github/workflows/ci.yml` | CI job `verify` |
| `AGENTS.md`, `README.md`, `docs/README.md`, `docs/dev-environment.md` | App rules and docs |
| `.env.example`, `.gitignore` | Local settings template; `.env`, `runs/`, `reports/` ignored |

For other kinds, start from the same files and change the entry point:

| Kind | Entry point | Run inside the container |
| --- | --- | --- |
| `api` | `cmd/server/` | `go run ./cmd/server` |
| `cli` | `cmd/<app-name>/` | `go run ./cmd/<app-name>` |
| `worker` | `cmd/worker/` | `go run ./cmd/worker` |
| `library` | no `cmd/`; package at the module root or under `internal/` as the design needs | `go build ./...` |

A `library`, `cli`, or `worker` starter drops the HTTP route and its test, and does not publish a port. Do not add a dependency in bootstrap. pgx, pgvector-go, and any client library are later, approved slices.

## Bootstrap sequence

1. Copy the starter into the new app root. Replace the module path in `go.mod` and in imports. Write `AGENTS.md` from `references/AGENTS.template.md` with kind, module path, and service name, **before** feature work.
2. `docker compose up -d --build`
3. `docker compose exec app go mod download`
4. `docker compose exec app ./scripts/verify.sh`
5. Write `README.md`, `docs/README.md`, and `docs/dev-environment.md` with the container commands and that kind's run command.
6. Run that kind's run command. For `api`, `GET http://localhost:APP_PORT/health` returns `{"status":"ok"}`.

Run `jedropa-go-qa` on this scaffold before feature work. Commit only after the greenlight, as `jedropa <ropatest07@gmail.com>`, no trailers. The initial commit is a clean base on `main`, and `test` branches from it.

## AGENTS.md (required output)

Every bootstrap must produce `AGENTS.md` with:

- Bot: Jedropa Go, `/jedropa-go-mode`
- Kind
- Module path
- Compose service name (single source of truth)
- Integration branch `test`
- The verify and run commands

`jedropa-go-qa` and `jedropa-go-mode` reject inventing compose service names — they read this file.

## Verify bar (default service `app`)

```bash
docker compose up -d --build
docker compose exec app go mod download
docker compose exec app ./scripts/verify.sh
```

`scripts/verify.sh` runs: `gofmt -l .`, `gofumpt -l .` (both must print nothing), `go mod tidy -diff`, `go mod verify`, `go vet ./...`, `golangci-lint run ./...`, `go test -race -cover ./...`, `govulncheck ./...`, `go build ./...`.

## Do not add in this skill

- Auth, API keys, tokens
- Postgres, pgvector, or migrations
- A reranker container or a second compose service
- Any dependency beyond the standard library
- Vendors or fixtures
- An HTTP route on `library`, `cli`, or `worker`
