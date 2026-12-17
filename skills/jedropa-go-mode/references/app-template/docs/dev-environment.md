# Developer environment

Kind is `api`. Compose service is `app`. Integration branch is `test`.

## Tool versions

| Tool | Version | Role |
| --- | --- | --- |
| Go | 1.27.5 (`go.mod`, `golang:1.27.5-bookworm`) | Compiler, `go test`, `go vet`, `go build`, `gofmt` |
| gofumpt | v0.12.0 | Stricter gofmt |
| golangci-lint | v2.16.0 (`.golangci.yml`) | Lint: standard set plus bodyclose, contextcheck, errorlint, gosec, noctx, revive, rowserrcheck, sqlclosecheck |
| govulncheck | v1.11.0 | Known-vulnerability audit |

## Docker (primary)

```bash
docker compose up -d --build
docker compose exec app go mod download
docker compose exec app go run ./cmd/server
```

`GET http://localhost:8080/health` returns `{"status":"ok"}`. Change the host port with `APP_PORT` in `.env`.

Stop: `docker compose down`.

## Verify

```bash
docker compose exec app ./scripts/verify.sh
```

Steps, in order:

1. `gofmt -l .` — must print nothing
2. `gofumpt -l .` — must print nothing
3. `go mod tidy -diff` — fails if `go.mod` or `go.sum` would change
4. `go mod verify`
5. `go vet ./...`
6. `golangci-lint run ./...`
7. `go test -race -cover ./...`
8. `govulncheck ./...` — needs network access to the Go vulnerability database
9. `go build ./...`

CI runs the same steps in the job named `verify`.

## Benchmarks and load tests (manual, not in CI)

- Benchmarks: `go test -bench=. -benchmem ./...`
- Load tests: k6 or vegeta, run by hand against a local server. Not part of the starter.

## Secrets

Copy `.env.example` to `.env` if you need local settings. `.env` is gitignored. Never commit real values and never paste them in chat.
