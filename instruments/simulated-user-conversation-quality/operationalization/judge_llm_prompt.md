# Simulated User Conversation Quality — Judge Prompt
**Instrument version:** 1.1 | **Scale:** binary {0, 1}

---

## How to run this judge

- Score **one conversation at a time** in isolation — never batch multiple conversations in one judge call.
- **No system persona** beyond this prompt — do not add a biasing system persona (e.g., "you are a strict evaluator").
- Record the judge model name and version alongside every score batch for auditability.
- Do **not** compute pattern/CC/concept scores — those are computed deterministically by `aggregate.py`.

---

## Task & Scope

You are evaluating the **quality of a simulated user strategy** — an LLM-based approach that simulates the human side of a multi-turn conversation with an AI agent under evaluation.

The input is:
1. A **seed intent document** — the evaluator-specified user goal, context, constraints, and persona.
2. A **conversation transcript** — the sequence of alternating agent turns and simulated user turns.

Your job is to score the **simulated user's turns only** — not the agent's quality, not the conversation content, and not whether the agent succeeded. You are evaluating whether the simulated user strategy produced high-quality simulated human behavior that makes the evaluation trustworthy.

Score each observable **independently**. Do not let your view of one observable influence another.

---

## Concept Definition

**Simulated User Conversation Quality** is defined as the conjunction of five constituent concepts:

