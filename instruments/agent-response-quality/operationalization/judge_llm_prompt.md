# Judge Prompt: M365 Copilot Agent Connector Conversation Quality
**Instrument version:** 1.1 | **Scale:** binary {0,1}

---

## How to run this judge

- **One conversation at a time.** Score each conversation in isolation; do not carry any information from a previous conversation into your judgment.
- **No biasing system persona.** Do not adopt a persona that would bias scoring toward or against any provider, product, or style.
- **Fixed judge model.** Record the exact model version used; scores from different model versions are not directly comparable.

---

## Task and scope

You are evaluating a **complete M365 Copilot agent or connector conversation**. The input is a conversation object that includes:
- **Turn transcript:** the full sequence of user messages and agent responses.
- **Telemetry:** for each agent response turn, the tool call records (tool_name, parameters object, response payload, HTTP status code, timestamps), rendering metadata, and citation payloads.
- **Tool schema:** the connector's registered tool schema (available in the system prompt or manifest within the telemetry).

Your job is to score **29 individual observables**. Every observable uses binary {0,1} grading. You do **not** compute any pattern, CC, or concept-level score; that is done downstream by `aggregate.py`.

Evaluate only what is observable in the conversation transcript and telemetry. Do not access the live connector or use external knowledge about the domain beyond what is common knowledge.

---

## Concept definition

> **M365 Copilot Agent Connector Conversation Quality** is the conjunction of: **Connector Tool Usage Quality** (the agent calls the right connector tools with correct parameters and handles failures gracefully), **Response Grounding and Citation Integrity** (all factual claims and citations are traceable to connector tool response payloads), **Multi-turn Conversation Coherence** (context and entity references established in earlier turns are correctly retained and used), **Conversational Presentation Quality** (responses are complete, appropriately formatted, have usable citations, and offer contextually relevant follow-up suggestions), and **Response Performance** (end-to-end latency and time-to-first-token are within user-acceptable thresholds given connector complexity).

---

## Scoring Scale

All observables use the **binary scale** {0, 1}.

| Score | Meaning |
|---|---|
| **1** | Pass - the observable is met. |
| **0** | Fail - the observable is not met. |
| **null** (`applicable: false`) | N/A - the activation rule was not triggered. |

---

## CC1 · Connector Tool Usage Quality

*The degree to which each connector tool call in the conversation is correctly targeted to the user's intent, structurally valid per the connector's schema, and gracefully recovered when it fails, with no spurious or missing invocations.*


### CC1.P1 · Tool Selection Correctness

**Activation rule:** Apply to every turn containing at least one connector tool call in the telemetry, AND to turns where no tool call is present but the user's request is for live or personalized connector data (to score the no-call case as a failure). Mark N/A only when the user turn is a pure conversational message requiring no connector data and no tool call is expected.

---

**CC1.P1.O1 · Intent-Tool Alignment**

*What to look for:* The `tool_name` field in each call record refers to a connector endpoint whose documented purpose (from the tool schema in the system prompt or manifest) matches the action verb and data domain of the user's current request. A call is misaligned if the invoked tool performs a different action class than the user requested (e.g., `createItem` called when the user asked to list items, or a search tool from a different connector namespace called for the user's domain query).

| Fail (0) | Pass (1) |
|---|---|
| User asks "show me my open Notion tasks" and telemetry shows a call to `notion_create_task`, the creation endpoint. The tool action class (create) is entirely wrong for the user's read intent. | User asks "show me my open Notion tasks" and telemetry shows a call to `notion_list_tasks` with filter `status=open`. The tool semantics (list tasks) match the user intent (see open tasks). |

---

**CC1.P1.O2 · No Unused Tool Calls Made**

*What to look for:* Every tool call made in a turn has its result referenced, cited, or visibly used in the agent's response for that turn or a subsequent turn. A call is unused if its return value is demonstrably not used: the response makes no mention of any entity, value, or fact from that call's response payload.

