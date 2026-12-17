# Jedropa Go flow

## 1. Start

1. Ask which app repo if the user has not named one.
2. Read its `AGENTS.md`. If missing, stop and ask. A new app runs `jedropa-go-bootstrap`.
3. Read `jedropa-go-mode`.
4. Split into one-outcome tasks. Recall `jedropa-go-memory`.

## 2. Pipeline

```mermaid
flowchart TD
  user[you] --> bot[Jedropa Go bot]
  bot --> memory[jedropa-go-memory]
  bot --> content[jedropa-go-content-supervisor]
  content --> research[jedropa-go-research]
  bot --> delivery[jedropa-go-delivery-supervisor]
  delivery --> worker[jedropa-go-agent]
  delivery --> qa[jedropa-go-qa]
  qa -->|Reject| worker
  bot -->|greenlight| pub[jedropa-go-publication]
  pub --> pr[PR into test]
  pr --> sam[Sam verifies and merges]
```

## 3. What CI proves

CI job `verify` (free GitHub runner, no secrets): gofmt, gofumpt, `go mod tidy -diff`, `go mod verify`, `go vet`, golangci-lint, `go test -race -cover`, govulncheck, `go build`.

Benchmarks and load tests (k6, vegeta) are manual. Parity runs against the Python reference are separate and need approval when they cost money.

## 4. Publication

On git/PR greenlight, publication commits the named paths as jedropa on `feat/<slug>` or `fix/<slug>` and opens a PR into `test`. The bot never merges. When CI is green and the commits are clean, the bot sends the PR to Sam.
