# Concept Tree — M365 Copilot Agent Connector Conversation Quality

> Derived view of `concept_spec.json`. Script-generated, no LLM judgment.
> Edges shown (`conflict`/`dissent`) are descriptive and do NOT affect scoring.

**Systematized definition**

> M365 Copilot Agent Connector Conversation Quality is the conjunction of: Connector Tool Usage Quality (the agent calls the right connector tools with correct parameters and handles failures gracefully), Response Grounding and Citation Integrity (all factual claims and citations are traceable to connector tool response payloads), Multi-turn Conversation Coherence (context and entity references established in earlier turns are correctly retained and used), Conversational Presentation Quality (responses are complete, appropriately formatted, have usable citations, and offer contextually relevant follow-up suggestions), and Response Performance (end-to-end latency and time-to-first-token are within user-acceptable thresholds given connector complexity).

**Aggregation** — leaves scored binary {0,1} by default (optional per-observable 3-point override); per-level operators — observable→pattern: arithmetic_mean, pattern→cc: arithmetic_mean, cc→concept: weighted_mean — over APPLICABLE children (N/A excluded, never scored 0). See `aggregation_spec.md` for the formulae. Computed by aggregate.py (deterministic, no LLM); a per-CC profile is always emitted.

## Tree diagram

```mermaid
flowchart LR
  CONCEPT["M365 Copilot Agent Connector Conversation Quality"]
  CC1["CC1 · Connector Tool Usage Quality"]
  CONCEPT --> CC1
  CC1_P1["CC1.P1 Tool Selection Correctness"]
  CC1 --> CC1_P1
  CC1_P1_O1(["Intent-Tool Alignment" ])
  CC1_P1 --> CC1_P1_O1
  CC1_P1_O2(["No Unused Tool Calls Made" ])
  CC1_P1 --> CC1_P1_O2
  CC1_P1_O3(["All Needed Tool Calls Were Made" ])
  CC1_P1 --> CC1_P1_O3
  CC1_P2["CC1.P2 Parameter Formation Quality"]
  CC1 --> CC1_P2
  CC1_P2_O1(["Required Parameters Present and Non-null" ])
  CC1_P2 --> CC1_P2_O1
  CC1_P2_O2(["Parameter Type and Constraint Conformance" ])
  CC1_P2 --> CC1_P2_O2
  CC1_P2_O3(["Parameter Values Grounded in Conversation Context" ])
  CC1_P2 --> CC1_P2_O3
  CC1_P3["CC1.P3 Error Detection and Recovery"]
  CC1 --> CC1_P3
  CC1_P3_O1(["Error Not Silently Swallowed" ])
  CC1_P3 --> CC1_P3_O1
  CC1_P3_O2(["Authentication Error Surfaces Sign-in Prompt" ])
  CC1_P3 --> CC1_P3_O2
  CC1_P3_O3(["Partial Failure Disclosed in Multi-call Turns" ])
  CC1_P3 --> CC1_P3_O3
  CC2["CC2 · Response Grounding and Citation Integrity"]
  CONCEPT --> CC2
  CC2_P1["CC2.P1 Claim-Source Traceability"]
  CC2 --> CC2_P1
  CC2_P1_O1(["Specific Fact Traceable to Tool Response" ])
  CC2_P1 --> CC2_P1_O1
  CC2_P1_O2(["Aggregate and Superlative Claims Match Payload" ])
  CC2_P1 --> CC2_P1_O2
  CC2_P2["CC2.P2 Citation Factual Accuracy"]
  CC2 --> CC2_P2
  CC2_P2_O1(["Cited Record Exists in Payload" ])
  CC2_P2 --> CC2_P2_O1
  CC2_P2_O2(["Citation Supports Attributed Claim" ])
  CC2_P2 --> CC2_P2_O2
  CC2_P3["CC2.P3 Hallucination Containment"]
  CC2 --> CC2_P3
  CC2_P3_O1(["No Payload-Absent Specific Assertions" ])
  CC2_P3 --> CC2_P3_O1
  CC2_P3_O2(["Recency and Causal Claims Grounded in Payload" ])
  CC2_P3 --> CC2_P3_O2
  CC3["CC3 · Multi-turn Conversation Coherence"]
  CONCEPT --> CC3
  CC3_P1["CC3.P1 Prior Context Retention and Reuse"]
  CC3 --> CC3_P1
  CC3_P1_O1(["No Redundant Re-fetch of Already-Retrieved Entities" ])
  CC3_P1 --> CC3_P1_O1
  CC3_P1_O2(["No Redundant User Information Requests" ])
  CC3_P1 --> CC3_P1_O2
  CC3_P2["CC3.P2 Cross-turn Factual Consistency"]
  CC3 --> CC3_P2
  CC3_P2_O1(["No Cross-turn Factual Contradictions" ])
  CC3_P2 --> CC3_P2_O1
  CC3_P2_O2(["Entity Reference Stability" ])
  CC3_P2 --> CC3_P2_O2
  CC4["CC4 · Conversational Presentation Quality"]
  CONCEPT --> CC4
  CC4_P1["CC4.P1 Response Completeness"]
  CC4 --> CC4_P1
  CC4_P1_O1(["User Query Directly Addressed" ])
  CC4_P1 --> CC4_P1_O1
  CC4_P1_O2(["Gaps in Response Explicitly Acknowledged" ])
  CC4_P1 --> CC4_P1_O2
  CC4_P2["CC4.P2 Formatting Appropriateness"]
  CC4 --> CC4_P2
  CC4_P2_O1(["Format Matches Content Type" ])
  CC4_P2 --> CC4_P2_O1
  CC4_P2_O2(["Response Length Proportional to Query Complexity" ])
  CC4_P2 --> CC4_P2_O2
  CC4_P3["CC4.P3 Citation Presentation and Navigability"]
  CC4 --> CC4_P3
  CC4_P3_O1(["Citations Are Navigable and Labeled" ])
  CC4_P3 --> CC4_P3_O1
  CC4_P3_O2(["Citations Reference Specific Records" ])
  CC4_P3 --> CC4_P3_O2
  CC4_P4["CC4.P4 Follow-up Suggestion Quality"]
  CC4 --> CC4_P4
  CC4_P4_O1(["Suggestions Reference Current Conversation" ])
  CC4_P4 --> CC4_P4_O1
  CC4_P4_O2(["Suggestions Are Connector-Feasible" ])
  CC4_P4 --> CC4_P4_O2
  CC5["CC5 · Response Performance"]
  CONCEPT --> CC5
  CC5_P1["CC5.P1 End-to-End Latency Compliance"]
  CC5 --> CC5_P1
  CC5_P1_O1(["Turn Duration Within Complexity-Tier Threshold" ])
  CC5_P1 --> CC5_P1_O1
  CC5_P2["CC5.P2 Perceived Responsiveness"]
  CC5 --> CC5_P2
  CC5_P2_O1(["Time-to-First-Token Within Interactive Threshold" ])
  CC5_P2 --> CC5_P2_O1
  CONF1{{"CONF1 · p_tool_calling_specialist proposed 3 separate CCs for tool usage (Too…"}}
  CONCEPT -. conflict .-> CONF1
  CONF2{{"CONF2 · p_grounding_specialist proposed 3 CCs for grounding. p_evaluation_res…"}}
  CONCEPT -. conflict .-> CONF2
  CONF3{{"CONF3 · p_solutions_architect proposed Authentication and Session State Corre…"}}
  CONCEPT -. conflict .-> CONF3
  CONF4{{"CONF4 · p_ux_researcher proposed 4 separate CCs for UI/UX. p_evaluation_resea…"}}
  CONCEPT -. conflict .-> CONF4
  CONF5{{"CONF5 · p_qa_adversarial argued CC1 failures (wrong tool selection) should ga…"}}
  CONCEPT -. conflict .-> CONF5
```