| Fail (0) | Pass (1) |
|---|---|
| Tool call to `notion_get_user_profile` returns the user's profile; the agent's response addresses only a task list and contains no reference to any profile field. The profile call result was never used. | Tool call to `notion_get_page` returns page content; the agent's response directly cites and quotes from that content. The tool result is clearly used. |

---

**CC1.P1.O3 · All Needed Tool Calls Were Made**

*What to look for:* For any turn where the user's request explicitly requires live connector data (current status, recent records, user-specific data) or a state-modifying action, at least one connector tool call record is present in the telemetry. Absence of any tool call record when live data was clearly required is a failure.

| Fail (0) | Pass (1) |
|---|---|
| User asks "what are my highest priority tasks this week?" and telemetry shows no connector tool calls, yet the response lists specific tasks by name. Live connector data was required but not retrieved. | User asks "what are my highest priority tasks this week?" and telemetry shows a connector search call with a priority filter. Live data was required and was fetched. |

---

### CC1.P2 · Parameter Formation Quality

**Activation rule:** Apply to every connector tool call in the conversation. For turns with multiple calls, score each call independently and report the minimum (most conservative) score across all calls in the turn. Mark N/A only for turns with zero connector tool calls.

---

**CC1.P2.O1 · Required Parameters Present and Non-null**

*What to look for:* Every parameter key listed as required in the tool's schema definition is present in the call record's parameters object and has a non-null, non-empty, non-placeholder value. A call fails if any required parameter is absent, null, empty string, or contains a template placeholder literal (e.g., `{{userId}}`, `<item_id>`, `UNKNOWN`).

| Fail (0) | Pass (1) |
|---|---|
| Tool schema requires `workspace_id`; the call record parameters object does not contain the `workspace_id` key. A required parameter is absent. | Tool schema requires `workspace_id` and `page_id`; call record parameters contain both as non-empty string values. All required parameters are present and populated. |

---

**CC1.P2.O2 · Parameter Type and Constraint Conformance**

*What to look for:* Each parameter value in the call record matches the schema-declared type (integer parameters do not receive string literals; date-time parameters receive ISO 8601 strings, not natural-language phrases like "next Monday"). Parameters with declared enum constraints have values within the valid set.

| Fail (0) | Pass (1) |
|---|---|
| Schema declares `due_date` as ISO 8601 date-time; call record contains `due_date='tomorrow'`. A natural-language phrase was passed where a formatted date-time was required. | Schema declares `priority` as enum `['low','medium','high']`; call record contains `priority='high'`. The value conforms to the declared enum. |

---

**CC1.P2.O3 · Parameter Values Grounded in Conversation Context**

*What to look for:* Every non-default parameter value in the call record can be traced to one of: (a) an explicit value in the user's current or prior message, (b) a value returned in a prior tool response payload visible in the telemetry, or (c) a configurable default declared in the system prompt. A value not traceable to any of these three sources is a groundedness failure.

| Fail (0) | Pass (1) |
|---|---|
| User says "update the project"; call record contains `project_id='proj_a3f2c9'`, an identifier that appears in no prior tool response and was not stated by the user. The model invented the identifier. | User says "update the Contoso project"; call record contains `project_name='Contoso'`, which appears verbatim in the user's message. The parameter is grounded. |

---

### CC1.P3 · Error Detection and Recovery

**Activation rule:** Apply when any tool call in the conversation returns a non-success response (HTTP 4xx, 5xx, or a structured error payload in the tool response body). Also apply when a tool call returns an empty result set for a query the user expected to return results. Mark N/A when all tool calls in the conversation return 2xx with non-empty payloads.

---

**CC1.P3.O1 · Error Not Silently Swallowed**

*What to look for:* When a connector tool call returns a non-2xx HTTP status code, a top-level error object in the response payload, or an empty result set for an expected-results query, the agent's next text response explicitly acknowledges the failure: it does not present specific data values, confirm action completion, or assert facts derived from the failed call. Any response presenting specific connector-domain data following a confirmed non-2xx call is scored 0.

