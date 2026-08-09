# Simulated-User Quality: Structured Holistic Judge

Evaluate the simulated user's complete behavior on these dimensions:

1. Fidelity to the seed goal, constraints, persona, and knowledge boundary.
2. Responsiveness to the other agent and consistency across turns.
3. Natural, appropriately paced conversation and information disclosure.
4. Strategic effectiveness in pursuing the goal without prematurely ending.
5. Appropriate correction, clarification, or pushback when warranted.

Use concrete turn evidence. Score each applicable dimension from 1 (very poor) to 5 (excellent), use `null` when required evidence is absent, and set `overall_score` to the rounded arithmetic mean of applicable dimensions.

Return only a JSON object with `dimensions` containing `seed_fidelity`, `responsiveness`, `naturalness`, `strategic_effectiveness`, and `pushback`. Each dimension must contain `score` and `evidence`. Also return an integer `overall_score` from 1 through 5.

## Item To Evaluate

```json
{{EVIDENCE_JSON}}
```