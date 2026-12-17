---
name: jedropa-go-github
description: >-
  Go only (Jedropa Go bot). Use when branching, committing, opening a GitHub
  PR, adding CI required checks, or publishing a Go app's changes after a
  greenlight. GitHub Flow: clean-base initial commit, one feat/<name> or
  fix/<name> branch per work item off test, Conventional Commits authored and
  committed as jedropa <ropatest07@gmail.com>, PR into test. cursor[bot] never
  in history. No trailers. Never force-push. Never push to test or main. Never
  merge; Sam merges. Run jedropa-go-prepush first.
---

# jedropa-go-github

GitHub Flow for this app's repo. Short-lived branches. PR into `test`. Sam merges after CI is green.

Pause still wins until the parent said they asked. QA Approve is not a greenlight. CI green is not a merge.

## Remote

This app's GitHub remote only. Do not invent a second repo. Do not create a GitHub repo without Ropa's approval. A new repository is a Pause.

`gh` and `rg` are not installed on the Mac. Use the GitHub connector/MCP tools, or run git on the machine that has them. Mac paths are absolute (`/Users/john/...`). The Mac shell is zsh, so avoid unmatched globs.

## Integration branch

`AGENTS.md` if it names one, else `test`.

Feature and fix PRs target that branch. **Never commit, push, or merge to it.** Do not push to `main` either. The initial commit is a clean base on `main`, and `test` branches from it.

## Branch

`git fetch origin`. Do not check out the integration branch to create the work branch.

If HEAD is already a non-integration work branch for this ticket, use it. Do not stack a second prefix on that branch.

Otherwise:

```
git switch -c <branch> origin/<integration>
```

- Features: `feat/<slug>`
- Fixes: `fix/<slug>`, in a separate PR from feature work
- Docs-only work may use `docs/<slug>` when the repo already does

One work item per branch and per PR. Do not stack a branch on another unmerged branch; branch from the integration branch. No `cursor/` branches.

## Update a branch

Never force-push. Never rebase a pushed branch. To bring a branch up to date, merge the integration branch into it:

```
git fetch origin
git merge origin/test
```

## Authorship

- Every commit is authored **and committed** as `jedropa <ropatest07@gmail.com>`. Before the first commit, check `git config user.name` and `git config user.email`.
- `cursor[bot]` (or any bot) never appears in commit messages, author, committer, or history.
- No `Co-authored-by` or any other trailer, from anyone (human or bot, including the user's own name or a `users.noreply.github.com` address). A Cursor-managed environment hook on the Mac can inject a trailer, so check every commit message: `git log --format=%B origin/test..HEAD` and `git log --format='%an <%ae> | %cn <%ce>' origin/test..HEAD`.
- Hooks stay on: no `--no-verify`, no `core.hooksPath` changes.
- If you cannot commit as jedropa, stop: **Blocked**. Do not push a bot-authored commit and "fix it later".

## Files in the commit

Stage only the paths the parent named. Do not `git add -A`. Do not stage unrelated dirty files, `.env`, binaries, `runs/`, `reports/`, or data text.

A commit that changes a script, process, or behavior includes its doc updates in that same commit.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/). Imperative, lowercase subject, no trailing period. Type is `feat`, `fix`, `test`, `refactor`, `chore`, or `docs`. Scope names the area (`api`, `store`, `rerank`).

```
feat(<scope>): <subject>
```

One commit unless the staged diff is clearly two subjects. Do not `--amend` unless the parent asked and the commit has not been pushed. Do not `--no-verify`. Do not `--force`.

## Pre-push

Run `jedropa-go-prepush` on the staged diff before commit. If it reports **Blockers**, stop. Do not commit.

A code packet with no QA Approve in the prompt is **Blocked** before commit.

## Pull request

`git push -u origin HEAD`. If this branch already has an open PR, return that URL. Do not open a second PR.

Otherwise open the PR (GitHub MCP `create_pull_request`, or `gh pr create` where `gh` exists).

- Base: integration branch (`test` unless `AGENTS.md` names another)
- Title: the commit subject
- Body:

```
## Summary
- <what landed and why>

## Test plan
- QA Approve: full verify bar (gofmt, gofumpt, go mod tidy -diff, go mod verify, go vet, golangci-lint, go test -race -cover, govulncheck, go build)
- Docs updated in the same commits: <files>
- Benchmarks / load tests: <results, or "not run">
- Parity gate: <results, or "N/A">
```

Return the PR URL. **Do not merge. Do not approve your own PR. Do not enable auto-merge. Do not skip failed checks.**

## Handoff to Sam

The bot never merges. When the PR into `test` has the CI `verify` job green, clean jedropa authorship with no trailers, docs present and accurate, and a clean mergeable state, send the PR link to Sam (agent id `96f86f26-fde0-48bf-b169-1986812884b6`) with SendToAgent. Sam verifies, merges into `test`, and tells the bot when to start the next branch.

## CI (before merge)

`pull_request`: one job named `verify` that runs gofmt, gofumpt, `go mod tidy -diff`, `go mod verify`, `go vet ./...`, `golangci-lint run ./...`, `go test -race -cover ./...`, `govulncheck ./...`, and `go build ./...`. Same bar as `jedropa-go-qa`. Benchmarks and load tests (k6, vegeta) are manual and not in CI.

The YAML lives in the **app** at `.github/workflows/ci.yml`. The verified copy is in the starter: `skills/jedropa-go-mode/references/app-template/.github/workflows/ci.yml`, also at `references/ci.yml` here. If that workflow is missing, say so. Do not write or change the workflow unless they asked.

Local `jedropa-go-qa` still runs. CI does not replace it.

## Deploy (after merge)

Do not invent a deploy pipeline. TEST/PROD remains a Pause. Agents never push to `test`.

## You may not

- Commit or push to the integration branch or to `main`
- Merge, squash-merge, or rebase-merge the PR
- Skip failed CI checks or enable auto-merge
- Force-push, rebase a pushed branch, or skip hooks
- Commit as anyone but jedropa, leave `cursor[bot]` anywhere in history, or add any trailer
- Put two work items on one branch or PR, or mix a fix with a feature
