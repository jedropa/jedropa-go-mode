---
name: jedropa-go-performance
description: >-
  Go only (Jedropa Go bot). Use when a Go slice claims a speed, latency,
  throughput, or capacity improvement, or when measuring one: benchmarks
  with go test -bench, pprof profiles, and manual load tests with k6 or
  vegeta. Measure before and after on the same setup, report the numbers
  and the method, and keep load tests out of CI. Paid runs need Ropa's OK.
---

# jedropa-go-performance

Measure performance. Do not guess it. The ai-answers end goal is a head-to-head report on accuracy and performance, so numbers must be reproducible and honest.

## Rules

- Measure first. Optimize only a measured bottleneck.
- Compare like with like: same machine, same data size, same concurrency, same model settings, same build flags. Record them.
- Do not change behavior to win a benchmark. A faster result that breaks parity fails `jedropa-go-parity`.
- Do not add caches, pools, or concurrency without a measurement that shows the gain, and without tests for the new behavior.
- Load tests and benchmarks are manual or optional. They are not part of CI.
- Any load test against a paid deployment, or any run that makes paid Azure calls, needs Ropa's OK on its exact cost first. Prefer fakes for upstreams when measuring the Go service itself.
- Results that include real data text stay local (`runs/`, `reports/`, gitignored). Reports in git hold codes and numbers only.

## Benchmarks

```bash
go test -bench=. -benchmem ./...
go test -bench=BenchmarkName -benchmem -count=10 ./internal/httpapi
```

- Write `func BenchmarkXxx(b *testing.B)` next to the code, using `b.Loop()` or the loop style this app already uses.
- Run several times (`-count`) and compare with care; report median and spread, not a single run.
- Benchmarks use invented data.

## Profiles

- CPU and memory: `go test -bench=. -cpuprofile=cpu.out -memprofile=mem.out ./pkg`, then `go tool pprof cpu.out`.
- A running server can expose `net/http/pprof` only on a local, non-public listener, and only when asked. Never expose it publicly.
- Execution traces: `go test -trace=trace.out`, then `go tool trace trace.out`.
- Profile files are not committed.

## Load tests (manual)

k6 or vegeta, run by hand against a local server or an approved environment. Both are free and open source. Record the tool and version.

- Define the scenario: endpoint, payload (invented text), request rate or virtual users, duration, warm-up.
- Report throughput, error rate, and latency percentiles (p50, p95, p99), plus CPU and memory if available.
- Keep the load script in the repo only if Ropa approved it, documented and linked from `docs/README.md`.

Confirm flags from each tool's `--help` or docs before writing them down.

## Reporting

A performance claim reports: what changed, the setup, before and after numbers, the command used, variance, and caveats. For ai-answers work, also record the run id, git SHA, and cost, as that project's rules require.