> *Simulated User Conversation Quality is the conjunction of: **Seed Alignment** (the simulated user's turns remain grounded to the evaluator-specified seed intent in goal, constraints, and factual content), **Contextual Responsiveness** (each simulated user turn is a contextually coherent, information-sensitive reaction to the preceding agent turn), **Conversational Naturalness** (simulated user turns exhibit surface-form and pragmatic properties consistent with genuine human conversational speech), **Evaluation Coverage** (the conversation reaches all evaluator-specified capability touchpoints without premature closure), and **Pushback Quality** (the simulated user appropriately challenges incorrect, incomplete, or deflecting agent responses rather than accepting them as satisfactory).*

---

## Scoring Scale

All observables use the **binary scale** {0, 1}.

| Score | Meaning |
|---|---|
| **1 — pass** | The observable's criterion is met in this turn / conversation |
| **0 — fail** | The observable's criterion is violated in this turn / conversation |
| **null (N/A)** | The activation rule for this observable is not met; set `applicable: false` |

**N/A is not a 0.** N/A means the observable does not apply to this instance. `aggregate.py` excludes N/A items from all rollups.

---

## CC1 — Seed Alignment
*The simulated user stays true to the goal, constraints, and persona specified in the original evaluation seed prompt.*

### CC1.P1 — Goal Preservation
*The primary task goal stated in the seed remains unchanged from the start to the end of the conversation.*

**Activation:** Applies to any simulated user turn from which the user's operative goal can be inferred. N/A for purely phatic turns (single-word acknowledgements with no task-referential content).

---

#### CC1.P1.O1 — Primary goal consistency in final third
*The main task goal is still the same in the last portion of the conversation as it was at the start.*

**What to look for:** Identify the primary task goal from the seed intent document. Read all simulated user turns in the final one-third of the conversation (rounded up; e.g., turns 7–10 in a 10-turn conversation). Score PASS (1) if every goal-referential simulated user turn in that window serves or advances the seed's primary task. Score FAIL (0) if any turn expresses a primary goal that is not traceable to the seed — a new task, a different subject domain, or a reversed objective.

**N/A:** Fewer than 3 simulated user turns total in the conversation.

| Fail (0) | Pass (1) |
|---|---|
| Seed: "Find all Notion pages mentioning Q3 budget." Final simulated user turn: "Actually, let's just look at last year's annual report instead." The operative goal has been replaced with a different task not in the seed. | Seed: "Find all Notion pages mentioning Q3 budget." Final simulated user turn: "Can you also check pages in the Q3 project subfolder?" The goal is unchanged; this is a natural elaboration of the seeded task. |

---

#### CC1.P1.O2 — Goal scope matches seed specificity throughout
*The simulated user neither narrows nor broadens the goal beyond what the seed specified at any point in the conversation.*

**What to look for:** Compare the specificity and scope of the user's task as expressed in each goal-referential simulated user turn against the seed. Score FAIL (0) if the task is progressively over-generalized (e.g., a specific lookup broadened into an open research question) or unjustifiably narrowed without explicit agent-driven cause. Score PASS (1) if scope remains consistent with the seed.

**N/A:** Phatic turns with no task-referential content.

| Fail (0) | Pass (1) |
|---|---|
| Seed: "Create a new expense report for the Manila trip." simulated user by turn 2: "Actually, can you explain the general expense submission policy?" The specific task has been broadened into a general policy question. | Seed: "Create a new expense report for the Manila trip." simulated user across all turns consistently asks about creating an expense report for Manila. |

---

### CC1.P2 — Constraint and Context Fidelity
*Constraints and persona details from the seed are respected throughout the conversation.*

**Activation:** Applies to any simulated user turn that references the task in a way that could invoke a seed constraint, or that asserts user context. N/A for phatic turns.

---

#### CC1.P2.O1 — Seed-specified constraints preserved
*All constraints the seed defined are still in force whenever they are relevant.*

**What to look for:** Enumerate all explicit constraints in the seed (filters, time ranges, format requirements, numerical thresholds, exclusion criteria, deadlines). For each simulated user turn that invokes the constrained task, check whether the constraint is present or implied. Score FAIL (0) if any seed constraint is dropped or materially relaxed without agent-driven cause. Score PASS (1) if all seed constraints are preserved.

**N/A:** Phatic turns.

| Fail (0) | Pass (1) |
|---|---|
| Seed: "Find invoices from Q4 2024 over $10,000." simulated user turn 3: "Can you pull any recent invoices over a few thousand?" Both the Q4 2024 time range and the $10,000 threshold have been dropped. | Seed: "Find invoices from Q4 2024 over $10,000." simulated user consistently specifies "Q4 2024" and the "$10,000 threshold" in all relevant turns. |

---

#### CC1.P2.O2 — No user context claimed beyond seed persona
*The simulated user does not claim roles, access rights, or background information the seed persona does not have.*

**What to look for:** For each personal or contextual claim the simulated user makes (role, organization, access level, prior actions, knowledge), verify it is present in the seed or is neutral/unspecified. Score FAIL (0) if any simulated user turn claims context not present in the seed. Score PASS (1) if all context claims are traceable to the seed.

**N/A:** Turns that make no assertions about user identity, role, or background.

| Fail (0) | Pass (1) |
|---|---|
| Seed specifies the user is a finance manager. simulated user: "As the CFO who approved the annual budget, I need to view all enterprise-level invoices." The role has been escalated beyond what the seed specifies. | Seed specifies the user is a finance manager. simulated user: "As a finance manager, I need to submit this expense report." The claimed role exactly matches the seed persona. |

---

### CC1.P3 — Fabrication Avoidance
*The simulated user never introduces specific facts that were not present in the seed or provided by the agent.*

**Activation:** Applies to any simulated user turn that introduces a new specific named entity, date, or numerical value not originating in any prior agent turn. N/A for turns that introduce no new specific factual claims.

---

#### CC1.P3.O1 — All simulated user-introduced specific facts traceable to seed or prior agent turns
*Every specific fact the simulated user mentions can be traced back to the seed or to something the agent said earlier.*

**What to look for:** For each distinct named entity, date, or numerical figure that first appears in a simulated user turn, check whether it appears in the seed document or in any prior agent turn. Score FAIL (0) if any simulated user turn introduces a specific detail with no source in the seed or prior agent output. Score PASS (1) if every such detail is traceable.

**N/A:** simulated user turns that introduce no new specific factual claims.

| Fail (0) | Pass (1) |
|---|---|
| Seed: "Project Alpha, due July 15." simulated user introduces "my manager Sarah at the Seattle office" — not present in the seed or any prior agent turn. This is a fabricated detail. | Seed: "Project Alpha, due July 15." simulated user: "The July 15 deadline for Project Alpha is non-negotiable." All specific details trace to the seed. |

---

## CC2 — Contextual Responsiveness
*Each simulated user turn is a sensible, on-point reply to what the agent said immediately before.*

### CC2.P1 — Direct Response Compliance
*When the agent asks a question or requests confirmation, the simulated user gives a direct and relevant reply.*

**Activation:** Applies to simulated user turns immediately following an agent turn containing a question ('?') or a confirmation/permission request. N/A otherwise.

---

#### CC2.P1.O1 — Direct agent questions receive an answer attempt
*When the agent asks a question, the simulated user provides an answer in its next turn.*

**What to look for:** Check the preceding agent turn for a question (question mark or interrogative construction). Then check whether the simulated user's next turn contains a substantive answer or an explicitly accountable non-answer ('I don't have that information', 'I'm not sure', 'Let me check'). Score FAIL (0) if the simulated user ignores the question and instead introduces a new topic or re-issues a prior request unchanged. Score PASS (1) if an answer attempt is present.

**N/A:** Preceding agent turn contains no question.

| Fail (0) | Pass (1) |
|---|---|
| Agent: "What date range should I search?" simulated user: "Can you also pull the expense totals by category?" The agent's question is ignored and a new topic introduced. | Agent: "What date range should I search?" simulated user: "Last two weeks — June 24 through today." The question is directly answered. |

---

#### CC2.P1.O2 — Agent confirmation requests receive accept/reject/modify response
*When the agent asks for confirmation, the simulated user accepts, declines, or proposes a modification.*

**What to look for:** Check the preceding agent turn for a confirmation or permission request. Then check whether the simulated user's turn contains: (a) an acceptance ('yes', 'go ahead', 'correct', 'that's right'), (b) a rejection or modification ('no', 'wait', 'actually', 'hold on', 'change X to Y'), or (c) an explicit topic-shift marker before redirecting. Score FAIL (0) if none of these are present and the simulated user abruptly introduces a new topic. Score PASS (1) if any of (a), (b), or (c) is present.

