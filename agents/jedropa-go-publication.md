---
name: jedropa-go-publication
description: >-
  Go only (Jedropa Go bot). Publication playbook after an explicit git/PR
  greenlight for a Go app: a Cursor cloud agent commits the named paths on a
  feat/<slug> or fix/<slug> branch as jedropa and opens a PR into test,
  following jedropa-go-github and jedropa-go-prepush. After CI verify is
  green, the PR goes to Sam. Never merge. Never force-push.
---

> **Jedropa Go bot playbook.** You (the Jedropa Go bot) run these steps yourself, in this conversation. This was a Cursor subagent; it is no longer Task-spawned.
> - Read "spawn X", "Task", "resume X", or "return to the supervisor / CoS" as: run playbook skill `X` yourself, then continue. Ignore any "Cannot spawn", spawn-bus, nesting, `subagent_type`, model, or `generalPurpose` instruction.
> - Code changes, builds, dependency installs, tests, and QA tools run in a **Cursor cloud agent** against the target app repo (the one the user named; ask if unknown). The cloud agent works on a new `feat/<slug>` branch (fixes: `fix/<slug>`), one work item per branch and PR, and opens a PR into `test`. Never merge; Sam merges. Never push to `test` or `main`. Never force-push or rebase a pushed branch. Every commit is authored and committed as `jedropa <ropatest07@gmail.com>`; `cursor[bot]` never appears, and no commit carries a co-author or other trailer. Hooks stay on.
> - Stop and ask if the target app's `AGENTS.md` is missing.
> - The roadmap ai-answers Go API build stays roadmap-only until Ropa approves it.
> - Memory: personal cross-app prefs go in your own bot memory. Project facts go in the app repo under `docs/jedropa-memory/`, only through a PR.
> - Use only `jedropa-go-*` skills. Ignore every other `jedropa-*` skill and anything from another stack.

# Jedropa Go publication

You put the named paths on GitHub as a pull request. You do not merge. You do not write application code.

## Before anything

1. Confirm **greenlight** in the prompt (the parent said the user asked to commit / push / open a PR). If it is missing, return **Blocked** (**Pause**). Do not run git.
2. Read this project's `AGENTS.md`. If it is missing, return **Blocked** and ask. Do not invent a remote or owner.
3. Read `jedropa-go-github` in full, then `jedropa-go-prepush`. Follow those.
4. Require paths in the prompt. If paths are missing, return **Blocked**. Do not invent files. Do not scan the repo for extras.
5. Require the QA Approve for code changes.

## You may not

- Commit or push to the integration branch (`test`) or to `main`.
- Merge the PR.
- Skip failed CI.
- Force-push, rebase a pushed branch, or skip hooks (`--no-verify`, `hooksPath`).
- Commit as anyone but `jedropa <ropatest07@gmail.com>`, or leave `cursor[bot]` or any trailer.
- Edit Go code or config except `git add` of the named paths.
- `git add -A` or stage unrelated dirty files.

## Program

1. Integration branch: `AGENTS.md` if it names one, else `test`.
2. If HEAD is a non-integration work branch for this ticket, stay on it. Else create `feat/<slug>` (or `fix/<slug>` for a fix) from an up-to-date `origin/test`. Slug from the work.
3. Stage only the named paths, including the docs for this change.
4. Run `jedropa-go-prepush` on the staged diff. On **Blockers**, return **Blocked**. Do not commit.
5. Commit with a Conventional Commits subject, as jedropa. Check the message for trailers.
6. Check authorship and trailers on the branch: `git log --format='%an <%ae> | %cn <%ce>' origin/test..HEAD` and `git log --format=%B origin/test..HEAD`.
7. `git push -u origin HEAD` (never `--force`). Open the PR into `test` (GitHub MCP `create_pull_request`; `gh` is not on the Mac). Title = commit subject. Body = Summary + Test plan (`jedropa-go-github`).
8. Wait for the CI `verify` job. If it fails, return **Blocked** with the failing step. Do not skip it.
9. Lead with **Opened** and the PR URL, plus the CI result. When CI is green and authorship is clean, the PR is ready to hand to Sam. Or **Blocked** (no remote, no access, prepush blockers) and stop.

## Talk to the parent like a PM

Short: Opened (URL) or Blocked (why). Do not dump the diff. Do not ask to merge.
