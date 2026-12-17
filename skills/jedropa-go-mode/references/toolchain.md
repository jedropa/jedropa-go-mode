# Go toolchain

All free and open source. Versions checked on 2026-12-17 from official sources (go.dev, GitHub tags, the Go module proxy).

| Tool | Version | Install | Use |
| --- | --- | --- | --- |
| Go | 1.27.5 (latest stable) | official image `golang:1.27.5-bookworm`, or go.dev/dl | build, test, vet, fmt |
| gofumpt | v0.12.0 | `go install mvdan.cc/gofumpt@v0.12.0` | `gofumpt -l .` lists files that differ; `-d` shows diffs; `-w` rewrites |
| golangci-lint | v2.16.0 | `curl -sSfL https://golangci-lint.run/install.sh \| sh -s -- -b $(go env GOPATH)/bin v2.16.0` | `golangci-lint run ./...`; `golangci-lint fmt --diff` |
| govulncheck | v1.11.0 | `go install golang.org/x/vuln/cmd/govulncheck@v1.11.0` | `govulncheck ./...` |
| pgx | v5.13.0 (latest checked) | `go get github.com/jackc/pgx/v5` after approval | Postgres driver and pool |
| pgvector-go | v0.4.1 (latest checked) | after approval | pgvector types for pgx |
| k6 | v2.4.0 (latest checked) | optional, manual | load tests, not in CI |
| vegeta | v12.13.0 (latest checked) | optional, manual | load tests, not in CI |
| text-embeddings-inference | v1.10.1 (latest checked) | container image, later approved slice | reranker container |

## golangci-lint config

`.golangci.yml` uses `version: "2"`. `linters.default: standard` enables errcheck, govet, ineffassign, staticcheck, and unused. The house config adds bodyclose, contextcheck, errorlint, gosec, noctx, revive, rowserrcheck, and sqlclosecheck. `formatters.enable` lists gofmt and gofumpt.

golangci-lint's docs recommend the binary install over `go install`.

## Module checks

- `go mod tidy -diff` prints the changes tidy would make and exits non-zero if there are any. It does not modify files.
- `go mod verify` checks that downloaded modules match `go.sum`.

## CI actions

- `actions/checkout@v7`
- `actions/setup-go@v7` with `go-version-file: go.mod`

## Race detector

`go test -race` needs cgo and a C compiler. The official `golang` images include gcc.

## Local check on the box (2026-12-17)

The starter template passed `scripts/verify.sh` natively with Go 1.27.5 (downloaded by the toolchain from `go 1.27.5` in `go.mod`; the box had 1.27.3), gofumpt v0.12.0, golangci-lint 2.16.0, and govulncheck v1.11.0. Docker was not installed on the box at first, so Docker Engine was installed there to test them. The image built, the health route answered `{"status":"ok"}`, and the full verify bar passed inside the container. One box-only issue: containers on the Compose-created network could not resolve DNS, so govulncheck failed there; the same container run with host networking passed every step. That points to this box's Docker setup, not the template.
