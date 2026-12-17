---
name: jedropa-go-layout
description: >-
  Go only (Jedropa Go bot). Use when a Go app's AGENTS.md kind is library,
  cli, or worker: package layout, cmd/ entry point, CLI commands, or worker
  loop, built and tested with the standard go tools and the full verify bar.
  Do not add an HTTP route. A missing kind line is api: use jedropa-go-
  framework instead.
---

# jedropa-go-layout

Build and review a Go program that is not an HTTP API.

Kind comes from `AGENTS.md`. This skill applies to `library`, `cli`, and `worker`. A missing kind line is `api`: stop and use `jedropa-go-framework`. One kind per repo.

Outbound HTTP belongs in `jedropa-go-api`. Tables, after a Pause yes, belong in `jedropa-go-framework` `references/database.md`. Goroutines and shared state belong in `jedropa-go-concurrency`.

## When this skill applies

A library package, a CLI binary, or a long-running worker. If the task is an HTTP route, the repo's kind is wrong or the user is asking for an `api`. Ask before adding HTTP.

## Source of truth

1. Project `AGENTS.md` — kind, module path, service name, how to run and test.
2. This skill — where the code lives and how it runs.
3. Existing code in the same app — match neighboring packages.
4. `jedropa-go-framework` `references/doc-comments.md` — doc comment shape.

If `AGENTS.md` is missing, say so. Do not invent a kind or a compose service.

## Layout

| Kind | Code | Run inside the container |
| --- | --- | --- |
| `library` | exported package at the module root or a named package; helpers under `internal/` | `go build ./...`, then `go test ./...` |
| `cli` | `cmd/<app-name>/main.go`, logic in packages it calls | `go run ./cmd/<app-name>` |
| `worker` | `cmd/worker/main.go`, loop in a package with a `Run` method | `go run ./cmd/worker` |

`main` stays thin: parse flags, build dependencies, call one function, return an exit code. Logic lives in packages that tests can call without starting a process.

The Compose service stays `sleep infinity`. Dev commands exec in. Do not change the container command to the worker loop.

Do not

- Add an HTTP route or an HTTP server to these kinds.
- Add a second Compose service, a queue, or a database in the same change they did not ask for.
- Add a dependency or a CLI framework. Use the standard `flag` package unless Ropa approved another.
- Start goroutines without a clear owner and a way to stop them (`jedropa-go-concurrency`).
- Turn a `library` into a binary, or a `cli` into a server, unless they asked to change the kind.

## Behavior

Keep the public surface small.

- `library`: exported functions and types. Every exported identifier has a doc comment.
- `cli`: one command per subcommand, parsed with `flag`. Tests call the function behind the command. They do not need a subprocess.
- `worker`: a `Run(ctx context.Context) error` that stops when `ctx` is cancelled. Tests cancel the context or pass a limit. They do not sleep for real time.

A new public function, CLI command, or runtime dependency is a Pause. Ask, then wait.

## Tests and docs

Read `jedropa-go-testing` before adding or changing a test. Add or update a test for the behavior in this slice. Do not change the public behavior to make a test green.

Doc comments: `jedropa-go-framework` `references/doc-comments.md`. Update README and `docs/` in the same commit as the behavior change, and link any new command from `docs/README.md`.

## Review output

When asked to review this code, report

- An HTTP route or server on a non-`api` kind
- Logic in `main` that tests cannot call
- A worker that ignores context cancellation
- A goroutine with no owner or no stop path
- A new dependency that was not approved
