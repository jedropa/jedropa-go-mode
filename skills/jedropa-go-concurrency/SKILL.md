---
name: jedropa-go-concurrency
description: >-
  Go only (Jedropa Go bot). Use when a Go slice starts goroutines, shares
  state, fans out work, pools workers, or handles cancellation and shutdown.
  Every goroutine has an owner and a stop path; context carries cancellation
  and deadlines; shared state is synchronized; bounded concurrency only; the
  race detector must pass.
---

# jedropa-go-concurrency

Concurrency rules for Jedropa Go apps. High traffic makes goroutine leaks, unbounded fan-out, and data races expensive, so these rules are checked in review and by `go test -race`.

## Ownership

- Every goroutine has an owner that knows when it stops. Do not start a goroutine without a clear stop path.
- Prefer structured lifetimes: start workers at startup, stop them on shutdown. A request handler waits for the goroutines it starts before it returns, unless the work is owned by a longer-lived component.
- Pass `context.Context` as the first parameter. Cancel it to stop work. Never store a context in a struct unless there is no other way.
- Do not fire-and-forget work the caller depends on.

## Bounds

- Bound concurrency: a fixed worker pool, or a semaphore (for example a buffered channel). No unbounded goroutine per item over a large input.
- Bound queues and channels. An unbounded buffer hides overload until memory runs out.
- Propagate backpressure: when a limit is hit, wait with the context deadline, or reject early with a clear status (for example 503), as the design says.

## Shared state

- Share memory by communicating, or protect it with `sync.Mutex` / `sync.RWMutex`. Document which lock protects which fields.
- Use `sync/atomic` only for simple counters and flags.
- `sync.Once` for one-time setup. Maps are not safe for concurrent writes.
- `pgxpool.Pool` and `*http.Client` are safe for concurrent use; share one of each.

## Channels and errors

- The sender closes a channel, never the receiver.
- A goroutine reports errors to its owner (an error channel, or an error group). Do not drop errors.
- Avoid goroutine leaks on early return: every send and receive must be able to exit on `ctx.Done()`.
- Recover panics at goroutine boundaries you own (request middleware, worker loop), log them, and fail that unit of work.

## Timeouts and shutdown

- Every outbound call, query, and wait has a deadline from the context or an explicit timeout.
- On SIGINT/SIGTERM: stop accepting new requests, let in-flight requests finish within the shutdown timeout, then stop workers and close the pool.

## Extra concurrency libraries

The standard library is the default. `golang.org/x/sync/errgroup` or similar is a new dependency: it needs Ropa's approval and no security alerts.

## Tests

- Run with `-race` always.
- Test cancellation: cancel the context and assert the work stops.
- Do not use real-time sleeps to wait for goroutines; synchronize on channels or completion.
- Use `testing/synctest` only if the installed Go version supports it and the app already uses it.

## Review output

- A goroutine with no owner or stop path
- Unbounded fan-out or an unbounded channel
- Shared state without synchronization, or a race reported by `-race`
- A context ignored or replaced with `context.Background()` inside a request
- A dropped error from a goroutine