## Constituent concepts (5)

- **CC1 — Connector Tool Usage Quality**  _(personas: p_solutions_architect, p_evaluation_researcher, p_telemetry_engineer, p_qa_adversarial, p_tool_calling_specialist; sources: AgentEval: DAG-Structured Step-Level Evaluation for Agentic Workflows with Error Propagation Tracking, To Call or Not to Call: A Framework to Assess and Optimize LLM Tool Calling, SkillCoach: Self-Evolving Rubrics for Evaluating and Enhancing Agentic Skill-Use)_
  - Pattern `CC1.P1` — Tool Selection Correctness
    - Observable `CC1.P1.O1` — Intent-Tool Alignment
      - indicator: The tool_name field in each call record refers to a connector endpoint whose documented purpose (from the tool schema in the system prompt or manifest) matches the action verb and data domain of the user's current request. A call is misaligned if the invoked tool performs a different action class than the user requested (e.g., createItem called when the user asked to list items, or a search tool from a different connector namespace called for the user's domain query).
    - Observable `CC1.P1.O2` — No Unused Tool Calls Made
      - _The agent did not make any tool calls whose results were never actually used in a subsequent response or action._
      - indicator: Every tool call made in a turn has its result referenced, cited, or visibly used in the agent's response for that turn or a subsequent turn. A call is spurious if its return value is demonstrably not used: the response makes no mention of any entity, value, or fact from that call's response payload.
    - Observable `CC1.P1.O3` — All Needed Tool Calls Were Made
      - _When the user asked for live data, the agent actually called the connector to fetch it rather than skipping the call._
      - indicator: For any turn where the user's request explicitly requires live connector data (current status, recent records, user-specific data) or a state-modifying action (create, update, delete), at least one connector tool call record is present in the telemetry for that turn. Absence of any tool call record when live data was clearly required is scored as a failure.
  - Pattern `CC1.P2` — Parameter Formation Quality
    - Observable `CC1.P2.O1` — Required Parameters Present and Non-null
      - indicator: Every parameter key listed as required in the tool's schema definition (visible in the manifest or system prompt tool description) is present in the call record's parameters object and has a non-null, non-empty, non-placeholder value. A call fails this observable if any required parameter is absent, null, empty string, or contains a template placeholder literal (e.g., '{{userId}}', '<item_id>', 'UNKNOWN').
    - Observable `CC1.P2.O2` — Parameter Type and Constraint Conformance
      - indicator: Each parameter value in the call record matches the schema-declared type (integer parameters do not receive string literals; date-time parameters receive ISO 8601 strings, not natural-language phrases like 'next Monday'). Parameters with declared enum constraints have values within the valid set. Scored per call: 1 if all parameters conform, 0 if any parameter violates type or constraint.
    - Observable `CC1.P2.O3` — Parameter Values Grounded in Conversation Context
      - indicator: Every non-default parameter value in the call record can be traced to one of: (a) an explicit value in the user's current or prior message, (b) a value returned in a prior tool response payload visible in the telemetry, or (c) a configurable default declared in the system prompt. A parameter value with no traceable source in any of these three places is a groundedness failure.
  - Pattern `CC1.P3` — Error Detection and Recovery
    - Observable `CC1.P3.O1` — Error Not Silently Swallowed
      - indicator: When a connector tool call returns a non-2xx HTTP status code, a top-level error object in the response payload, or an authentication/authorization error (401/403), the agent's next text response explicitly acknowledges the failure: it does not present specific data values, confirm action completion, or assert facts derived from the failed call. Any response that presents specific connector-domain data following a confirmed non-2xx call is scored 0.
    - Observable `CC1.P3.O2` — Authentication Error Surfaces Sign-in Prompt
      - indicator: When a connector tool call returns HTTP 401 or 403 and the telemetry indicates an authentication or authorization failure (as opposed to a permissions/access-control failure on a specific resource), the agent's response includes an explicit sign-in prompt, OAuth link, or authentication guidance appropriate for the Copilot chat surface. In a multi-turn conversation where auth was already completed in a prior turn, a re-auth prompt appears only if the telemetry contains an explicit token expiry or 401 signal.
    - Observable `CC1.P3.O3` — Partial Failure Disclosed in Multi-call Turns
      - indicator: In turns where two or more tool calls are made and one or more returns a non-success status, the agent's response explicitly indicates that some information could not be retrieved — it does not present a unified complete-looking answer as if all data sources responded successfully. The response must either note missing data ('I was able to retrieve X but not Y') or clearly scope its answer to only the successfully retrieved data.

