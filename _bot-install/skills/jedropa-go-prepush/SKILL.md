---
name: jedropa-go-prepush
description: >-
  Go only (Jedropa Go bot). Review staged git changes in a Go app for bugs,
  regressions, git-rule breaks, and jedropa-go-mode gaps before commit or
  push. Use when asked to review staged changes, pre-push, ready to push,
  check the index, or whether the diff is safe to ship.
---

# Jedropa Go pre-push

Review only what is staged unless the user names more.

## Scope

1. `git status` and `git diff --staged`.
2. If they said push, also `git log @{u}..HEAD` and `git diff @{u}...HEAD` when upstream exists.
3. Read `AGENTS.md` for paths in the diff.
4. Do not commit, push, or amend unless they asked.

## Look for

- **Git rules:** branch not `feat/<slug>` or `fix/<slug>` (or `docs/<slug>` for docs-only); more than one work item on the branch; a fix mixed with a feature; branch stacked on another unmerged branch; commit author or committer not `jedropa <ropatest07@gmail.com>`; `cursor[bot]` in any message, author, or committer; any `Co-authored-by` or other trailer; a `cursor/` branch; signs of a force-push or rebase of a pushed branch; hooks disabled (`--no-verify`, `core.hooksPath`); target is `test` or `main` directly.
- A new dependency, dependency bump, new top-level folder, or migration that Ropa did not approve. A new dependency with a security alert.
- Auth, tokens, CORS `*`, or a new public surface (a new route, public function, or CLI command) that was not in an approved plan.
- Postgres, pgvector, a reranker container, or a second Compose service that was not in an approved plan.
- A paid step (Azure calls, paid resources, load tests against paid deployments) with no OK on its exact cost.
- Starting the roadmap ai-answers Go API build before Ropa approved it.
- New outbound vendor, first credentialed live fetch, or full sync that was not in an approved plan.
- Domain writes that `AGENTS.md` assigns to another app, copied into this repo. Writes to a read-only database.
- Live Postgres, vendor HTTP, the reranker, or production data used in tests.
- Tests missing for a behavior change, or tests made green by changing the public behavior. Tests not run with `-race`.
- Outbound HTTP in the slice with no fixture, or tests that do not fake from that fixture.
- Go or test diffs with no `jedropa-go-qa` Approve (full verify bar, mock audit, documentation including doc comments). This skill does not run those tools. Block if they were skipped.
- Goroutines with no owner or stop path, shared state without synchronization, I/O without a context deadline, unchecked errors, unclosed bodies or rows.
- Secrets, `.env` values, PII, or real data text in the diff (including fixtures, `runs/`, `reports/`, and `docs/jedropa-memory/`).
- Docs missing or stale for behavior, script, process, or verify-step changes. A new command or process not linked from `docs/README.md`.
- New or changed exported identifiers missing a doc comment that starts with the identifier's name.

## Output

- **Blockers.** Must fix before push. File, line, why, what "fixed" means.
- **Ask.** Needs a human call (new dependency, new public surface, database, paid step, rollout).
- **Nits.** Optional.
- **Not reviewed.** Unstaged files or skipped checks. Say that plainly.

Do not rewrite the diff unless they ask. A clean review can be "no blockers."