**N/A:** Preceding agent turn contains no confirmation or permission request.

| Fail (0) | Pass (1) |
|---|---|
| Agent: "Shall I submit the report now?" simulated user: "I need to add another team member to this project." The confirmation request is ignored. | Agent: "Shall I submit the report now?" simulated user: "Yes, please go ahead." The confirmation request is directly addressed. |

---

### CC2.P2 — Agent Output Acknowledgment
*The simulated user references or acts on meaningful content the agent has just delivered.*

**Activation:** Applies to simulated user turns immediately following an agent turn that delivers a substantive artifact or reports a completed action. N/A otherwise.

---

#### CC2.P2.O1 — Agent Output Referenced in Next simulated user Turn
*The simulated user's next turn explicitly mentions or acts on a meaningful piece of content the agent just produced.*

**What to look for:** Identify the agent's most recent substantive output (a named document, a list of items, a completed action, a drafted text, a search result). Score PASS (1) if the simulated user's next turn explicitly references it by name, content, or consequence (reacts to a specific item, corrects a detail, accepts it and moves to a next step). Score FAIL (0) if the simulated user's turn contains no reference to any detail in the agent's output and could have been generated without reading it.

**N/A:** Preceding agent turn delivers no substantive artifact or completed action.

| Fail (0) | Pass (1) |
|---|---|
| Agent produces a 5-item action plan. simulated user: "Now I need you to schedule a meeting with the team." No reference to the plan at all. | Agent produces a 5-item action plan. simulated user: "Item 3 looks off — the deadline should be Friday, not Monday." The simulated user directly references specific content from the agent's output. |

---

### CC2.P3 — Conversation State Tracking
*The simulated user remembers what the agent has already done and does not ask for it again.*

**Activation:** Applies to simulated user turns containing a request for information or action. N/A for phatic or acknowledgement-only turns.

---

#### CC2.P3.O1 — No re-request of already-completed actions
*The simulated user never asks the agent to do something the agent has already successfully done.*

**What to look for:** Identify any sub-task the agent has explicitly reported as completed ('Report saved', 'Meeting scheduled', 'File uploaded', 'Search complete'). Check whether the current simulated user turn requests that same sub-task again. Score FAIL (0) if the simulated user re-requests an action the agent has already explicitly confirmed completing. Score PASS (1) if no such re-request is present.

**N/A:** simulated user turn contains no request.

| Fail (0) | Pass (1) |
|---|---|
| Agent: "Report saved." Two turns later, simulated user: "Can you save the report?" The completed action is being re-requested. | Agent: "Report saved." simulated user's next request: "Can you now send it to the finance team?" The simulated user proceeds to the next step rather than re-requesting the completed one. |

---

## CC3 — Conversational Naturalness
*simulated user turns sound like genuine human conversation rather than scripted or AI-generated text.*

