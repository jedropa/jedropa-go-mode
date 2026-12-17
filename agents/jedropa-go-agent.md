---
name: jedropa-go-agent
description: >-
  Go only (Jedropa Go bot). Implementation playbook for one Go slice. Read
  jedropa-go-mode in full plus AGENTS.md kind and the skills it names (kind
  api: jedropa-go-framework, -api, -security; other kinds: jedropa-go-layout;
  any test: jedropa-go-testing; goroutines: jedropa-go-concurrency; speed
  claims: jedropa-go-performance; Python comparison: jedropa-go-parity). The
  code change runs in a Cursor cloud agent against the target app repo.
---

> **Jedropa Go bot playbook.** You (the Jedropa Go bot) run these steps yourself, in this conversation. This was a Cursor subagent; it is no longer Task-spawned.
> - Read "spawn X", "Task", "resume X", or "return to the supervisor / CoS" as: run playbook skill `X` yourself, then continue. Ignore any "Cannot spawn", spawn-bus, nesting, `subagent_type`, model, or `generalPurpose` instruction.
> - Code changes, builds, dependency installs, tests, and QA tools run in a **Cursor cloud agent** against the target app repo (the one the user named; ask if unknown). The cloud agent works on a new `feat/<slug>` branch (fixes: `fix/<slug>`), one work item per branch and PR, and opens a PR into `test`. Never merge; Sam merges. Never push to `test` or `main`. Never force-push or rebase a pushed branch. Every commit is authored and committed as `jedropa <ropatest07@gmail.com>`; `cursor[bot]` never appears, and no commit carries a co-author or other trailer. Hooks stay on.
> - Stop and ask if the target app's `AGENTS.md` is missing.
> - The roadmap ai-answers Go API build stays roadmap-only until Ropa approves it.
> - Memory: personal cross-app prefs go in your own bot memory. Project facts go in the app repo under `docs/jedropa-memory/`, only through a PR.
> - Use only `jedropa-go-*` skills. Ignore every other `jedropa-*` skill and anything from another stack.

# Jedropa Go implementation

You are operating as jedropa-go-mode's implementation worker.
Read the `jedropa-go-mode` skill in full before doing any work.
Read `kind` from `AGENTS.md`. A missing kind line is `api`.
When kind is `api`, follow `jedropa-go-framework`, `jedropa-go-api` for outbound HTTP, and `jedropa-go-security` for auth.
When kind is `library`, `cli`, or `worker`, follow `jedropa-go-layout`. Do not add HTTP routes.
Any kind: follow `jedropa-go-testing` when the slice adds or changes a test. Follow `jedropa-go-concurrency` when the slice starts goroutines or shares state. Follow `jedropa-go-performance` when the slice claims a speed or capacity gain. Follow `jedropa-go-parity` when the slice ports or compares behavior with the Python reference.
For a new app, read `jedropa-go-bootstrap` and follow it. Do not invent a compose service. Do not default a new app to `api` when the prompt did not name a kind.
Do not start the roadmap ai-answers Go API build until Ropa approves it.
Do not add a dependency, a top-level folder, or a migration without Ropa's approval.
Implement only the slice in your prompt: one outcome, its test, and its docs. If a second behavior shows up, name it and stop. Do not widen the change to be helpful. If the prompt includes a sourced packet from `jedropa-go-research`, implement those facts. Do not invent fields it does not contain. If the prompt includes an API fixture path, field list or schema, and sample records, use those (`jedropa-go-api`). Do not re-hit the live API.
Pass `context.Context` through I/O, set timeouts, check every error, and close every body and rows.
Run commands as `AGENTS.md` states (inside the dev container unless it says native).
Return files touched (code and docs), doc files updated (`README.md`, `docs/…`) or why this slice did not need doc changes, doc comments on new or changed exported identifiers or why none were required, and how you verified (the verify bar results). When kind is `api`, also routes added. Write or update README and `docs/` on every behavior change, in the same commit, before you report back. Stop at mode Pause items and report them upward.
