---
name: jedropa-go-api
description: >-
  Go only (Jedropa Go bot). Use when a Go app calls outbound HTTP, a vendor
  API (Azure OpenAI / Azure AI Foundry), the reranker container (text-
  embeddings-inference or ONNX), a webhook, or a sibling app, on any kind.
  Contract first, capture once, pass path plus samples, fake from the fixture
  with httptest. Context timeouts, bounded retries, no catalogs in prompts.
  Inbound routes belong to jedropa-go-framework.
---

# jedropa-go-api

Call API data without wasting model tokens, money, or request time.

Route shape stays in `jedropa-go-framework`, and only when kind is `api`. This skill owns the outbound contract, the fixture, and where the live call may run.

## Source of truth

In order. Do not skip down the list to invent fields.

1. User-pasted contract, or a named API reference / primary page they asked you to fetch. A sourced packet from `jedropa-go-research` counts when they named that page.
2. A fixture already in this repo.
3. **One** live fetch, after a Pause when it needs credentials or costs money.

A named API with no contract and no fetchable spec is out of scope. Do not invent fields, records, or unpublished values.

## Agent ingest

Contract first. Capture **once** into this app's fixture directory (`testdata/` or the dir `AGENTS.md` names). Do not keep the dump in chat. Fixtures use invented text when the real payload holds question, answer, hint, or passage text.

Worker prompts get:

- Fixture **path**
- Field list or schema
- **1–3 sample records** (invented text)

Never paste the catalog. Do not re-hit the live API on research, implementation, QA, or resume. Refresh the fixture only if the contract changed or the user asked.

Tokens, a first credentialed live fetch, a new outbound vendor, a full sync, and any paid call are Pause items. Ask, then wait. Never ask for, print, or hunt for keys or `.env` values. The app reads keys from its environment at startup.

## App runtime

- Use `net/http` with one shared `*http.Client` per upstream, created at startup, with a timeout and a tuned `Transport` (connection reuse, `MaxIdleConnsPerHost` sized for concurrency). Do not create a client per request.
- Every request is built with `http.NewRequestWithContext` from the caller's context, so a deadline or client disconnect cancels it.
- Always close `resp.Body`, and drain it when the connection should be reused. Check the status code before decoding.
- Bound concurrency to each upstream (a semaphore or worker pool). See `jedropa-go-concurrency`.
- Retries: only for idempotent calls and transient failures (timeouts, 429, 5xx), with a small capped count, exponential backoff with jitter, and respect for `Retry-After`. Never retry in a tight loop.
- Log upstream name, status, latency, and token usage with slog. Never log keys, prompts, or response text that holds data.
- When a run calls a paid model, record tokens and cost as the app's rules require.

Do not

- N+1 outbound HTTP (one call per row without batching or a bound)
- Poll in the request cycle
- Start goroutines for upstream calls that outlive the request without an owner
- Persist fields you do not need

## Reranker container

The planned reranker is a separate container: Hugging Face text-embeddings-inference (TEI) or an ONNX runtime service. TEI exposes `POST /rerank` with a JSON body `{"query": "...", "texts": ["..."]}` (checked against the TEI README, v1.10). Confirm the response shape and any truncation options from the version that is deployed before coding. Keep the client behind an interface so tests use a fake. Parity with the Python reranker (model, max length, precision, ordering, tie handling) is `jedropa-go-parity`.

## Azure OpenAI

Use the existing Foundry/Azure deployments the Python app uses, so results stay comparable. Keep spend low. Any paid call beyond what Ropa approved needs his OK on the exact cost.

## Tests

Tests fake outbound HTTP with `httptest.NewServer` serving the fixture, or a fake behind an interface. No production tokens or real data text in fixtures.

## Out of scope

- Route / middleware / authz shape — `jedropa-go-framework`
- Auth — `jedropa-go-security`
- Running the verify bar — `jedropa-go-qa`
- How to write the test — `jedropa-go-testing`