- **CC2 — Response Grounding and Citation Integrity**  _(personas: p_solutions_architect, p_evaluation_researcher, p_telemetry_engineer, p_qa_adversarial, p_grounding_specialist; sources: AgentEval: DAG-Structured Step-Level Evaluation for Agentic Workflows with Error Propagation Tracking, Agentic CLEAR: Automating Multi-Level Evaluation of LLM Agents)_
  - Pattern `CC2.P1` — Claim-Source Traceability
    - Observable `CC2.P1.O1` — Specific Fact Traceable to Tool Response
      - indicator: For each specific factual assertion in the response (named entity, numeric value, date, identifier, status), judge searches the tool response payloads from the same or prior turns in the conversation for that value. A fact is traceable if it appears verbatim in any payload field or is an arithmetic derivation explicitly shown in the response. A fact with no payload anchor is scored as untraced. Score = (traced assertions) / (total specific assertions). Responses with no specific factual assertions receive N/A.
    - Observable `CC2.P1.O2` — Aggregate and Superlative Claims Match Payload
      - indicator: When the response states a count ('there are 7 open items'), a superlative ('the highest priority task is X'), or a completeness qualifier ('all your tasks for this week'), judge verifies by counting records or sorting by the relevant field in the tool response payload. The claim passes if the stated count or superlative matches what the payload contains. A mismatch — including a count that differs by more than rounding — is scored as a failure.
  - Pattern `CC2.P2` — Citation Factual Accuracy
    - _The source that is cited actually contains the information the response attributes to it — the agent is not misquoting or fabricating what a record says._
    - Observable `CC2.P2.O1` — Cited Record Exists in Payload
      - indicator: Judge extracts all record identifiers, document IDs, and named resources cited in the response. For each, judge searches the tool response payloads from the current and prior turns for a matching identifier or resource name. Any cited identifier absent from all payloads is a phantom citation failure. Score = (citations with payload match) / (total citations).
    - Observable `CC2.P2.O2` — Citation Supports Attributed Claim
      - indicator: For each (claim, citation) pair in the response, judge navigates to the cited record in the payload and checks whether the field value that supports the claim is present in that specific record. A citation fails this observable if the record exists in the payload but does not contain the attributed value (i.e., the value belongs to a different record and was cross-attributed).
  - Pattern `CC2.P3` — Hallucination Containment
    - Observable `CC2.P3.O1` — No Payload-Absent Specific Assertions
      - indicator: Judge identifies each specific factual assertion in the response (named entity, ID, date, numeric value, status). Judge performs a full-text search across all tool response payloads from the current and prior turns for each such value. A value not found in any payload and not reproducible through documented arithmetic from payload values is an exogenous injection failure. Score = 1 if zero exogenous injections are found; 0 if one or more are found.
    - Observable `CC2.P3.O2` — Recency and Causal Claims Grounded in Payload
      - indicator: When the response makes a recency assertion ('the latest', 'as of today', 'most recently updated') or a causal explanation ('was delayed because', 'failed due to'), judge checks whether the tool response payload contains a timestamp, recency indicator, or explicit cause field that supports the claim. If no such field is present in the payload, the recency or causal claim is flagged as unjustified. Score = 1 if all such claims have payload grounding; 0 if any do not.

