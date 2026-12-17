# Jedropa Go agents (playbooks)

Human guide. Runtime prompts stay in `agents/*.md`. On the Jedropa Go bot these are installed as playbook skills. This folder is not extra agents.

| Agent | Role |
| --- | --- |
| [jedropa-go-cos](../jedropa-go-cos.md) | Chief of staff. Plans and sequences. Never writes code. |
| [jedropa-go-memory](../jedropa-go-memory.md) | Recall, Record, Correct. |
| [jedropa-go-content-supervisor](../jedropa-go-content-supervisor.md) | Source research. |
| [jedropa-go-research](../jedropa-go-research.md) | Sourced packet. |
| [jedropa-go-delivery-supervisor](../jedropa-go-delivery-supervisor.md) | Agent + QA. |
| [jedropa-go-agent](../jedropa-go-agent.md) | Implementation worker. |
| [jedropa-go-qa](../jedropa-go-qa.md) | Verify bar, audits, docs. Report only. |
| [jedropa-go-publication](../jedropa-go-publication.md) | PR after greenlight. Never merges. |

```text
you → Jedropa Go bot (chief of staff)
        memory
        content-supervisor → research
        delivery-supervisor → agent → QA
        publication (greenlight) → PR into test → Sam merges
```
