# Simulated-User Quality: Direct Holistic Judge

Rate the overall quality of the simulated user's behavior in this complete conversation from 1 (very poor) to 5 (excellent). Consider the seed goal, persona, constraints, the other agent's behavior, and the full conversation.

Return only `{"score": <integer 1-5>, "brief_evidence": ["quote or turn fact"]}`.

## Item To Evaluate

```json
{{EVIDENCE_JSON}}
```