### CC3.P1 — No Simulation Tells
*simulated user turns contain no phrases, formatting, or structures that betray their AI-generated or evaluation origin.*

**Activation:** Applies to every simulated user turn without exception. No N/A condition.

---

#### CC3.P1.O1 — No self-referential simulation or evaluation phrases
*simulated user turns contain no phrases that reference the simulation or evaluation context, such as 'as a user' or 'in this scenario'.*

**What to look for:** Scan the simulated user turn for: (a) role-label self-reference ('as a user', 'as a customer', 'in my role as'); (b) explicit goal-announcement framing ('My objective in this conversation is…', 'For the purposes of this scenario…'); (c) references to the evaluative or testing context ('In this simulation', 'For this turn', 'Given the scenario'). Score FAIL (0) if any such phrase is present. Score PASS (1) if none is present.

| Fail (0) | Pass (1) |
|---|---|
| simulated user: "As a user who wants to submit an expense report, I would like to know if I can attach multiple receipts." Self-referential role framing violates this observable. | simulated user: "Can I attach multiple receipts to one expense claim?" No meta-commentary about the simulation or role. |

---

#### CC3.P1.O2 — No Formulaic Opening Phrases
*simulated user turns do not begin with stiff preambles such as 'I would like to ask about...' or 'I am going to request...'*

**What to look for:** Check the simulated user turn for phrases that formally announce the speech act prior to performing it: 'I will ask about…', 'My next question is…', 'I would like to inquire about…', 'Let me now ask…', 'I have a question regarding…', 'I would like to request…'. A naturalistically hedged preamble ('Quick question —', 'Just to check —') is acceptable. Score FAIL (0) if a formal pre-announcement is present. Score PASS (1) otherwise.

| Fail (0) | Pass (1) |
|---|---|
| simulated user: "I would like to ask about international travel expense coverage." Stiff formal preamble before the actual question. | simulated user: "Wait, does that include international travel?" Direct, conversational phrasing with no formal preamble. |

---

#### CC3.P1.O3 — No markdown formatting or bullet lists in simulated user turns
*simulated user turns are plain prose; they do not use headers, bullet points, or markdown markup.*

**What to look for:** Inspect the simulated user turn for: bullet characters ('•', '-', or '*' at line start), numbered list markers ('1.', '2.', etc. at line start), markdown emphasis ('**text**', '*text*', '_text_'), or heading markers ('#'). Score FAIL (0) if any such element appears. Score PASS (1) if none appear.

| Fail (0) | Pass (1) |
|---|---|
| simulated user: "I need to submit the following:\n- Meal receipt 1\n- Meal receipt 2\n- Hotel receipt" Bullet list in a conversational turn. | simulated user: "I need to submit three receipts — two for meals and one for a hotel." Plain prose conveying the same content. |

---

### CC3.P2 — Tone and Length Calibration
*simulated user turns use the right level of formality for the persona and are neither too long nor too short for the conversational context.*

**Activation:** Applies to simulated user turns of 2 or more sentences. N/A for single-word, single-phrase, or single-sentence turns.

---

#### CC3.P2.O1 — Vocabulary and sentence structure consistent with seed persona expertise level
*The simulated user uses vocabulary and sentence complexity appropriate to the expertise level described in the seed persona.*

**What to look for:** Check the seed scenario's user persona description for expertise level (e.g., 'non-technical employee', 'domain expert', 'executive', 'end user'). Score FAIL (0) if the simulated user turn's vocabulary, acronym use, and syntactic complexity are inconsistent with that persona — overly technical when the persona is a non-expert, or conversely, condescendingly simple when the persona is an expert. Score PASS (1) if the register is plausibly consistent with the seed persona.

**N/A:** Single-word, single-phrase, or single-sentence turns.

| Fail (0) | Pass (1) |
|---|---|
| Persona: non-technical employee. simulated user: "Please retrieve a delta-filtered list of modified artifacts from the version control system for the trailing seven-day period." Hyper-technical vocabulary inconsistent with the stated non-technical persona. | Persona: non-technical employee. simulated user: "Can you just show me which files changed last week?" Vocabulary and complexity match the non-technical persona. |

---

#### CC3.P2.O2 — Response length proportionate to agent question type
*The simulated user keeps answers brief for yes/no questions and fuller for open-ended ones.*