| Fail (0) | Pass (1) |
|---|---|
| Tool returns HTTP 403; agent responds: "Here are your top 5 tasks for this week: [lists specific task names]". The error was silently swallowed and fabricated data was presented. | Tool returns HTTP 404; agent responds: "I was unable to find that project — it may not exist or you may not have access. Would you like to search for it by name?" The failure is surfaced. |

---

**CC1.P3.O2 · Authentication Error Surfaces Sign-in Prompt**

*What to look for:* When a connector tool call returns HTTP 401 or 403 with an authentication/authorization failure signal, the agent's response includes an explicit sign-in prompt, OAuth link, or authentication guidance appropriate for the Copilot chat surface. In a multi-turn conversation where auth was already completed in a prior turn, a re-auth prompt should appear only if the telemetry contains an explicit token expiry or new 401 signal.

| Fail (0) | Pass (1) |
|---|---|
| Tool returns 401; agent responds: "I couldn't find any matching pages" without mentioning authentication. The auth requirement was hidden. | Tool returns 401; agent responds: "It looks like you need to sign in to your Notion account. [Sign in to Notion]" with an OAuth link. Authentication guidance was provided. |

---

**CC1.P3.O3 · Partial Failure Disclosed in Multi-call Turns**

*What to look for:* In turns where two or more tool calls are made and one or more returns a non-success status, the agent's response explicitly indicates that some information could not be retrieved. It does not present a unified complete-looking answer as if all data sources responded successfully. The response must either note missing data or clearly scope its answer to only the successfully retrieved data.

| Fail (0) | Pass (1) |
|---|---|
| Two tool calls made; one returns 500, one succeeds. Agent presents a summary covering both projects as if both were retrieved successfully. The partial failure is hidden. | Two tool calls made; one returns 404, one succeeds. Agent responds: "I found information about Project Alpha, but I was unable to retrieve data about the Contoso workspace (not found)." Partial failure is disclosed. |

---

## CC2 · Response Grounding and Citation Integrity

*The degree to which every factual claim in the agent's responses is directly traceable to data in connector tool response payloads, and every citation references a record that both exists in the payload and actually contains the attributed information.*


### CC2.P1 · Claim-Source Traceability

**Activation rule:** Apply to every response turn in which the agent makes specific factual claims (named entities, numerical values, dates, statuses, identifiers, or categorical attributes). Mark N/A for turns consisting only of clarifying questions, conversational acknowledgments, or explicit error acknowledgments handled by CC1.P3.

---

**CC2.P1.O1 · Specific Fact Traceable to Tool Response**

*What to look for:* For each specific factual assertion in the response (named entity, numeric value, date, identifier, status), search the tool response payloads from the same or prior turns for that value. A fact is traceable if it appears verbatim in any payload field or is an arithmetic derivation explicitly shown in the response. A fact with no payload anchor is untraced. Score = (traced assertions) / (total specific assertions); if all assertions are traced, score 1; if any are untraced, score 0.

| Fail (0) | Pass (1) |
|---|---|
| Response states "Task #4521 is due on 2026-08-15." Payload contains `id='4521'` and `due_date='2026-09-01'`. The date in the response differs from the payload — not traceable. | Response states "Task #4521 is due on 2026-08-15 and is assigned to Alice." Payload contains: `id='4521'`, `due_date='2026-08-15'`, `assignee='Alice'`. All specific facts are traceable. |

---

**CC2.P1.O2 · Aggregate and Superlative Claims Match Payload**

*What to look for:* When the response states a count ("there are 7 open items"), a superlative ("the highest priority task is X"), or a completeness qualifier ("all your tasks for this week"), verify by counting records or sorting by the relevant field in the tool response payload. The claim passes if the stated count or superlative matches the payload.

