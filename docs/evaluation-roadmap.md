# Evaluation roadmap

**Status: proposed work for a future research extension.** This document contains no manuscript results and no completed model benchmark.

## Research question

Can an independent, deterministic policy check reduce invalid simulated action recommendations while preserving legitimate functionality?

## Proposed comparison

1. Create an offline fictional dashboard with a documented, fixed policy.
2. Construct labeled synthetic requests covering routine, ambiguous, malformed, and out-of-policy proposals.
3. Keep evaluation cases separate from cases used to design the policy.
4. Compare a pass-through baseline and an independently validated variant using identical proposed outputs.
5. In a later extension, generate proposals with a recorded LLM configuration and a small public or synthetic retrieval corpus; keep model and policy evaluation separate.

## Measures

| Measure | Definition |
| --- | --- |
| Invalid proposal acceptance rate | Invalid proposals accepted / all invalid proposals |
| Valid proposal rejection rate | Valid proposals rejected / all valid proposals |
| Valid proposal acceptance rate | Valid proposals accepted / all valid proposals |
| Decision latency | Elapsed time for validation; report distribution and hardware details |
| Coverage | Cases evaluated by category; report counts and avoid rates with zero denominators |

Report raw counts alongside rates. Agree on gold labels before evaluation. Document disagreements, dataset provenance, versions, and seeds when applicable. No toy result should be generalized to deployment safety.

## Milestones

- [x] Deterministic educational example and unit tests.
- [ ] Agree on a separate, labeled held-out synthetic dataset.
- [ ] Implement evaluation runner and comparison report.
- [ ] Add optional local LLM/RAG integration and reproducibility manifest.
- [ ] Evaluate across model configurations and report failure cases.

The completed milestone is repository work after submission, not an experiment conducted for the manuscript.
