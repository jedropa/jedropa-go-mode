# Development image. Code is bind-mounted by docker-compose; exec in for every command.
# Build context is the repo root.
FROM golang:1.27.5-bookworm

# Pinned dev tools (free, open source). Keep in step with .github/workflows/ci.yml.
RUN go install mvdan.cc/gofumpt@v0.12.0 \
 && go install golang.org/x/vuln/cmd/govulncheck@v1.11.0 \
 && curl -sSfL https://golangci-lint.run/install.sh | sh -s -- -b /usr/local/bin v2.16.0

WORKDIR /app

CMD ["sleep", "infinity"]