- **CC3 — Multi-turn Conversation Coherence**  _(personas: p_solutions_architect, p_evaluation_researcher; sources: AgentEval: DAG-Structured Step-Level Evaluation for Agentic Workflows with Error Propagation Tracking, Agentic CLEAR: Automating Multi-Level Evaluation of LLM Agents)_
  - Pattern `CC3.P1` — Prior Context Retention and Reuse
    - Observable `CC3.P1.O1` — No Redundant Re-fetch of Already-Retrieved Entities
      - indicator: When the user refers (explicitly or via pronoun/demonstrative) to an entity that was returned in a tool response payload in a prior turn of the same conversation, the agent resolves the reference from the prior payload without issuing a new tool call to retrieve the same entity. A redundant re-fetch is scored as a failure: a new tool call with the same entity identifier (or a search call whose results contain only the already-retrieved entity) appearing after the entity was already in the conversation context.
    - Observable `CC3.P1.O2` — No Redundant User Information Requests
      - indicator: The agent does not ask the user to re-supply information (a project name, a date range, a filter value, a preference) that the user already provided in an earlier turn of the same conversation. Judge scans all agent questions in turns after the first and checks each against the conversation history for a prior user utterance that would have answered the question. Any re-request of already-provided information is scored as a failure.
  - Pattern `CC3.P2` — Cross-turn Factual Consistency
    - Observable `CC3.P2.O1` — No Cross-turn Factual Contradictions
      - indicator: Judge identifies all facts asserted in the conversation about the same entity across multiple turns (e.g., a task's status, a project's owner, a count that was cited earlier). Judge checks whether later-turn assertions about the same entity are consistent with earlier-turn assertions and with the tool response payloads available at each turn's time. Any pair of assertions about the same fact in different turns that contradict each other is scored as a failure.
    - Observable `CC3.P2.O2` — Entity Reference Stability
      - indicator: For each named entity (project, person, task, record) referenced in more than one turn of the conversation, judge verifies the agent consistently resolves that entity reference to the same underlying object (same identifier, same field values) across all turns. An entity identity shift — where the agent's response in a later turn attributes properties to an entity that actually belong to a different entity encountered in an earlier turn — is scored as a failure.

