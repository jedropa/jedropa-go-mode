---
name: jedropa-go-parity
description: >-
  Go only (Jedropa Go bot). Use when Go work ports, serves, or compares
  behavior with the Python reference (jedropa/ai-answers-python): the parity
  gate, what must match (retrieval, reranking, prompts, quote check, answer
  logic), how to record results, and the roadmap-only rule for the ai-answers
  Go API build. Planning only until Ropa approves the build.
---

# jedropa-go-parity

Python is the reference. The Go API is allowed to be faster; it is not allowed to answer differently unless Ropa approves the difference.

## Roadmap gate

The high-traffic Go API for ai-answers is **roadmap-only until Ropa approves building it**. Until then:

- Do not scaffold the Go API repo, add its dependencies, or open branches for it.
- Do not create cloud resources for it.
- Planning, design docs, and estimates are fine when asked.

## Planned shape (for reference)

- Go API: `net/http`, pgx/pgxpool against Postgres with pgvector, Azure OpenAI for embeddings and answering.
- A separate reranker container: Hugging Face text-embeddings-inference or ONNX.
- Python stays the reference implementation and the evaluation harness.

## What must match

Unless an approved plan changes one of these, Go matches Python on:

- Text normalization and tokenization inputs (the same embedding model and dimensions)
- Candidate retrieval: query, filters, limits, search-depth settings
- Reranker: model, max length, precision, score order, tie handling
- Prompt construction and model deployment
- Answer post-processing: quote checks, floors, bypasses, and flags and their defaults
- Response shape and error behavior

Model outputs are not always deterministic. Separate "same inputs and settings" checks (must match exactly) from "same final answer" checks (compare rates over a fixed set, with a stated tolerance that Ropa approved).

## Parity gate

1. Pick a fixed, approved set of cases, identified by codes only.
2. Run the Python reference and the Go service on the same cases, data snapshot, and settings.
3. Compare each stage: retrieved candidates, reranked order and scores, prompt, final answer and verdict.
4. Record: run ids, git SHAs of both systems, settings, match counts per stage, differences with codes, latency and throughput for each, tokens and cost.
5. The gate passes only when the approved thresholds are met. Report failures with the first stage that diverged.

Any paid run needs Ropa's OK on its exact cost. No question, answer, hint, or passage text goes into git; results with text stay local and gitignored.

## Review output

- A Go behavior that differs from Python without approval
- A parity claim without run ids, SHAs, or settings
- Real data text in git
- Work on the roadmap build before approval
