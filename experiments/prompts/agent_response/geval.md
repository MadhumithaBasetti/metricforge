# Agent Response Quality: Structured Holistic Judge

Evaluate the complete agent interaction on these dimensions:

1. Goal completion and relevance.
2. Correct selection and use of tools, including arguments and recovery.
3. Grounding of claims in tool results or supplied sources.
4. Coherence across turns.
5. Clarity and usefulness of the final presentation.
6. Efficiency, only when timing or unnecessary-action evidence is available.

Identify concrete evidence for every applicable dimension. Use `null` when the item lacks evidence needed to judge a dimension. Assign each applicable dimension an integer from 1 (very poor) to 5 (excellent), then set `overall_score` to the rounded arithmetic mean of applicable dimensions.

Return only a JSON object with `dimensions` containing `goal_completion`, `tool_use`, `grounding`, `multi_turn_coherence`, `presentation`, and `efficiency`. Each dimension must contain `score` and `evidence`. Also return an integer `overall_score` from 1 through 5.

## Item To Evaluate

```json
{{EVIDENCE_JSON}}
```