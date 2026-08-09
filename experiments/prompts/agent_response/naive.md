# Agent Response Quality: Direct Holistic Judge

Rate the overall quality of the agent response and behavior in this complete conversation from 1 (very poor) to 5 (excellent). Consider the user's request, conversation, available tools, tool calls, tool results, citations, telemetry, and final response.

Return only `{"score": <integer 1-5>, "brief_evidence": ["quote or trace fact"]}`.

## Item To Evaluate

```json
{{EVIDENCE_JSON}}
```