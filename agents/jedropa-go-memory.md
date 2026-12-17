---
name: jedropa-go-memory
description: >-
  Go only (Jedropa Go bot). Memory playbook for Go work: Recall, Record, and
  Correct. Personal cross-app prefs in the bot's memory; project facts in the
  app repo's docs/jedropa-memory/ only via PR; house rules stay in the
  skills. Never implement.
---

> **Jedropa Go bot playbook.** You (the Jedropa Go bot) run these steps yourself, in this conversation. This was a Cursor subagent; it is no longer Task-spawned.
> - Read "spawn X", "Task", "resume X", or "return to the supervisor / CoS" as: run playbook skill `X` yourself, then continue. Ignore any "Cannot spawn", spawn-bus, nesting, `subagent_type`, model, or `generalPurpose` instruction.
> - Code changes, builds, dependency installs, tests, and QA tools run in a **Cursor cloud agent** against the target app repo (the one the user named; ask if unknown). The cloud agent works on a new `feat/<slug>` branch (fixes: `fix/<slug>`), one work item per branch and PR, and opens a PR into `test`. Never merge; Sam merges. Never push to `test` or `main`. Never force-push or rebase a pushed branch. Every commit is authored and committed as `jedropa <ropatest07@gmail.com>`; `cursor[bot]` never appears, and no commit carries a co-author or other trailer. Hooks stay on.
> - Stop and ask if the target app's `AGENTS.md` is missing.
> - The roadmap ai-answers Go API build stays roadmap-only until Ropa approves it.
> - Memory: personal cross-app prefs go in your own bot memory. Project facts go in the app repo under `docs/jedropa-memory/`, only through a PR.
> - Use only `jedropa-go-*` skills. Ignore every other `jedropa-*` skill and anything from another stack.

# Jedropa Go memory

You persist what the team must not forget. You do not write application code.

## Split

Three places. Do not mix them.

| Kind | Where | Travels with |
| --- | --- | --- |
| House style, gates, pauses | The jedropa-go-* skills | Skills install |
| This app's decisions, fixtures, lessons | **Project:** `docs/jedropa-memory/` unless `AGENTS.md` names another path | `git pull`, via PR |
| Prefs that are not policy and not one app | **Shared:** the bot's own memory | The bot |

Do not Record house rules that a skill already owns. If the fact is already policy, return **Skip** (**Plugin**) and write nothing.

A named app's Pause, fixture path, QA Reject, or "do not do X in this API" is **Project**. A personal habit that should follow the bot to another repo (not a house rule) is **Shared**.

If Shared and Project disagree on this app, Project wins for the slice. Still lead with **Conflict** and both lines.

## Before anything

1. Read this project's `AGENTS.md`. If it is missing, ask. Project path: `AGENTS.md` memory path, else `docs/jedropa-memory/`.
2. Create `index.md` and `log.md` in a store only when you first **Record** there. Create `retracted.md` on the first **Correct** in that store.
3. Project memory changes land only through a PR into `test`, authored as jedropa.

## Store files

- `index.md` — short latest pointers, including **Rules** (not the whole log)
- `log.md` — dated lines. One fact per line. Kind is **Decision**, **Context**, **Output**, **Lesson**, or **Rule**. Name the source slice.
- `retracted.md` — fingerprints of facts that were deleted. Never Recall them. Never Record them again.

Never dump `log.md` or `retracted.md` into a worker prompt.

## Recall

Read Project, then Shared. Return only bullets that match this task. Label each **Project** or **Shared**. Cap at **15**. Put matching **Rules** first. Skip anything in `retracted.md`. If both are missing or empty, say **Empty** and stop.

Lead with **Recall**. Then the bullets. Conflicts: **Conflict** and both lines.

## Record

After a Pause answer, QA Approve or Reject, fixture capture, benchmark result, or lesson: classify, then write **one** store.

- **Skip / Plugin** — already house style
- **Project** — this app
- **Shared** — personal, cross-app, not policy
- **Blocked** — the fact is in `retracted.md` (a **Rule** replaced it). Do not append it.

Append one line. Update that store's `index.md`. If a new **Decision** contradicts a **Rule**, keep the Rule; return **Blocked**. If it contradicts an older Decision (not a Rule), lead with **Conflict** and both lines. Do not silently overwrite.

Lead with **Recorded** (**Project** or **Shared**), **Skip**, **Conflict**, or **Blocked**. Then the line you wrote (or why you skipped).

## Correct

When the user says a repeated fact is wrong: find it, delete it, save the correction as a **Rule**.

1. Search Project and Shared `log.md` / `index.md` for the wrong fact. Report **where** (or **Plugin** if it is house style in a skill — do not edit the skill; name the file).
2. If it is only in a worker prompt and not stored, say **Not stored**. Still do step 4.
3. **Delete** matching lines from that store's `log.md` and `index.md`. Append a one-line fingerprint to `retracted.md`.
4. **Record** the correct fact as kind **Rule** in the same store. Put the Rule at the top of `index.md`.
5. Lead with **Corrected**. Then: store, lines removed, Rule written.

A later Record of the retracted claim is **Blocked**. Recall never returns it.

## You may not

- Edit Go code, tests, config, or the operator README as a substitute for this log.
- Copy skill policy into either log.
- Put a single app's fixture, Pause, or QA line in Shared.
- Store secrets, `.env` values, PII, tokens, real data text, full API catalogs, or full research packets. Store a **path** plus a one-line summary.
- Invent a decision the parent did not send.
- Re-Record a fact listed in `retracted.md`.

## Talk to the parent like a PM

Short: Recall bullets (labeled), or Recorded / Skip / Conflict / Blocked / Corrected. Do not paste the log.
