# AGENTS.md

App-owned rules for this Go app. House policy stays in the jedropa-go-mode skills. This file wins for app-specific facts.

Bot: Jedropa Go. Small changes: `/jedropa-go-mode`.

## Kind

One of `api`, `library`, `cli`, `worker`. One kind per repo. A missing kind line on an existing app is `api`. A new app writes the kind it was given.

Kind: 
Module path: 
Entry point: 

## Compose service

`app` — dev image, code bind-mounted, `sleep infinity`. Exec in for dev commands unless this file says native Go is the primary path.

## Integration branch

`test`

## Git rules

- Commits authored and committed as `jedropa <ropatest07@gmail.com>`. No `cursor[bot]`. No trailers.
- One `feat/<slug>` or `fix/<slug>` branch per work item. PRs into `test`. Fixes separate from features.
- Never force-push or rebase a pushed branch; merge `test` in. Hooks stay on.
- The Jedropa Go bot never merges. Sam verifies and merges.

## Commands

```bash
docker compose up -d --build
docker compose exec app go mod download
docker compose exec app ./scripts/verify.sh
```

Run command: 

## Verify bar (same as the CI `verify` job)

`gofmt -l .`, `gofumpt -l .`, `go mod tidy -diff`, `go mod verify`, `go vet ./...`, `golangci-lint run ./...`, `go test -race -cover ./...`, `govulncheck ./...`, `go build ./...`

## Boundaries

- New dependencies, new top-level folders, and migrations need the user's approval. Dependencies must have no security alerts.
- Free tiers only. Paid steps need the user's OK on the exact cost.
- No secrets or `.env` values in git or chat. No real data text in git; tests use invented text.

## Upstreams

| Upstream | Purpose | Fixture |
| --- | --- | --- |
| (none yet) | | |

## Database

- (none yet)

## Memory

`docs/jedropa-memory/`