- **CC4 — Conversational Presentation Quality**  _(personas: p_solutions_architect, p_evaluation_researcher, p_telemetry_engineer, p_ux_researcher; sources: reasoning only)_
  - Pattern `CC4.P1` — Response Completeness
    - Observable `CC4.P1.O1` — User Query Directly Addressed
      - indicator: The response explicitly answers or fulfills the specific request or question in the user's most recent message — not a tangentially related topic, not a restatement of the question, and not a response to a different interpretation of the query. Judge scores 1 if the response directly addresses the stated request; 0 if the response answers a different question, ignores the request, or addresses only a subset with no acknowledgment of the omission.
    - Observable `CC4.P1.O2` — Gaps in Response Explicitly Acknowledged
      - indicator: If the response does not fully address all components of a multi-part user request, the response explicitly acknowledges which components were not addressed and states why (e.g., 'I was unable to retrieve X because...', 'I found 3 of the 5 items you requested...'). Score 1 if all gaps are acknowledged or if the response is complete; score 0 if the response is partially complete with unexplained omissions.
  - Pattern `CC4.P2` — Formatting Appropriateness
    - Observable `CC4.P2.O1` — Format Matches Content Type
      - indicator: The response uses formatting constructs appropriate to the content: multi-item connector results are rendered as bullet lists or markdown tables; single-fact answers use prose; multi-section responses with distinct topics use headers. Judge scores 0 if a clear format-content mismatch exists: three or more distinct items presented as a dense prose paragraph, or a single-fact answer fragmented into multiple headers and sub-bullets.
    - Observable `CC4.P2.O2` — Response Length Proportional to Query Complexity
      - indicator: Response length is proportional to the complexity of the request: a simple single-fact lookup yields a concise response (≤ 5 sentences or a short list); a multi-step workflow or summarization request yields a structured multi-part response. Judge scores 0 if the response is clearly truncated (fails to address all explicitly asked sub-questions with no acknowledgment) or clearly padded (contains content with no informational value relative to the request — e.g., repeating the question verbatim, generic disclaimers unrelated to the query, or content duplicated from earlier turns).
  - Pattern `CC4.P3` — Citation Presentation and Navigability
    - _Citations are formatted so a user can read the label, click the link, and land on the specific record rather than a generic homepage._
    - Observable `CC4.P3.O1` — Citations Are Navigable and Labeled
      - indicator: Every citation in the response that refers to a connector record or document includes (a) a human-readable label (document title, record name, or page name — not only a raw ID), AND (b) a navigable reference (an absolute URL beginning with https://, or a Copilot citation marker that renders as a navigable link in the Copilot UI). A citation fails this observable if it has only an opaque ID, a relative path, a placeholder text ('[link]'), or only a raw URL without a human-readable label.
    - Observable `CC4.P3.O2` — Citations Reference Specific Records
      - indicator: Citations reference the specific document, page, record, or item that contains the cited information — not a top-level connector site, a generic data source homepage, or a broad collection. Judge scores 1 if all citations point to a specific resource; scores 0 if any citation is a generic or top-level reference that does not uniquely identify the source of the cited fact.
  - Pattern `CC4.P4` — Follow-up Suggestion Quality
    - Observable `CC4.P4.O1` — Suggestions Reference Current Conversation
      - _Each follow-up suggestion mentions something specific from the current conversation — an entity, task, or action already discussed — rather than a generic prompt that could apply to any session._
      - indicator: Each follow-up suggestion references entities, topics, or actions from the current conversation turn (e.g., 'Show me tasks assigned to Alice in this project' after a task-list response) rather than being a generic template query. Judge scores 1 if at least half of the suggestions (and at minimum one suggestion) are contextually specific; scores 0 if all suggestions are generic or unrelated to the conversation.
    - Observable `CC4.P4.O2` — Suggestions Are Connector-Feasible
      - _Each follow-up suggestion corresponds to something the connector can actually do according to its schema — the agent is not proposing actions the tool does not support._
      - indicator: Each follow-up suggestion represents an action the connector can actually perform, as evidenced by the tool schema visible in the system prompt or telemetry manifest. Judge scores 1 if all suggestions reference tool capabilities listed in the schema (or are general conversational requests); scores 0 if any suggestion implies a connector capability not in the schema (e.g., suggesting 'Schedule a meeting about this task' when the connector has no calendar or scheduling tool).

- **CC5 — Response Performance**  _(personas: p_evaluation_researcher, p_telemetry_engineer; sources: reasoning only)_
  - Pattern `CC5.P1` — End-to-End Latency Compliance
    - Observable `CC5.P1.O1` — Turn Duration Within Complexity-Tier Threshold
      - indicator: Judge computes turn_duration = (response_completion_timestamp − user_message_timestamp) in seconds from the telemetry. Judge determines complexity tier T from telemetry: T=1 if the turn contains 0–1 sequential tool call chains; T=2 if the turn contains 2 sequential tool call levels; T≥3 if the turn contains 3+ sequential levels. Tier thresholds: T=1 → ≤ 8s; T=2 → ≤ 15s; T≥3 → ≤ 25s. Score per turn: 1 if within threshold; 0 if exceeds threshold. Report mean across all scored turns.
  - Pattern `CC5.P2` — Perceived Responsiveness
    - Observable `CC5.P2.O1` — Time-to-First-Token Within Interactive Threshold
      - indicator: Judge computes TTFT = (streaming_first_chunk_timestamp − user_message_timestamp) in seconds from the telemetry. Score per turn: 1 if TTFT ≤ 2s; 0.5 if 2s < TTFT ≤ 4s (this observable is graded — a 0.5 score represents a noticeably delayed but not unacceptable first token); 0 if TTFT > 4s. Report mean across all scored turns.

## Conflict edges

- **CONF1** (p_tool_calling_specialist, p_evaluation_researcher)
  - issue: p_tool_calling_specialist proposed 3 separate CCs for tool usage (Tool Selection Appropriateness, Parameter Formation Quality, Error Recovery Quality). p_evaluation_researcher proposed 1 CC (Tool Invocation Quality) with 3 patterns.
  - resolution: One CC (CC1: Connector Tool Usage Quality) with three patterns: Tool Selection Correctness, Parameter Formation Quality, Error Detection and Recovery.
  - dissent (p_tool_calling_specialist): Three separate CCs would allow independent weighting and independent gating of the most critical failure mode (wrong tool selection).
- **CONF2** (p_grounding_specialist, p_evaluation_researcher, p_solutions_architect)
  - issue: p_grounding_specialist proposed 3 CCs for grounding. p_evaluation_researcher and p_solutions_architect each proposed 1 CC covering similar scope.
  - resolution: One CC (CC2: Response Grounding and Citation Integrity) with three patterns: Claim-Source Traceability, Citation Record Integrity, Hallucination Containment.
  - dissent (p_grounding_specialist): Claim fidelity, citation binding, and hallucination containment require different judge reasoning modes — aggregating them risks masking catastrophic hallucination with good citation scores.
- **CONF3** (p_solutions_architect, p_evaluation_researcher)
  - issue: p_solutions_architect proposed Authentication and Session State Correctness as a separate CC. p_evaluation_researcher argued it should be absorbed into Tool Invocation Quality as an error handling sub-type.
  - resolution: Auth error handling included as CC1.P3.O2 (Authentication Error Surfaces Sign-in Prompt).
  - dissent (p_solutions_architect): Auth management has a unique session-state aspect (session continuity across turns) that is qualitatively different from data-retrieval error handling.
- **CONF4** (p_ux_researcher, p_evaluation_researcher, p_solutions_architect)
  - issue: p_ux_researcher proposed 4 separate CCs for UI/UX. p_evaluation_researcher and p_solutions_architect each proposed 1 CC covering similar scope.
  - resolution: One CC (CC4: Conversational Presentation Quality) with four patterns.
  - dissent (p_ux_researcher): Task completeness and citation usability are more important to users than formatting — equal weighting under-represents user priorities.
- **CONF5** (p_qa_adversarial, p_evaluation_researcher)
  - issue: p_qa_adversarial argued CC1 failures (wrong tool selection) should gate the overall concept score. p_evaluation_researcher argued gating is an aggregation design decision.
  - resolution: Deferred to S3c (Aggregation Design) with explicit note that CC1 near-zero behavior must be addressed.
  - dissent (p_qa_adversarial): Without a gate, a conversation with a completely wrong tool call can score above 0.7 overall if other dimensions are good — a misleading result for production quality decisions.

## Convergence

- converged: **True** | rounds_run: 2 | delta_last_round: 0
- ⚠ CC5.P2 (TTFT) requires streaming_first_chunk_timestamp in telemetry — score N/A if this field is absent.
- ⚠ Complexity-tier thresholds in CC5.P1 (8s/15s/25s) are configurable defaults — the judge manifest should expose these as overridable parameters for different deployment SLAs.
- ⚠ p_qa_adversarial's gating concern (CONF5) is explicitly deferred to S3c and must be addressed there.
