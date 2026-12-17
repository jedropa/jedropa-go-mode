#!/usr/bin/env bash
# Full verify bar. Same steps as the CI "verify" job. Check-only: nothing is rewritten.
# Run from the repo root, inside the dev container (docker compose exec app ./scripts/verify.sh)
# or natively when AGENTS.md says native is allowed.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== gofmt"
unformatted="$(gofmt -l .)"
if [ -n "$unformatted" ]; then
  echo "gofmt: these files need formatting:"
  echo "$unformatted"
  exit 1
fi

echo "== gofumpt"
unformatted="$(gofumpt -l .)"
if [ -n "$unformatted" ]; then
  echo "gofumpt: these files need formatting:"
  echo "$unformatted"
  exit 1
fi

echo "== go mod tidy -diff"
go mod tidy -diff

echo "== go mod verify"
go mod verify

echo "== go vet"
go vet ./...

echo "== golangci-lint"
golangci-lint run ./...

echo "== go test -race"
go test -race -cover ./...

echo "== govulncheck"
govulncheck ./...

echo "== go build"
go build ./...

echo "verify: all steps passed"