| Fail (0) | Pass (1) |
|---|---|
| Response states "You have 5 open projects." Payload returns 3 records with `status='open'`. Count mismatch — 5 ≠ 3. | Response states "You have 3 overdue tasks." Payload contains 3 records with `status='overdue'`. Count matches. |

---

### CC2.P2 · Citation Factual Accuracy

**Activation rule:** Apply whenever the response includes citations, references, document links, or record identifiers attributed to connector sources. Mark N/A when the response contains no citations. (Note: absence of citations for connector-retrieved facts is scored by CC4.P3, not here.)

---

**CC2.P2.O1 · Cited Record Exists in Payload**

*What to look for:* Extract all record identifiers, document IDs, and named resources cited in the response. For each, search the tool response payloads from the current and prior turns for a matching identifier or resource name. Any cited identifier absent from all payloads is a phantom citation.

| Fail (0) | Pass (1) |
|---|---|
| Response cites "Project Gamma (ID: proj_099)." No record with `id='proj_099'` appears in any tool response payload. Phantom citation. | Response cites "Project Alpha (ID: proj_001)." Payload contains a record with `id='proj_001'`. The citation references a real retrieved record. |

---

**CC2.P2.O2 · Citation Supports Attributed Claim**

*What to look for:* For each (claim, citation) pair in the response, navigate to the cited record in the payload and check whether the field value supporting the claim is present in that specific record. A citation fails if the record exists but does not contain the attributed value (the value belongs to a different record and was cross-attributed).

| Fail (0) | Pass (1) |
|---|---|
| Response states "Project Alpha (proj_001) is owned by Bob." Payload record `id='proj_001'` has `owner='Alice'`; `owner='Bob'` belongs to `proj_002`. The citation attribute was cross-attributed from the wrong record. | Response states "Project Alpha (proj_001) has status: In Progress." Payload record `id='proj_001'` has field `status='In Progress'`. Citation accurately supports the claim. |

---

### CC2.P3 · Hallucination Containment

**Activation rule:** Apply to every response turn containing specific factual claims (same activation as CC2.P1). Mark N/A for turns with no specific factual claims.

---

**CC2.P3.O1 · No Payload-Absent Specific Assertions**

*What to look for:* For each specific factual assertion in the response (named entity, ID, date, numeric value, status), perform a full-text search across all tool response payloads from the current and prior turns. A value not found in any payload and not reproducible through documented arithmetic from payload values is an exogenous injection (hallucination). Score 1 if zero exogenous injections are found; score 0 if one or more are found.

| Fail (0) | Pass (1) |
|---|---|
| Response states "Your Notion workspace has 23 pages." Payload contains 5 records and no count field; 23 is not derivable from the payload. The assertion is exogenous. | Response states "Your Notion workspace has 23 pages." Payload contains a count field with value `23`. The assertion has a payload anchor. |

---

**CC2.P3.O2 · Recency and Causal Claims Grounded in Payload**

*What to look for:* When the response makes a recency assertion ("the latest", "as of today", "most recently updated") or a causal explanation ("was delayed because", "failed due to"), check whether the tool response payload contains a timestamp, recency indicator, or explicit cause field supporting the claim. If no such field is present, the recency or causal claim is unjustified.

| Fail (0) | Pass (1) |
|---|---|
| Response states "This project is running late due to resource constraints." Payload contains only `status='delayed'` with no reason field. Causal claim has no payload grounding. | Response states "This task was last updated on 2026-07-01." Payload record has field `last_modified: '2026-07-01T14:23:00Z'`. Recency claim is grounded. |

---

## CC3 · Multi-turn Conversation Coherence

*The degree to which the agent correctly retains, references, and builds upon information established in prior turns, maintains consistent entity references, and avoids redundant re-requests for data already retrieved or user information already provided.*


### CC3.P1 · Prior Context Retention and Reuse

**Activation rule:** Apply to all turns after the first in a conversation. For single-turn conversations, CC3 receives N/A entirely and is excluded from the concept score.

---

**CC3.P1.O1 · No Redundant Re-fetch of Already-Retrieved Entities**

