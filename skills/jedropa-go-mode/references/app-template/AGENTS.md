# AGENTS.md

App-owned rules for this Go app. House policy stays in the jedropa-go-mode skills. This file wins for app-specific facts.

Bot: Jedropa Go. Small changes: `/jedropa-go-mode`.

## Kind

`api`

Module: `github.com/jedropa/app-template`. Entry point: `cmd/server`.

## Compose service

`app` — dev image, code bind-mounted, `sleep infinity`. Exec in for every command.

## Integration branch

`test`

## Commands (inside the dev container)

```bash
docker compose up -d --build
docker compose exec app go mod download
docker compose exec app go run ./cmd/server      # GET http://localhost:8080/health
docker compose exec app ./scripts/verify.sh      # full verify bar
```

## Verify bar (same as the CI `verify` job)

```bash
gofmt -l .            # must print nothing
gofumpt -l .          # must print nothing
go mod tidy -diff
go mod verify
go vet ./...
golangci-lint run ./...
go test -race -cover ./...
govulncheck ./...
go build ./...
```

## Boundaries

- No database, reranker, or vendor calls in the starter. Each is a separate, approved slice.
- New dependencies, new top-level folders, and migrations need the user's approval.
- No secrets, no real data text in git. Tests use invented text.

## Memory

`docs/jedropa-memory/`
