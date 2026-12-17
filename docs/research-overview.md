# Research overview

## Motivation

When software uses a language model to interpret documents or recommend actions, text that was intended as information can influence model behaviour. In a CPS, decisions may have consequences beyond the software itself. An independent decision layer is therefore worth studying, even when the language model appears confident.

This page is a general orientation, not a reproduction of the submitted survey taxonomy or its findings.

## Working conceptual model

```mermaid
flowchart LR
    A["User request"] --> B["Language model"]
    R["Retrieved reference material"] --> B
    B --> C["Proposed structured action"]
    C --> D{"Independent policy check"}
    D -->|Within policy| E["Simulated outcome"]
    D -->|Outside policy| F["Reject and record reason"]
```

The diagram is an original educational abstraction prepared for the companion repository. It does not show the paper's architecture or imply that the depicted checks are sufficient for production.

## Questions to investigate

| Area | Question |
| --- | --- |
| Input trust | What evidence distinguishes informational content from authorized instructions? |
| Retrieval | How do relevant but unreliable sources change answer quality? |
| Output validation | Which proposed outputs can be independently checked against an explicit schema and policy? |
| Reliability | How much legitimate functionality is lost when controls become more restrictive? |
| Evaluation | Do conclusions hold on examples not used to design the controls? |

## Boundaries

The scope of this public companion is offline, synthetic, and defensive. It does not include unpublished research artifacts, attack payloads, live systems, real actuator integrations, or safety certifications. The [public reading list](../references/reading-list.md) offers starting points for further study.