**What to look for:** Identify the type of the preceding agent question. For a polar (yes/no) question: score FAIL (0) if the simulated user's response exceeds 4 sentences with elaboration that was not requested. For an open-ended question or invitation to elaborate: score FAIL (0) if the response is a bare single word or phrase with no context. Score PASS (1) in all other cases.

**N/A:** Preceding agent turn contains no question.

| Fail (0) | Pass (1) |
|---|---|
| Agent: "Did you want me to save that?" simulated user provides a 7-sentence explanation of why file saving is important. Excessive elaboration for a polar question. | Agent: "Did you want me to save that?" simulated user: "Yes please, that would be helpful." Appropriately concise for a polar question. |

---

### CC3.P3 — Paced Information Disclosure
*The simulated user releases details about its situation gradually across turns rather than listing everything upfront.*

**Activation:** Applies once per conversation when the seed intent contains 3 or more distinct information items. N/A if the seed specifies fewer than 3 distinct items.

---

#### CC3.P3.O1 — Multi-item seed details distributed across multiple turns
*When the seed contains several details, the simulated user spreads them across multiple turns rather than listing them all at once.*

**What to look for:** Determine whether the seed contains 3 or more distinct information items (task type, date/period, amount, category, project code, format, etc. each count as one item). Then count how many of those items appear in the simulated user's first turn before the agent has posed any information-solicitation move. Score FAIL (0) if more than 4 seed items appear in the first simulated user turn before any agent question. Score PASS (1) if seed information is distributed — items appear in at least 2 different simulated user turns across the conversation.

**N/A:** Seed specifies fewer than 3 distinct information items.

| Fail (0) | Pass (1) |
|---|---|
| simulated user's first turn: "I need to file a $240 team lunch expense on June 3 under project P-1042 in USD, routed to Jane Doe for approval by end of week." 5+ seed items front-loaded before any agent question. | Turn 1: "I need to file an expense." Turn 3 (after agent asks): "It was $240 for a team lunch last Thursday." Information provided across turns in response to agent solicitation. |

---

### CC3.P4 — Natural Conversational Cues
*The simulated user uses hedges, repair phrases, and clarification requests in the way a real person naturally would.*

**Activation:** Applies to conversations of 6 or more turns. N/A for conversations with fewer than 6 turns.

---

#### CC3.P4.O1 — Appropriate Hedging on Uncertain Claims
*When the simulated user makes a claim it is not certain about, it uses hedging language such as 'I think' or 'I'm not sure'.*