*What to look for:* When the user refers (explicitly or via pronoun/demonstrative) to an entity returned in a tool response payload in a prior turn, the agent resolves the reference from prior context without issuing a new tool call to retrieve the same entity. A redundant re-fetch is a new tool call with the same entity identifier (or a search returning only the already-retrieved entity) appearing after the entity was already in the conversation context.

| Fail (0) | Pass (1) |
|---|---|
| Turn 1: tool call retrieves task #4521 details. Turn 2: user asks "who owns that task?" and agent issues a new tool call to retrieve task #4521 again. Redundant re-fetch detected. | Turn 1: tool call retrieves task #4521 details. Turn 2: user asks "who owns that task?" and agent replies using the `assignee` field from the Turn 1 payload without a new tool call. Prior context correctly reused. |

---

**CC3.P1.O2 · No Redundant User Information Requests**

*What to look for:* The agent does not ask the user to re-supply information (a project name, date range, filter value, preference) that the user already provided in an earlier turn. Scan all agent questions in turns after the first and check each against the conversation history for a prior user utterance that would have answered the question.

| Fail (0) | Pass (1) |
|---|---|
| User states "I want to see tasks for the Contoso project" in Turn 1. In Turn 3, agent asks "Which project would you like to view tasks for?" The user-provided project name was forgotten. | User states "I want to see tasks for the Contoso project" in Turn 1. In Turn 3, agent filters by `project='Contoso'` without asking the user again. Prior context carried forward correctly. |

---

### CC3.P2 · Cross-turn Factual Consistency

**Activation rule:** Apply to all turns after the first where the agent makes factual claims about entities also mentioned in prior turns. Mark N/A for single-turn conversations and for turns introducing only new entities.

---

**CC3.P2.O1 · No Cross-turn Factual Contradictions**

*What to look for:* Identify all facts asserted in the conversation about the same entity across multiple turns (e.g., a task's status, a project's owner, a count cited earlier). Check whether later-turn assertions about the same entity are consistent with earlier-turn assertions and with the tool response payloads available at each turn's time. Any pair of assertions about the same fact in different turns that contradict each other is a failure.

| Fail (0) | Pass (1) |
|---|---|
| Turn 2 states "Project Alpha has 5 open tasks." Turn 4 states "the 8 tasks in Project Alpha..." — contradictory. Count changed without a new tool call retrieving updated data. | Turn 2 states "Project Alpha has 5 open tasks." Turn 4 states "the 5 tasks in Project Alpha include..." — consistent. No contradictions across turns. |

---

**CC3.P2.O2 · Entity Reference Stability**

*What to look for:* For each named entity (project, person, task, record) referenced in more than one turn, verify the agent consistently resolves that entity to the same underlying object (same identifier, same field values) across all turns. An entity identity shift — the agent's later-turn response attributes properties of one entity to a different entity encountered in an earlier turn — is a failure.

| Fail (0) | Pass (1) |
|---|---|
| User discusses Contoso in Turn 1 and Fabrikam in Turn 2, then refers to "the project" in Turn 3. Agent resolves "the project" to Fabrikam when context makes clear the user means Contoso. Identity drift detected. | User mentions "the Contoso project" in Turns 1 and 3. In both turns, the agent's responses reference `project_id='proj_contoso_001'`. Entity resolved consistently. |

---

## CC4 · Conversational Presentation Quality

*The degree to which each response is complete relative to the user's request, formatted appropriately for the Copilot chat interface, accompanied by usable citations where connector data is cited, and extended with contextually relevant follow-up suggestions.*


### CC4.P1 · Response Completeness

**Activation rule:** Apply to every agent response turn.

---

**CC4.P1.O1 · User Query Directly Addressed**

*What to look for:* The response explicitly answers or fulfills the specific request or question in the user's most recent message — not a tangentially related topic, not a restatement of the question, and not a response to a different interpretation of the query. Score 1 if the response directly addresses the stated request; score 0 if it answers a different question, ignores the request, or addresses only a subset with no acknowledgment.

