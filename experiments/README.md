# Offline policy validation example

This is a new educational example, built with AI assistance for the public companion after manuscript submission. It is not evidence from the manuscript and it is not a real CPS controller.

The fictional dashboard supports two operations: viewing a named widget and setting a simulated display brightness value. A deterministic validator checks an exact schema, an allowlist and a fixed numeric range (0–100). It returns a decision but never executes an operation.

Run from the repository root:

```bash
python -m experiments.policy_demo
python -m unittest discover -s tests -v
```

The demo prints JSON decisions for hand-authored cases. Tests cover allowed proposals, missing or unexpected fields, unsupported operations, malformed types, unknown widgets, and numeric boundaries.

## Limits

No LLM, retrieval system, hardware, actual security boundary, authentication or real-time behavior is modeled. Validating a dictionary does not validate the truth, provenance, authorization or safety of a language model's recommendation. No model accuracy or attack success rate is claimed. Future evaluation should use held-out cases and an explicitly labeled baseline.