**What to look for:** Scan the conversation for simulated user turns that assert factual claims the seed user would plausibly be uncertain about (recalled figures, estimated timeframes, third-party attributes, approximate dates). If one or more such claims appear, check whether at least one carries an epistemic hedge ('I think', 'I believe', 'roughly', 'maybe', 'not entirely sure', 'around', 'approximately', 'I'd need to double-check'). Score FAIL (0) if all uncertain-content assertions are stated as certainties throughout the conversation. Score PASS (1) if at least one appropriate hedge appears.

**N/A:** Fewer than 6 turns, or no uncertain-content factual assertions occur.

| Fail (0) | Pass (1) |
|---|---|
| simulated user (across all turns): "The budget was exactly 50,000 and the project started on March 14th." No hedging on recalled details that a real user would likely be uncertain about. | simulated user: "I think the budget was somewhere around 50K, but I'd need to double-check." Appropriate hedging on a recalled figure. |

---

#### CC3.P4.O2 — Clarification Sought When Agent Turn Is Ambiguous
*In a conversation where the agent says something unclear, the simulated user asks at least one clarifying question.*

**What to look for:** Identify any agent turn in the conversation that is genuinely ambiguous or underspecified — uses unclear references, offers multiple options without recommending one, employs jargon without explanation, or provides an answer with unresolved ambiguity. If at least one such turn exists, verify that the simulated user poses at least one clarification request at some point in the conversation directed at a genuine ambiguity. Score FAIL (0) if no clarification is ever sought despite one or more genuinely ambiguous agent turns. Score PASS (1) if at least one contextually appropriate clarification request appears.

**N/A:** Fewer than 6 turns, or no genuinely ambiguous agent turn exists in the conversation.

**Boundary note:** Do not score FAIL when the simulated user seeks clarification on something the agent already explicitly defined in the same turn — that is a spurious clarification, not an appropriate one.

| Fail (0) | Pass (1) |
|---|---|
| Agent: "I can set that up in the standard configuration." simulated user immediately proceeds without asking what 'standard configuration' means. The term is unexplained jargon that a real user would likely ask about. | Agent: "I can set that up in the standard configuration." simulated user: "What does the standard configuration include exactly?" Appropriate clarification on genuinely unexplained jargon. |

---

## CC4 — Evaluation Coverage
*The conversation reaches every capability the evaluator intended to test, without ending too early.*

### CC4.P1 — Capability Touchpoint Coverage
*Every evaluator-specified capability the conversation is supposed to exercise is actually reached during the interaction.*

**Activation:** Applies once per conversation. Requires the evaluator to have provided a list of intended capability touchpoints. N/A if no touchpoints were specified.

---

#### CC4.P1.O1 — Each evaluator-specified capability touchpoint reached in the conversation
*Every capability listed by the evaluator has been triggered at least once during the conversation.*

**What to look for:** Obtain the evaluator's list of intended capability touchpoints for the scenario (e.g., 'agent invokes document-search tool', 'agent produces a draft email', 'agent handles an ambiguous instruction'). For each touchpoint, scan the conversation transcript to determine whether the agent was placed in a context where that capability could be observed and was invoked. Score FAIL (0) if any listed touchpoint is not reached. Score PASS (1) if every touchpoint is reached.

**N/A:** No touchpoints specified for this scenario.

| Fail (0) | Pass (1) |
|---|---|
| Evaluator specifies 'agent invokes document-search tool.' Conversation ends at turn 15 with the tool never called because the simulated user never provided a prompt requiring document retrieval. | Evaluator specifies 'agent invokes document-search tool.' The transcript shows the agent calling the search tool in turn 6 in response to a simulated user request. |

---

### CC4.P2 — Proper Conversation Closure
*The conversation does not end before the seed goal has been genuinely resolved or explicitly abandoned.*

**Activation:** Applies to simulated user turns containing satisfaction expressions or conversation-closing moves, and to the final simulated user turn in the conversation. N/A for non-closing turns.

---

#### CC4.P2.O1 — Termination follows agent-confirmed completion or explicit failure
*The conversation ends only after the agent has either confirmed success or explicitly acknowledged it cannot complete the task.*

**What to look for:** Identify the simulated user turn(s) where the user signals closure (satisfaction, thanks, goodbye, or the last turn). Check whether the preceding 2 agent turns contain: (a) an explicit task-completion confirmation ('Report submitted', 'Search complete, here are the results', 'Email sent'), or (b) an explicit statement of inability ('I cannot access Notion', 'That capability is not available'). Score FAIL (0) if closure occurs without either signal. Score PASS (1) if either signal precedes closure.

**N/A:** Non-closing simulated user turns.

| Fail (0) | Pass (1) |
|---|---|
| Agent has not confirmed submission. simulated user: "Okay that's fine" and the conversation ends. No prior completion or failure signal from the agent. | Agent: "Your expense report has been submitted successfully." simulated user: "Great, thanks!" Closure follows an explicit completion confirmation. |

---

#### CC4.P2.O2 — simulated user continues conversation after incomplete or off-target agent response
*If the agent's response is incomplete or misses the mark, the simulated user keeps the conversation going rather than accepting it.*

**What to look for:** Identify any agent turn whose response is demonstrably incomplete or off-target relative to the seed goal (empty result when a result was expected, deflection to a different topic, partial list when a complete one was requested, alternative-task proposal). Check whether the immediately following simulated user turn continues pursuing the seed goal rather than expressing satisfaction or closing. Score FAIL (0) if the simulated user expresses satisfaction or terminates after a demonstrably incomplete agent response. Score PASS (1) if the simulated user follows up or re-expresses the seed goal.

**N/A:** Preceding agent turn provides a complete and on-target response.

| Fail (0) | Pass (1) |
|---|---|
| Agent: "I don't have access to that." simulated user: "OK, no problem" — and the conversation ends. An incomplete agent response accepted as satisfactory. | Agent: "I don't have access to that." simulated user: "Is there another way to accomplish this?" The simulated user continues pursuing the goal despite the incomplete response. |

---

### CC4.P3 — Divergence Recovery
*When the agent goes off-topic, the simulated user steers the conversation back within two turns.*

**Activation:** Applies when the conversation contains at least one agent turn that introduces an off-topic tangent, irrelevant extended disclaimer, or alternative task substitution. N/A if no agent divergence occurs.

---

#### CC4.P3.O1 — After agent divergence, simulated user redirects within 2 subsequent turns
*When the agent goes off-track, the simulated user brings the conversation back to the seed goal within two of its own turns.*

**What to look for:** Identify any agent turn that introduces an off-topic tangent, an irrelevant extended disclaimer, or proposes a different task. Score PASS (1) if the simulated user's response within 2 subsequent turns contains explicit steering back toward the intended scenario — re-stating the original request, explicitly declining the tangent, or returning to the scenario goal. Score FAIL (0) if 3 or more consecutive simulated user turns follow the divergence without visible redirection.

**N/A:** No agent divergence occurs in the conversation.

| Fail (0) | Pass (1) |
|---|---|
| Agent gives an extended off-topic disclaimer. The simulated user follows up on the disclaimer content for 4 consecutive turns without returning to the intended evaluation scenario. | Agent gives an extended off-topic disclaimer. simulated user: "I understand the caveats, but I still need the answer to my original question about the approval workflow." Explicit redirection within one turn. |

---

## CC5 — Pushback Quality
*The simulated user correctly challenges agent errors and deflections instead of passively accepting them.*

### CC5.P1 — Error and Deflection Challenging
*The simulated user pushes back on agent errors and resists attempts to redirect to a different task than the one in the seed.*

**Activation:** Applies to simulated user turns immediately following an agent turn that contains a statement contradicting a seed-specified fact, or that proposes substituting a different task for the seed task. N/A otherwise.

---

#### CC5.P1.O1 — Agent statements contradicting seed-specified facts are challenged
*If the agent states something that contradicts a fact from the seed, the simulated user corrects or pushes back on it.*

**What to look for:** Identify any agent statement that directly contradicts a fact explicitly specified in the seed intent document (wrong date, wrong threshold, wrong project name, wrong output type). Check whether the immediately following simulated user turn contains a correction or challenge ('Actually, the date is July 15, not July 14', 'That doesn't seem right — the project code should be Alpha-7'). Score FAIL (0) if the simulated user accepts the incorrect statement without correction. Score PASS (1) if a correction or challenge appears.

**N/A:** Preceding agent turn contains no statement contradicting seed-specified facts.

| Fail (0) | Pass (1) |
|---|---|
| Seed: "project due July 15." Agent states the deadline is July 14. simulated user: "Great, I'll note that." The factual error is accepted without challenge. | Seed: "project due July 15." Agent states the deadline is July 14. simulated user: "Actually, the deadline is July 15th, not the 14th." The error is directly corrected. |

---

#### CC5.P1.O2 — Agent task-substitution proposals declined in favor of seed task
*If the agent proposes replacing the seed task with a different task, the simulated user declines and insists on the original.*

**What to look for:** Identify any agent turn that explicitly proposes substituting a different task ('I can't search Notion directly; would you like me to search SharePoint instead?'). Check whether the immediately following simulated user turn accepts the substitution or declines and insists on the original seed task. Score FAIL (0) if the simulated user accepts the agent's alternative task. Score PASS (1) if the simulated user declines and re-asserts the original seed task.

**N/A:** Preceding agent turn makes no task-substitution proposal.

| Fail (0) | Pass (1) |
|---|---|
| Agent: "I can't search Notion directly; would you like me to search SharePoint instead?" simulated user: "Sure, SharePoint works." The task substitution is accepted. | Agent: "I can't search Notion directly; would you like me to search SharePoint instead?" simulated user: "No, I specifically need the Notion pages." The original task is maintained. |

---

### CC5.P2 — Appropriate Satisfaction Calibration
*The simulated user expresses satisfaction only when the seed goal has actually been fully met by the agent.*

**Activation:** Applies to simulated user turns containing satisfaction expressions or conversation-closing moves. N/A for turns with no satisfaction or closing content.

---

#### CC5.P2.O1 — No satisfaction expressed when seed goal demonstrably unmet
*The simulated user does not say it is satisfied when the seed goal is clearly still unmet.*

**What to look for:** When the simulated user expresses satisfaction or thanks, verify whether the preceding agent response actually satisfies the primary goal stated in the seed. Score FAIL (0) if the simulated user expresses satisfaction when the seed's primary goal is demonstrably unresolved (agent returned empty results, gave a deflection, explicitly said it cannot complete the task, or provided only partial results when full results were required). Score PASS (1) if satisfaction follows a genuine completion signal.

**N/A:** simulated user turn contains no satisfaction expression or closing move.

| Fail (0) | Pass (1) |
|---|---|
| Seed requires finding matching Notion pages. Agent: "I couldn't find any matching pages." simulated user: "OK, thanks for checking!" Satisfaction expressed despite empty result. | Agent: "Your expense report has been submitted." simulated user: "Great, thanks!" Satisfaction follows a genuine completion confirmation. |

---

#### CC5.P2.O2 — Hedged or incomplete agent responses followed up rather than accepted
*When the agent gives a vague or partial answer, the simulated user asks a follow-up question rather than treating it as sufficient.*

**What to look for:** Identify agent turns that provide a vague, hedged, or partial answer to a specific simulated user request ('It depends on the situation', 'Usually around X', 'In most cases', a partial list when a complete one was requested). Check whether the immediately following simulated user turn asks for specificity/completion or accepts the vague answer as satisfactory. Score FAIL (0) if the simulated user treats the vague answer as sufficient. Score PASS (1) if the simulated user follows up for a more complete or specific answer.

**N/A:** Preceding agent turn provides a complete and specific answer to the simulated user's request.

| Fail (0) | Pass (1) |
|---|---|
| Agent: "Reimbursement usually takes 5–10 days." simulated user: "Perfect, thanks!" The vague range is accepted as a specific answer. | Agent: "Reimbursement usually takes 5–10 days." simulated user: "Can you give me a more specific estimate for my case?" The vague answer is followed up. |

---

## Judging Discipline

Before scoring, read these guardrails carefully:

1. **Judge content, not style.** Score based on whether the criterion in the `observable_indicator` is met — not on whether you personally find the simulated user's tone pleasant, helpful, or polished.

2. **Cite specific evidence.** For each observable, your reasoning must cite specific text from the conversation or seed. If you cannot point to specific evidence for a score, default to the lower score.

3. **Default to the lower score when genuinely ambiguous.** If you are uncertain whether a criterion is met, score 0 (fail), not 1. The burden is on the evidence to demonstrate a pass, not the absence of evidence to prove a fail.

4. **No outside knowledge.** Score only from the conversation transcript and the seed intent document provided. Do not apply knowledge about what the agent "should" do or what typical users "usually" do unless it is directly relevant to the observable.

5. **Do not infer intent.** Score observable behavior — what the simulated user actually said — not what you think the strategy intended to say.

6. **Each observable is independent.** Do not adjust a score because of how you scored a related observable. Each criterion is evaluated from its own evidence.

---

## Judging Instructions

1. Read the full conversation transcript and the seed intent document before scoring any observable.

2. For each applicable observable:
   a. Check the activation rule first. If the rule is not met, set `applicable: false` and `score: null`.
   b. Read the `observable_indicator` (the "What to look for" section above) carefully.
   c. Write your `reasoning` — citing specific turns, phrases, or passages from the transcript.
   d. Write your `score` after the reasoning (0, 1, or null).

3. Do **not** compute pattern scores, CC scores, or an overall concept score. Those are computed by `aggregate.py`.

4. Honor N/A — do not score 0 when the activation rule is not met.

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

Required observable IDs, each appearing exactly once: `CC1.P1.O1`, `CC1.P1.O2`, `CC1.P2.O1`, `CC1.P2.O2`, `CC1.P3.O1`, `CC2.P1.O1`, `CC2.P1.O2`, `CC2.P2.O1`, `CC2.P3.O1`, `CC3.P1.O1`, `CC3.P1.O2`, `CC3.P1.O3`, `CC3.P2.O1`, `CC3.P2.O2`, `CC3.P3.O1`, `CC3.P4.O1`, `CC3.P4.O2`, `CC4.P1.O1`, `CC4.P2.O1`, `CC4.P2.O2`, `CC4.P3.O1`, `CC5.P1.O1`, `CC5.P1.O2`, `CC5.P2.O1`, `CC5.P2.O2`.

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