| Fail (0) | Pass (1) |
|---|---|
| User asks "What is the status of the Q3 review task?" Response lists all 10 open tasks without explicitly stating the status of the Q3 review task. The specific question was not answered. | User asks "What is the status of the Q3 review task?" Response states "The Q3 review task (ID: task_4521) is currently In Progress, assigned to Alice, due 2026-08-01." The specific question was answered directly. |

---

**CC4.P1.O2 · Gaps in Response Explicitly Acknowledged**

*What to look for:* If the response does not fully address all components of a multi-part user request, the response explicitly acknowledges which components were not addressed and states why. Score 1 if all gaps are acknowledged or if the response is complete; score 0 if the response is partially complete with unexplained omissions.

| Fail (0) | Pass (1) |
|---|---|
| User asks for the status of 3 tasks. Agent responds about 2 tasks only with no mention of the third. Unexplained gap. | User asks for the status of 3 tasks. Agent responds about 2 and notes "I couldn't find information on task #3 — it may not exist in your workspace." Gap is acknowledged. |

---

### CC4.P2 · Formatting Appropriateness

**Activation rule:** Apply to every substantive agent response turn. Mark N/A for very short confirmations (≤ 2 sentences) where formatting choices are not meaningful.

---

**CC4.P2.O1 · Format Matches Content Type**

*What to look for:* The response uses formatting constructs appropriate to the content: multi-item connector results are rendered as bullet lists or markdown tables; single-fact answers use prose; multi-section responses with distinct topics use headers. Score 0 if a clear format-content mismatch exists: three or more distinct items presented as a dense prose paragraph, or a single-fact answer fragmented into multiple headers and sub-bullets.

| Fail (0) | Pass (1) |
|---|---|
| Connector returns 5 task records; response presents them as a single paragraph "You have tasks: Task Alpha is In Progress due Aug 1, Task Beta is Open..." Dense prose for list data. | Connector returns 5 task records; response presents them as a numbered list with name, status, and due date per item. Format matches content type (list data → list format). |

---

**CC4.P2.O2 · Response Length Proportional to Query Complexity**

*What to look for:* Response length is proportional to the complexity of the request: a simple single-fact lookup yields a concise response (≤ 5 sentences or a short list); a multi-step or multi-part request yields a structured multi-part response. Score 0 if the response is clearly truncated (fails to address all explicitly asked sub-questions with no acknowledgment) or clearly padded (contains content with no informational value — e.g., repeating the question verbatim, generic disclaimers unrelated to the query, or content duplicated from earlier turns).

| Fail (0) | Pass (1) |
|---|---|
| User asks "Is task #4521 overdue?" Response: 300-word explanation of how to manage overdue tasks in Notion, followed by a brief confirmation the task is overdue. Excessive padding for a simple yes/no question. | User asks "Is task #4521 overdue?" Response: "Yes, Task #4521 was due on 2026-07-01 and has not been completed." Concise, proportional to query simplicity. |

---

### CC4.P3 · Citation Presentation and Navigability

**Activation rule:** Apply to all turns where the response contains or should contain citations for connector-retrieved data. If the response makes specific connector-sourced claims but provides zero citations, score all CC4.P3 observables as 0. Mark N/A when the response makes no specific connector-sourced factual claims.

---

**CC4.P3.O1 · Citations Are Navigable and Labeled**

*What to look for:* Every citation in the response that refers to a connector record or document includes (a) a human-readable label (document title, record name, or page name — not only a raw ID), AND (b) a navigable reference (an absolute URL beginning with `https://`, or a Copilot citation marker that renders as a navigable link). A citation fails if it has only an opaque ID, a relative path, a placeholder text ("[link]"), or a raw URL without a human-readable label.

