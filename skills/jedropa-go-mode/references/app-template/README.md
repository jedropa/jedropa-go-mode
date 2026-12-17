# app-template

Starter for a Jedropa Go HTTP API. It serves `GET /health` and returns `{"status":"ok"}`. It has no database, reranker, or vendor calls yet; each of those is a separate, approved slice.

## Requirements

- Docker and docker-compose (dev image: Go 1.27.5 with gofumpt, golangci-lint, and govulncheck)
- Or Go 1.27.5 natively, when `AGENTS.md` allows it

## Run

```bash
docker compose up -d --build
docker compose exec app go mod download
docker compose exec app go run ./cmd/server
```

Then `GET http://localhost:8080/health` returns `{"status":"ok"}`.

## Verify

```bash
docker compose exec app ./scripts/verify.sh
```

That runs the same steps as the CI `verify` job: gofmt, gofumpt, `go mod tidy -diff`, `go mod verify`, `go vet`, golangci-lint, `go test -race -cover`, govulncheck, and `go build`.

## Docs

See [docs/README.md](docs/README.md) for every command and process in this repo.
