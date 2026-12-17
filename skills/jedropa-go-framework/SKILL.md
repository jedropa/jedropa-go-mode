---
name: jedropa-go-framework
description: >-
  Go only (Jedropa Go bot). Use when a Go app's kind is api (a missing kind
  line counts as api) and building, reviewing, or changing HTTP API code:
  net/http handlers with Go 1.22+ method and path patterns, middleware,
  request and response JSON, pgx/pgxpool queries, pgvector, migrations,
  slog logging, context timeouts, graceful shutdown. One handler per route.
  Library, cli, and worker use jedropa-go-layout. Do not invent app
  ownership or a parallel architecture.
---

# jedropa-go-framework

Build and review Jedropa Go API code (HTTP, domain logic, SQL).

Kind comes from `AGENTS.md`. This skill applies when kind is `api`. A missing kind line is `api`. When kind is `library`, `cli`, or `worker`, stop and use `jedropa-go-layout`.

Two non-negotiable constraints.

1. **One handler per route** whenever the work is a request/response. Register it on `http.ServeMux` with a method and path pattern (`"GET /health"`).
2. **This repo's shape wins.** Read `AGENTS.md` before editing. Do not invent a new layer, framework, or service name.

Outbound vendor calls (Azure OpenAI, the reranker container) belong in `jedropa-go-api`. Auth belongs in `jedropa-go-security`. Goroutines, pools, and shared state belong in `jedropa-go-concurrency`. Speed and capacity claims belong in `jedropa-go-performance`.

## Source of truth

1. Project `AGENTS.md` — app boundaries, service name, how to run and verify.
2. Official Go docs for the installed version (`pkg.go.dev`, `go.dev/doc`). Do not guess an API from memory.
3. This skill — Jedropa house shape.
4. Existing code in the same app — match neighboring handlers.

If `AGENTS.md` is missing, say so. Do not invent ownership.

## Stack defaults

- `net/http` with the standard library router (`http.NewServeMux`, Go 1.22+ method and path patterns such as `"POST /v1/answers"` and `"GET /v1/items/{id}"`). No Gin, Echo, Fiber, or Chi unless Ropa approves.
- `log/slog` for structured logs. No `fmt.Println` logging. Never log secrets, tokens, or request bodies that may hold data text.
- `context.Context` as the first parameter of every function that does I/O. Every outbound call and query has a deadline from the request context or an explicit timeout.
- `http.Server` with `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`, and `IdleTimeout` set, and graceful shutdown on SIGINT/SIGTERM (`srv.Shutdown` with a timeout), as the starter does.
- pgx through `pgxpool` for Postgres. Details — `references/database.md`.

## Handlers

Prefer, in order:

1. A handler next to the routes for that resource.
2. A new file in the same package when the resource does not exist yet.

Keep handlers thin:

- Authenticate and authorize (`jedropa-go-security`).
- Decode and validate the request. Limit body size with `http.MaxBytesReader`. Reject unknown or invalid fields with a 4xx and a JSON error.
- Call **one** domain function or store method.
- Write a typed JSON response with the right status code.

Do not

- Mix HTTP methods in one handler when patterns can separate them.
- Start a goroutine that outlives the request without an owner (`jedropa-go-concurrency`).
- Ignore a `context` cancellation from the client.
- Reach across app boundaries to make an endpoint work.
- Return internal error text, stack traces, or secrets to the caller. Log the detail; return a short error.

Details — `references/handlers.md`.

## Where logic lives

| Kind of work | Put it here |
| --- | --- |
| Routing, status codes, JSON shape | Handler in `internal/httpapi` (or this app's HTTP package) |
| Validation | Request struct plus a validate function next to it |
| Who may call it | Middleware (`jedropa-go-security`) |
| Persistence, queries, invariants | Store type wrapping `*pgxpool.Pool` |
| Outbound HTTP | Client type (`jedropa-go-api`) |
| Concurrent work | `jedropa-go-concurrency` |
| Schema change | Migration file, after approval (`references/database.md`) |
| Wiring and startup | `cmd/server/main.go` |

Match the package layout already used in that app. A common shape: `cmd/server`, `internal/httpapi`, `internal/<domain>`, `internal/store`, `internal/<vendor>client`.

## Routes

- Declare routes on the same mux style as siblings.
- A new HTTP endpoint is a Pause item. Do not add it unless the user asked or an approved plan includes it.
- Document each route (method, path, request, response, errors) in `docs/` and link it from `docs/README.md`.

## Middleware

Middleware is `func(http.Handler) http.Handler`. Order is explicit in the router. Typical order: request id, logging, recover from panics, auth, handler. Recover middleware logs the panic and returns 500; it never leaks the panic text.

## Data and tests

- pgx is the SQL layer. Read `references/database.md` before a query, pool, pgvector, or migration change.
- Tests follow `jedropa-go-testing` and `jedropa-go-qa`. HTTP behavior is tested through `httptest`. Unit tests do not need a live Postgres; database tests run only when `AGENTS.md` provides a disposable local Postgres and says so.

## Documentation

Documentation must be up to date and complete:

- Operators and leadership: plain language README when product behavior changes.
- Developers: technical notes in `docs/` when behavior or verify steps change, linked from `docs/README.md`.
- Code: a Go doc comment on every new or changed exported identifier (package, function, method, type, const, var), starting with the identifier's name. Details — `references/doc-comments.md`.

Any commit that changes a script, process, or behavior updates its docs in that same commit.

## Implementation workflow

1. Read `AGENTS.md`. Confirm which app owns the write.
2. Find an existing handler in that app that does something similar. Copy its shape.
3. Add or extend one handler plus request/response types and store code as needed. No new abstraction layer.
4. Read `jedropa-go-testing` and add or update tests for the behavior.
5. Update docs in the same commit. QA runs after this slice.

## Review output

When asked to review application code, report

- A route not registered with a method pattern, or more than one route hidden in one handler
- A third-party router or framework that was not approved
- Missing server timeouts or no graceful shutdown
- I/O without a context or deadline
- An unchecked error, a leaked response body, or unclosed rows
- Internal errors or secrets returned or logged
- Missing tests, missing doc comments, or docs that no longer match the code