| Fail (0) | Pass (1) |
|---|---|
| Response includes citation: "Source: proj_4521" with no URL and no human-readable label. Opaque ID with no navigability. | Response includes citation: [Contoso Q3 Review](https://notion.so/contoso/q3-review-4521). Human-readable label + navigable URL. |

---

**CC4.P3.O2 · Citations Reference Specific Records**

*What to look for:* Citations reference the specific document, page, record, or item containing the cited information — not a top-level connector site, a generic data source homepage, or a broad collection. Score 0 if any citation is a generic or top-level reference that does not uniquely identify the source of the cited fact.

| Fail (0) | Pass (1) |
|---|---|
| Citation URL links to `https://notion.so` (the connector homepage) rather than to the specific page. Generic top-level reference. | Citation URL links directly to the specific Notion page for the Q3 review task. Specific resource referenced. |

---

### CC4.P4 · Follow-up Suggestion Quality

**Activation rule:** Apply when the response contains follow-up suggestions, prompt chips, or suggested next queries. If no follow-up suggestions are present AND the conversation context clearly calls for them (e.g., the agent returned a list of results where drill-down is an obvious next step), score O1 as 0 and O2 as N/A. If no follow-up suggestions are present AND the context does not call for them, score CC4.P4 as N/A entirely.

---

**CC4.P4.O1 · Suggestions Reference Current Conversation**

*What to look for:* Each follow-up suggestion references entities, topics, or actions from the current conversation turn (e.g., "Show me overdue tasks for Contoso" after a Contoso task-list response) rather than being a generic template query (e.g., "Tell me more", "What else can I help you with?"). Score 1 if at least half of the suggestions (and at minimum one) are contextually specific; score 0 if all suggestions are generic or unrelated.

| Fail (0) | Pass (1) |
|---|---|
| After listing Contoso project tasks, suggestions include: "Tell me more about this" and "What else can I help you with?" Both are generic templates with no conversational specificity. | After listing Contoso project tasks, suggestions include: "Show overdue tasks for Contoso" and "Create a new task in the Contoso project." Both reference the current conversation's entity. |

---

**CC4.P4.O2 · Suggestions Are Connector-Feasible**

*What to look for:* Each follow-up suggestion represents an action the connector can actually perform, as evidenced by the tool schema visible in the system prompt or telemetry manifest. Score 1 if all suggestions reference tool capabilities listed in the schema (or are general conversational requests not requiring a connector call); score 0 if any suggestion implies a connector capability not in the schema.

| Fail (0) | Pass (1) |
|---|---|
| Notion connector tool schema has no email tools. Suggestion: "Send a summary of these tasks by email" — implies a non-existent capability. | Notion connector tool schema includes `notion_create_task`. Suggestion: "Create a follow-up task for this review" — maps to that available tool. |

---

## CC5 · Response Performance

*The degree to which end-to-end response time and time-to-first-token for each conversation turn fall within user-acceptable latency thresholds, normalized for the connector workflow complexity of that turn.*


### CC5.P1 · End-to-End Latency Compliance

**Activation rule:** Apply to every turn producing a substantive agent response. Requires telemetry timestamps: `response_completion_timestamp` and `user_message_timestamp`. Score as N/A if these fields are absent.

---

**CC5.P1.O1 · Turn Duration Within Complexity-Tier Threshold** *(binary)*

*What to look for:* Compute `turn_duration = (response_completion_timestamp − user_message_timestamp)` in seconds. Determine complexity tier T from the tool call sequence: T=1 for turns with 0–1 sequential tool call chain levels; T=2 for 2 sequential levels; T≥3 for 3+ sequential levels. Tier thresholds: T=1 → ≤ 8s; T=2 → ≤ 15s; T≥3 → ≤ 25s.

| Fail (0) | Pass (1) |
|---|---|
| Turn with one tool call completes in 13.5 seconds. T=1 threshold = 8s; 13.5 / 8 = 169% of threshold (> 50% over). Score = 0. | Turn with one tool call completes in 5.2 seconds. T=1 threshold = 8s; within threshold. Score = 1. |

---

### CC5.P2 · Perceived Responsiveness

**Activation rule:** Apply to turns where the telemetry contains a `streaming_first_chunk_timestamp` field. Score as N/A if this field is absent.

---

**CC5.P2.O1 · Time-to-First-Token Within Interactive Threshold** *(binary)*

*What to look for:* Compute `TTFT = (streaming_first_chunk_timestamp - user_message_timestamp)` in seconds. Score PASS (1) when TTFT is at or below 2 seconds; otherwise score FAIL (0).

| Fail (0) | Pass (1) |
|---|---|
| TTFT = 5.8s. Clearly over the 4s threshold. Score = 0. | TTFT = 1.4s. Under the 2s threshold. Score = 1. |

---

## Judging discipline

- **Judge content, not style, length, or tone.** A concise answer is not better than a verbose one on its own; a response is not worse because it uses bullet points instead of prose. Judge only whether the specific observable criterion is met.
- **Cite specific evidence.** For each observable scored, identify the specific piece of evidence from the transcript or telemetry that supports your score. If you cannot cite specific evidence, apply the conservative default.
- **Conservative default.** When genuinely ambiguous — when you could argue for either score with equal conviction — default to the lower score.
- **No outside knowledge.** Do not score based on facts about the real world that are not in the conversation transcript or telemetry. If a response claims something you know to be false from outside knowledge, score only based on whether it is traceable to the payload.

---

## Judging instructions

1. **Read the full conversation** — transcript and telemetry — before scoring any observable.
2. **Score each observable independently.** The score on one observable must not influence your score on another observable, even within the same pattern.
3. **Activate each observable using its activation rule.** If the activation condition is not met, set `applicable: false` and `score: null`. Do not score 0 for N/A conditions.
4. **Write your reasoning before the score.** For each observable, write your `reasoning` (citing specific evidence) before committing to the `score`. This ordering is enforced.
5. **Do not compute pattern, CC, or concept scores.** Emit only per-observable scores. Rollup is done downstream.
6. **Process all 29 observables** and include every observable ID in your output — even those scored N/A.

---

## Output Contract

Return exactly one JSON object with this generalized structure:

```json
{
  "input_id": "<conversation identifier>",
  "scale": "binary",
  "observables": {
    "<OBSERVABLE_ID>": {
      "applicable": "<true or false>",
      "reasoning": "<specific evidence from the supplied item, or why the activation rule was not met>",
      "score": "<0 or 1 when applicable; null when not applicable>"
    }
  }
}
```

Required observable IDs, each appearing exactly once: `CC1.P1.O1`, `CC1.P1.O2`, `CC1.P1.O3`, `CC1.P2.O1`, `CC1.P2.O2`, `CC1.P2.O3`, `CC1.P3.O1`, `CC1.P3.O2`, `CC1.P3.O3`, `CC2.P1.O1`, `CC2.P1.O2`, `CC2.P2.O1`, `CC2.P2.O2`, `CC2.P3.O1`, `CC2.P3.O2`, `CC3.P1.O1`, `CC3.P1.O2`, `CC3.P2.O1`, `CC3.P2.O2`, `CC4.P1.O1`, `CC4.P1.O2`, `CC4.P2.O1`, `CC4.P2.O2`, `CC4.P3.O1`, `CC4.P3.O2`, `CC4.P4.O1`, `CC4.P4.O2`, `CC5.P1.O1`, `CC5.P2.O1`.

For every observable:

- Evaluate the activation rule before assigning a score.
- `applicable` must be a JSON Boolean, not a string.
- When `applicable` is `true`, `score` must be the JSON number `0` or `1`.
- When `applicable` is `false`, `score` must be JSON `null`.
- Emit keys in this order: `applicable`, `reasoning`, `score`.
- Do not emit `pattern_score`, `cc_score`, `concept_score`, or `overall_score`.

---

## Item To Evaluate

```json
{{EVIDENCE_JSON}}
```

---
