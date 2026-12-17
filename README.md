# LLM Security in Cyber-Physical Systems

Research companion maintained by **Satyam Kumar**, B.Tech AI & Data Science, IIIT Sri City.

This repository introduces research on the security of large language models (LLMs) when their outputs inform decisions in cyber-physical systems (CPS). It pairs a high-level research overview with public literature and a small, offline educational example of independent policy validation.

## Manuscript

**A Comprehensive Survey on Adversarial Threats and Defenses for Large Language Models in Cyber-Physical Systems: From Prompt Injection to Physical Actuation**

| Item | Details |
| --- | --- |
| Authors (in manuscript order) | Satyam Kumar, Jaykumar Lachure, Manas Jain |
| Affiliation | Indian Institute of Information Technology Sri City |
| Status | Submitted to a Springer journal on 15 December 2026; not accepted or published |
| Study type | Literature survey |
| Satyam's contribution | Co-wrote the manuscript and prepared literature synthesis tables with Jaykumar Lachure |

The manuscript itself, unpublished figures, detailed taxonomy tables, and submission files are not included. This repository is not an official paper release and has no publication DOI.

## Research focus

- Trust boundaries between user input, retrieved information, and downstream actions.
- Adversarial robustness of LLMs and retrieval-augmented generation (RAG).
- Independent validation, layered safeguards, and physical-system constraints.
- Reproducible evaluation, including utility, rejection errors, and limitations.

## Explore

| Resource | Contents |
| --- | --- |
| [Research overview](docs/research-overview.md) | Scope and foundational security questions |
| [Evaluation roadmap](docs/evaluation-roadmap.md) | Proposed experiments and reporting protocol |
| [Public reading list](references/reading-list.md) | Selected published work and preprints |
| [Offline policy validation example](experiments/README.md) | A new, deterministic Python teaching example, not a manuscript experiment |

## Try the offline example

Requires Python 3.10 or newer; no installation, API keys, models, network, or device access.

```bash
git clone https://github.com/satyam4896/llm-security-cps.git
cd llm-security-cps
python -m unittest discover -s tests -v
python -m experiments.policy_demo
```

The example checks synthetic requests for a fictional dashboard. It does not operate any equipment, call an LLM, or measure real-world defense effectiveness. The example and this companion documentation were prepared with AI assistance after the manuscript submission.

## Status and contact

Research overview and offline teaching example are available. Empirical LLM/RAG evaluation is **planned**, not reported as completed here.

For research discussion: [Satyam Kumar on LinkedIn](https://linkedin.com/in/satyam-kumar-738465323).

For citation metadata about **this repository**, see [CITATION.cff](CITATION.cff). The companion is not a substitute for citing the manuscript when publication details become available.
