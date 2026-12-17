---
name: jedropa-go-security
description: >-
  Go only (Jedropa Go bot). Use when a Go API adds or changes auth, API keys,
  tokens, sessions, CORS, input limits, rate limits, secrets handling, or
  dependency security (govulncheck, gosec). Least privilege, constant-time key
  comparison, no secrets in logs or git. Route shape stays in jedropa-go-
  framework.
---

# jedropa-go-security

Secure a Go API without extras nobody asked for.

Kind comes from `AGENTS.md`. Auth on `library`, `cli`, or `worker` is rare; ask before adding it.

Route shape stays in `jedropa-go-framework`. Auth mechanism changes are a mode Pause. This skill owns which mechanism to use, what not to add, and how tests prove it.

## Source of truth

1. What this app already uses, or what `AGENTS.md` names.
2. What the user asked for (after the Pause).
3. The simplest mechanism that fits: for a service-to-service API, a bearer API key checked by middleware is the default unless Ropa picks another.

## Defaults

- Auth is middleware on the routes that need it. Health may stay open; everything else is protected unless the plan says otherwise.
- Compare secrets in constant time (`crypto/subtle.ConstantTimeCompare`).
- Secrets come from the environment at startup. Never hard-code, log, or commit them. Never ask for, print, or hunt for credentials or `.env` values. `.env` is gitignored.
- TLS for anything outside the local Docker network. Do not disable certificate verification.
- Limit request body size (`http.MaxBytesReader`), set server timeouts, and bound concurrency, so one caller cannot exhaust the process.
- Rate limiting or load shedding, when asked, is explicit and documented.
- CORS: a browser origin that is not this app is a Pause. Allow only the origin named in `AGENTS.md`. Never `*` with credentials.
- Errors to callers are generic. Details go to slog, without secrets or data text.
- Database access uses least privilege. Read-only data stays read-only.

Do not add

- A second auth mechanism, an identity provider, or OAuth without a Pause answer
- Features they did not ask for (user accounts, key rotation UI)
- A dependency for auth without approval and a clean security check

## Dependency security

- `govulncheck ./...` runs in the verify bar and CI. New dependencies need Ropa's approval and must have no security alerts.
- gosec runs inside golangci-lint. Do not silence a gosec finding without a written reason.
- Keep `go.sum` committed. `go mod verify` confirms downloaded modules match it.

## Tests

Through `httptest`:

- A call to a protected route without credentials, or with a wrong key, is rejected (401 or the app's status).
- A call with the test key succeeds. The test key is invented.

No real keys, no live identity provider.

## Out of scope

- Route shape — `jedropa-go-framework`
- Identity providers and OAuth — mode Pause
- Running the verify bar — `jedropa-go-qa`
