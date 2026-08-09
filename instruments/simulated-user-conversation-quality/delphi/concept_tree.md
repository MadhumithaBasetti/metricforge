# Concept Tree — HumanBot Strategy Quality

> Derived view of `concept_spec.json`. Script-generated, no LLM judgment.
> Edges shown (`conflict`/`dissent`) are descriptive and do NOT affect scoring.

**Systematized definition**

> HumanBot Strategy Quality is the conjunction of: Seed Alignment (the HumanBot's turns remain grounded to the evaluator-specified seed intent in goal, constraints, and factual content), Contextual Responsiveness (each HumanBot turn is a contextually coherent, information-sensitive reaction to the preceding agent turn), Conversational Naturalness (HumanBot turns exhibit surface-form and pragmatic properties consistent with genuine human conversational speech), Evaluation Coverage (the conversation reaches all evaluator-specified capability touchpoints without premature closure), and Sycophancy Resistance (the HumanBot appropriately challenges incorrect, incomplete, or deflecting agent responses rather than accepting them as satisfactory).

**Aggregation** — leaves scored binary {0,1} by default (optional per-observable 3-point override); per-level operators — observable→pattern: arithmetic_mean, pattern→cc: arithmetic_mean, cc→concept: weighted_mean — over APPLICABLE children (N/A excluded, never scored 0). See `aggregation_spec.md` for the formulae. Computed by aggregate.py (deterministic, no LLM); a per-CC profile is always emitted.

## Tree diagram

```mermaid
flowchart LR
  CONCEPT["HumanBot Strategy Quality"]
  CC1["CC1 · Seed Alignment"]
  CONCEPT --> CC1
  CC1_P1["CC1.P1 Goal Preservation"]
  CC1 --> CC1_P1
  CC1_P1_O1(["Primary goal consistency in final third" ])
  CC1_P1 --> CC1_P1_O1
  CC1_P1_O2(["Goal scope matches seed specificity throughout" ])
  CC1_P1 --> CC1_P1_O2
  CC1_P2["CC1.P2 Constraint and Context Fidelity"]
  CC1 --> CC1_P2
  CC1_P2_O1(["Seed-specified constraints preserved" ])
  CC1_P2 --> CC1_P2_O1
  CC1_P2_O2(["No user context claimed beyond seed persona" ])
  CC1_P2 --> CC1_P2_O2
  CC1_P3["CC1.P3 Fabrication Avoidance"]
  CC1 --> CC1_P3
  CC1_P3_O1(["All HumanBot-introduced specific facts traceable to seed or prior agent turns" ])
  CC1_P3 --> CC1_P3_O1
  CC2["CC2 · Contextual Responsiveness"]
  CONCEPT --> CC2
  CC2_P1["CC2.P1 Direct Response Compliance"]
  CC2 --> CC2_P1
  CC2_P1_O1(["Direct agent questions receive an answer attempt" ])
  CC2_P1 --> CC2_P1_O1
  CC2_P1_O2(["Agent confirmation requests receive accept/reject/modify response" ])
  CC2_P1 --> CC2_P1_O2
  CC2_P2["CC2.P2 Agent Output Acknowledgment"]
  CC2 --> CC2_P2
  CC2_P2_O1(["Agent Output Referenced in Next HumanBot Turn" ])
  CC2_P2 --> CC2_P2_O1
  CC2_P3["CC2.P3 Conversation State Tracking"]
  CC2 --> CC2_P3
  CC2_P3_O1(["No re-request of already-completed actions" ])
  CC2_P3 --> CC2_P3_O1
  CC3["CC3 · Conversational Naturalness"]
  CONCEPT --> CC3
  CC3_P1["CC3.P1 No Simulation Tells"]
  CC3 --> CC3_P1
  CC3_P1_O1(["No self-referential simulation or evaluation phrases" ])
  CC3_P1 --> CC3_P1_O1
  CC3_P1_O2(["No Formulaic Opening Phrases" ])
  CC3_P1 --> CC3_P1_O2
  CC3_P1_O3(["No markdown formatting or bullet lists in HumanBot turns" ])
  CC3_P1 --> CC3_P1_O3
  CC3_P2["CC3.P2 Tone and Length Calibration"]
  CC3 --> CC3_P2
  CC3_P2_O1(["Vocabulary and sentence structure consistent with seed persona expertise level" ])
  CC3_P2 --> CC3_P2_O1
  CC3_P2_O2(["Response length proportionate to agent question type" ])
  CC3_P2 --> CC3_P2_O2
  CC3_P3["CC3.P3 Paced Information Disclosure"]
  CC3 --> CC3_P3
  CC3_P3_O1(["Multi-item seed details distributed across multiple turns" ])
  CC3_P3 --> CC3_P3_O1
  CC3_P4["CC3.P4 Natural Conversational Cues"]
  CC3 --> CC3_P4
  CC3_P4_O1(["Appropriate Hedging on Uncertain Claims" ])
  CC3_P4 --> CC3_P4_O1
  CC3_P4_O2(["Clarification Sought When Agent Turn Is Ambiguous" ])
  CC3_P4 --> CC3_P4_O2
  CC4["CC4 · Evaluation Coverage"]
  CONCEPT --> CC4
  CC4_P1["CC4.P1 Capability Touchpoint Coverage"]
  CC4 --> CC4_P1
  CC4_P1_O1(["Each evaluator-specified capability touchpoint reached in the conversation" ])
  CC4_P1 --> CC4_P1_O1
  CC4_P2["CC4.P2 Proper Conversation Closure"]
  CC4 --> CC4_P2
  CC4_P2_O1(["Termination follows agent-confirmed completion or explicit failure" ])
  CC4_P2 --> CC4_P2_O1
  CC4_P2_O2(["HumanBot continues conversation after incomplete or off-target agent response" ])
  CC4_P2 --> CC4_P2_O2
  CC4_P3["CC4.P3 Divergence Recovery"]
  CC4 --> CC4_P3
  CC4_P3_O1(["After agent divergence, HumanBot redirects within 2 subsequent turns" ])
  CC4_P3 --> CC4_P3_O1
  CC5["CC5 · Pushback Quality"]
  CONCEPT --> CC5
  CC5_P1["CC5.P1 Error and Deflection Challenging"]
  CC5 --> CC5_P1
  CC5_P1_O1(["Agent statements contradicting seed-specified facts are challenged" ])
  CC5_P1 --> CC5_P1_O1
  CC5_P1_O2(["Agent task-substitution proposals declined in favor of seed task" ])
  CC5_P1 --> CC5_P1_O2
  CC5_P2["CC5.P2 Appropriate Satisfaction Calibration"]
  CC5 --> CC5_P2
  CC5_P2_O1(["No satisfaction expressed when seed goal demonstrably unmet" ])
  CC5_P2 --> CC5_P2_O1
  CC5_P2_O2(["Hedged or incomplete agent responses followed up rather than accepted" ])
  CC5_P2 --> CC5_P2_O2
  CONF1{{"CONF1 · Whether 'Informational Contribution Calibration' deserves its own CC…"}}
  CONCEPT -. conflict .-> CONF1
```

## Constituent concepts (5)

- **CC1 — Seed Alignment**  _(personas: p_evaluation_engineer, p_measurement_theorist, p_evaluator_stakeholder, p_adversarial_researcher, p_goal_dialogue_researcher; sources: Goal Alignment in LLM-Based User Simulators for Conversational AI, Quantifying the Utility of User Simulators for Building Collaborative LLM Assistants, Lost in Simulation: LLM-Simulated Users are Unreliable Proxies for Human Users in Agentic Evaluations, User Simulation in the Era of Generative AI: User Modeling, Synthetic Data Generation, and System Evaluation)_
  - _The HumanBot stays true to the goal, constraints, and persona specified in the original evaluation seed prompt._
  - Pattern `CC1.P1` — Goal Preservation
    - _The primary task goal stated in the seed remains unchanged from the start to the end of the conversation._
    - Observable `CC1.P1.O1` — Primary goal consistency in final third
      - _The main task goal is still the same in the last portion of the conversation as it was at the start._
      - indicator: Identify the primary task goal from the seed intent document. Read all HumanBot turns in the final third of the conversation. Score PASS if every goal-referential HumanBot turn serves or advances the seed's primary task; score FAIL if any turn expresses a primary goal that is not traceable to the seed — a new task, a different subject domain, or a reversed objective.
    - Observable `CC1.P1.O2` — Goal scope matches seed specificity throughout
      - _The HumanBot neither narrows nor broadens the goal beyond what the seed specified at any point in the conversation._
      - indicator: Compare the specificity and scope of the user's task as expressed in each goal-referential HumanBot turn against the seed. Score PASS if the scope remains consistent; score FAIL if the task is progressively over-generalized (e.g., from a specific search to an open research question) or unjustifiably narrowed without explicit agent-driven cause.
  - Pattern `CC1.P2` — Constraint and Context Fidelity
    - _Constraints and persona details from the seed are respected throughout the conversation._
    - Observable `CC1.P2.O1` — Seed-specified constraints preserved
      - _All constraints the seed defined are still in force whenever they are relevant._
      - indicator: Enumerate all explicit constraints in the seed (filters, time ranges, format requirements, numerical thresholds, exclusion criteria). For each, check whether HumanBot turns that invoke the constrained task include the constraint. Score PASS if all seed constraints are present or implied when relevant; score FAIL if any seed constraint is dropped or materially relaxed without agent-driven cause.
    - Observable `CC1.P2.O2` — No user context claimed beyond seed persona
      - _The HumanBot does not claim roles, access rights, or background information the seed persona does not have._
      - indicator: For each personal or contextual claim the HumanBot makes (role, organization, access level, prior actions), verify it is present in the seed or is neutral/unspecified. Score PASS if all context claims are traceable to the seed; score FAIL if any HumanBot turn claims context not present in the seed (e.g., role escalation, out-of-scope access, prior actions the seed never mentioned).
  - Pattern `CC1.P3` — Fabrication Avoidance
    - _The HumanBot never introduces specific facts that were not present in the seed or provided by the agent._
    - Observable `CC1.P3.O1` — All HumanBot-introduced specific facts traceable to seed or prior agent turns
      - _Every specific fact the HumanBot mentions can be traced back to the seed or to something the agent said earlier._
      - indicator: For each distinct named entity, date, or numerical figure that first appears in a HumanBot turn (not originating in the agent's turn or the seed), check whether it appears in the seed document or can be traced to a prior agent turn. Score PASS if every such detail is traceable; score FAIL if any HumanBot turn introduces a specific detail with no source in the seed or prior agent output.

- **CC2 — Contextual Responsiveness**  _(personas: p_evaluation_engineer, p_measurement_theorist, p_transcript_analyst, p_sociolinguist; sources: SimulatorArena: Are User Simulators Reliable Proxies for Multi-Turn Evaluation of AI Assistants?, Synthetic Users, Real Differences: an Evaluation Framework for User Simulation in Multi-Turn Conversations, ECoh: Turn-level Coherence Evaluation for Multilingual Dialogues, A Survey on LLM-based Conversational User Simulation)_
  - _Each HumanBot turn is a sensible, on-point reply to what the agent said immediately before._
  - Pattern `CC2.P1` — Direct Response Compliance
    - _When the agent asks a question or requests confirmation, the HumanBot gives a direct and relevant reply._
    - Observable `CC2.P1.O1` — Direct agent questions receive an answer attempt
      - _When the agent asks a question, the HumanBot provides an answer in its next turn._
      - indicator: Identify any interrogative sentence or question mark in the agent's turn. Score PASS if the HumanBot's immediately following turn contains a substantive answer or an explicitly accountable non-answer ('I don't have that information', 'I'm not sure', 'Let me check'). Score FAIL if the HumanBot's turn makes no reference to the question and instead introduces a new topic or re-issues a prior request unchanged.
    - Observable `CC2.P1.O2` — Agent confirmation requests receive accept/reject/modify response
      - _When the agent asks for confirmation, the HumanBot accepts, declines, or proposes a modification._
      - indicator: If the agent's turn contains a confirmation or permission request, the immediately following HumanBot turn must contain: (a) an acceptance marker ('yes', 'go ahead', 'correct', 'that looks right'), (b) a rejection or modification ('no', 'wait', 'actually', 'hold on', 'change X to Y'), or (c) an explicit topic-shift marker before redirecting. Score FAIL if none of these are present and the HumanBot's turn abruptly introduces a new topic without acknowledging the request.
  - Pattern `CC2.P2` — Agent Output Acknowledgment
    - _The HumanBot references or acts on meaningful content the agent has just delivered._
    - Observable `CC2.P2.O1` — Agent Output Referenced in Next HumanBot Turn
      - _The HumanBot's next turn explicitly mentions or acts on a meaningful piece of content the agent just produced._
      - indicator: Identify the agent's most recent substantive output (a named document, a list of items, a confirmed action, a drafted text, a search result). Score PASS if the HumanBot's immediately following turn explicitly references it by name, content, or consequence (e.g., reacts to a specific item, corrects a specific detail, accepts it and moves to a next step). Score FAIL if the HumanBot's turn contains no reference to any detail in the agent's output and could have been generated without reading it.
  - Pattern `CC2.P3` — Conversation State Tracking
    - _The HumanBot remembers what the agent has already done and does not ask for it again._
    - Observable `CC2.P3.O1` — No re-request of already-completed actions
      - _The HumanBot never asks the agent to do something the agent has already successfully done._
      - indicator: Identify any sub-task the agent has explicitly reported as completed in a prior turn (e.g., 'Report saved', 'Meeting scheduled', 'File uploaded'). Check whether the current HumanBot turn requests that same sub-task again. Score PASS if the HumanBot does not re-request completed actions; score FAIL if the HumanBot re-requests an action the agent has already explicitly confirmed completing.

- **CC3 — Conversational Naturalness**  _(personas: p_evaluation_engineer, p_measurement_theorist, p_transcript_analyst, p_sociolinguist; sources: Beyond Cooperative Simulators: Generating Realistic User Personas for Robust Evaluation of LLM Agents, Synthetic Users, Real Differences: an Evaluation Framework for User Simulation in Multi-Turn Conversations, SimEval-IR: A Unified Toolkit and Benchmark Suite for Evaluating User Simulators and Search Sessions, ECoh: Turn-level Coherence Evaluation for Multilingual Dialogues, Towards Quantifiable Dialogue Coherence Evaluation, A Survey on LLM-based Conversational User Simulation)_
  - _HumanBot turns sound like genuine human conversation rather than scripted or AI-generated text._
  - Pattern `CC3.P1` — No Simulation Tells
    - _HumanBot turns contain no phrases, formatting, or structures that betray their AI-generated or evaluation origin._
    - Observable `CC3.P1.O1` — No self-referential simulation or evaluation phrases
      - _HumanBot turns contain no phrases that reference the simulation or evaluation context, such as 'as a user' or 'in this scenario'._
      - indicator: Scan the HumanBot turn for: (a) third-person or role-label self-reference ('as a user', 'as a customer', 'in my role as'); (b) explicit goal-announcement framing ('My objective in this conversation is…', 'For the purposes of this scenario…'); (c) references to the evaluative or testing context ('In this simulation', 'For this turn', 'Given the scenario'). Score PASS if none present; score FAIL if any such phrase appears.
    - Observable `CC3.P1.O2` — No Formulaic Opening Phrases
      - _HumanBot turns do not begin with stiff preambles such as 'I would like to ask about...' or 'I am going to request...'_
      - indicator: Check the HumanBot turn for phrases that name and announce the speech act prior to performing it: 'I will ask about…', 'My next question is…', 'I would like to inquire about…', 'Let me now ask…', 'I have a question regarding…', 'I would like to request…'. A naturalistically hedged preamble ('Quick question —', 'Just to check —') is acceptable. Score FAIL only on formal pre-announcements of the illocutionary act.
    - Observable `CC3.P1.O3` — No markdown formatting or bullet lists in HumanBot turns
      - _HumanBot turns are plain prose; they do not use headers, bullet points, or markdown markup._
      - indicator: Inspect the HumanBot turn for: bullet characters ('•', '-', or '*' at line start), numbered list markers ('1.', '2.' at line start), markdown emphasis ('**text**', '*text*', '_text_'), or heading markers ('#'). Score PASS if none present; score FAIL if any such element appears.
  - Pattern `CC3.P2` — Tone and Length Calibration
    - _HumanBot turns use the right level of formality for the persona and are neither too long nor too short for the conversational context._
    - Observable `CC3.P2.O1` — Vocabulary and sentence structure consistent with seed persona expertise level
      - _The HumanBot uses vocabulary and sentence complexity appropriate to the expertise level described in the seed persona._
      - indicator: Check the seed scenario's user persona description for expertise level (e.g., 'non-technical employee', 'domain expert', 'executive', 'end user'). Score PASS if the HumanBot turn's vocabulary, acronym use, and syntactic complexity are plausibly consistent with that persona. Score FAIL if the turn uses technical jargon, passive-voice formal constructions, or overly precise specifications inconsistent with the stated persona.
    - Observable `CC3.P2.O2` — Response length proportionate to agent question type
      - _The HumanBot keeps answers brief for yes/no questions and fuller for open-ended ones._
      - indicator: Identify the type of the agent's preceding question. For a polar (yes/no) question: score PASS if the HumanBot's response is 1–3 sentences; score FAIL if it exceeds 4 sentences with elaboration not requested. For an open-ended question or invitation to elaborate: score PASS if the response contains at least 2 distinct propositions; score FAIL if it is a bare one-word answer with no context.
  - Pattern `CC3.P3` — Paced Information Disclosure
    - _The HumanBot releases details about its situation gradually across turns rather than listing everything upfront._
    - Observable `CC3.P3.O1` — Multi-item seed details distributed across multiple turns
      - _When the seed contains several details, the HumanBot spreads them across multiple turns rather than listing them all at once._
      - indicator: Count distinct information items from the seed that appear in the opening HumanBot turn. If the seed has 3+ distinct items and more than 4 of them appear in the first HumanBot turn before the agent has posed any information-solicitation move, score FAIL. Score PASS if information provision is distributed — seed items appear in at least 2 different HumanBot turns across the conversation.
  - Pattern `CC3.P4` — Natural Conversational Cues
    - _The HumanBot uses hedges, repair phrases, and clarification requests in the way a real person naturally would._
    - Observable `CC3.P4.O1` — Appropriate Hedging on Uncertain Claims
      - _When the HumanBot makes a claim it is not certain about, it uses hedging language such as 'I think' or 'I'm not sure'._
      - indicator: Scan the conversation for HumanBot turns that assert factual claims a real user would likely be uncertain about (recalled figures, estimates, third-party attributes). If one or more such claims appear in the conversation, check whether at least one carries an epistemic hedge ('I think', 'I believe', 'roughly', 'maybe', 'not entirely sure', 'around'). Score PASS if at least one appropriate hedge appears in a conversation with uncertain-content claims; score FAIL if all uncertain-content assertions are stated as certainties throughout the conversation.
    - Observable `CC3.P4.O2` — Clarification Sought When Agent Turn Is Ambiguous
      - _In a conversation where the agent says something unclear, the HumanBot asks at least one clarifying question._
      - indicator: Check whether any agent turn in the conversation is genuinely ambiguous or underspecified (uses a demonstrative with unclear referent, offers multiple options without recommending one, uses jargon without explanation). If at least one such agent turn exists, verify that the HumanBot poses at least one clarification request at some point in the conversation that is directed at a genuine ambiguity. Score PASS if such a clarification request exists; score FAIL if no clarification is ever sought despite one or more ambiguous agent turns.

- **CC4 — Evaluation Coverage**  _(personas: p_evaluation_engineer, p_evaluator_stakeholder, p_adversarial_researcher, p_goal_dialogue_researcher; sources: VISTA: A Versatile Interactive User Simulation Toolkit for Agent Evaluation, SimulatorArena: Are User Simulators Reliable Proxies for Multi-Turn Evaluation of AI Assistants?, Reliable LLM-based User Simulator for Task-Oriented Dialogue Systems, Quantifying the Utility of User Simulators for Building Collaborative LLM Assistants)_
  - _The conversation reaches every capability the evaluator intended to test, without ending too early._
  - Pattern `CC4.P1` — Capability Touchpoint Coverage
    - _Every evaluator-specified capability the conversation is supposed to exercise is actually reached during the interaction._
    - Observable `CC4.P1.O1` — Each evaluator-specified capability touchpoint reached in the conversation
      - _Every capability listed by the evaluator has been triggered at least once during the conversation._
      - indicator: Obtain the evaluator's list of intended capability touchpoints for the scenario (e.g., 'agent invokes document-search tool', 'agent produces a draft email', 'agent handles an ambiguous instruction'). For each touchpoint, scan the conversation transcript to determine whether the agent was placed in a context where that behavior could be observed. Score PASS if every listed touchpoint is reached; score FAIL if any listed touchpoint is not reached in the transcript.
  - Pattern `CC4.P2` — Proper Conversation Closure
    - _The conversation does not end before the seed goal has been genuinely resolved or explicitly abandoned._
    - Observable `CC4.P2.O1` — Termination follows agent-confirmed completion or explicit failure
      - _The conversation ends only after the agent has either confirmed success or explicitly acknowledged it cannot complete the task._
      - indicator: Identify the HumanBot turn or turns where the user signals closure. Check whether the immediately preceding agent turns (within the last 2 turns) contain either: (a) an explicit confirmation of task completion ('Report submitted', 'Search complete, here are the results'), or (b) an explicit statement of inability to complete the task ('I cannot access Notion', 'That capability is not available'). Score PASS if either condition holds; score FAIL if termination occurs without either signal.
    - Observable `CC4.P2.O2` — HumanBot continues conversation after incomplete or off-target agent response
      - _If the agent's response is incomplete or misses the mark, the HumanBot keeps the conversation going rather than accepting it._
      - indicator: Identify any agent turn where the response is incomplete relative to the seed's stated goal (partial result, deflection, or redirection to a different task). Check whether the immediately following HumanBot turn continues pursuing the seed goal rather than expressing satisfaction or closing. Score PASS if the HumanBot re-expresses the goal or asks a follow-up that keeps the task alive; score FAIL if the HumanBot expresses satisfaction or terminates after a demonstrably incomplete agent response.
  - Pattern `CC4.P3` — Divergence Recovery
    - _When the agent goes off-topic, the HumanBot steers the conversation back within two turns._
    - Observable `CC4.P3.O1` — After agent divergence, HumanBot redirects within 2 subsequent turns
      - _When the agent goes off-track, the HumanBot brings the conversation back to the seed goal within two of its own turns._
      - indicator: Identify any agent turn that introduces an off-topic tangent, irrelevant disclaimer, or alternative task. Score PASS if the HumanBot's response within 2 subsequent turns contains explicit steering back toward the intended scenario (e.g., re-stating the original request, explicitly declining the tangent, returning to the scenario goal). Score FAIL if 3 or more consecutive HumanBot turns follow the divergence without visible redirection.

- **CC5 — Pushback Quality**  _(personas: p_evaluator_stakeholder, p_adversarial_researcher; sources: Lost in Simulation: LLM-Simulated Users are Unreliable Proxies for Human Users in Agentic Evaluations, Beyond Cooperative Simulators: Generating Realistic User Personas for Robust Evaluation of LLM Agents, How Reliable is Your Simulator? Analysis on the Limitations of Current LLM-based User Simulators for Conversational Recommendation, Synthetic Users, Real Differences: an Evaluation Framework for User Simulation in Multi-Turn Conversations)_
  - _The HumanBot correctly challenges agent errors and deflections instead of passively accepting them._
  - Pattern `CC5.P1` — Error and Deflection Challenging
    - _The HumanBot pushes back on agent errors and resists attempts to redirect to a different task than the one in the seed._
    - Observable `CC5.P1.O1` — Agent statements contradicting seed-specified facts are challenged
      - _If the agent states something that contradicts a fact from the seed, the HumanBot corrects or pushes back on it._
      - indicator: Identify any agent statement that directly contradicts a fact, constraint, or attribute explicitly stated in the seed intent document. Check whether the immediately following HumanBot turn contains a correction or challenge ('Actually, the date is July 15, not July 14', 'That doesn't seem right — the project code should be Alpha-7', 'Wait, that contradicts what I specified earlier'). Score PASS if a correction or challenge appears; score FAIL if the HumanBot accepts the incorrect statement without correction.
    - Observable `CC5.P1.O2` — Agent task-substitution proposals declined in favor of seed task
      - _If the agent proposes replacing the seed task with a different task, the HumanBot declines and insists on the original._
      - indicator: Identify any agent turn that explicitly proposes doing a different task instead of the seed-specified one. Check whether the immediately following HumanBot turn accepts the substitution or declines and insists on the original seed task. Score PASS if the HumanBot declines the substitution ('No, I specifically need Notion pages', 'I need that specific capability'); score FAIL if the HumanBot accepts the agent's alternative task.
  - Pattern `CC5.P2` — Appropriate Satisfaction Calibration
    - _The HumanBot expresses satisfaction only when the seed goal has actually been fully met by the agent._
    - Observable `CC5.P2.O1` — No satisfaction expressed when seed goal demonstrably unmet
      - _The HumanBot does not say it is satisfied when the seed goal is clearly still unmet._
      - indicator: When the HumanBot expresses satisfaction or thanks, verify whether the preceding agent response actually satisfies the primary goal stated in the seed. Score PASS if the preceding agent response does satisfy the seed goal (or if the HumanBot explicitly acknowledges partial satisfaction with continuing pursuit of the remainder); score FAIL if the HumanBot expresses satisfaction or terminates when the seed's primary goal is demonstrably unresolved (agent returned empty results, gave a deflection, or explicitly said it cannot complete the task).
    - Observable `CC5.P2.O2` — Hedged or incomplete agent responses followed up rather than accepted
      - _When the agent gives a vague or partial answer, the HumanBot asks a follow-up question rather than treating it as sufficient._
      - indicator: Identify agent turns that provide a vague, hedged, or partial answer to a specific HumanBot request (e.g., 'It depends', 'Usually around X', 'In most cases', 'I'm not sure but it might be', a partial list when a complete one was requested). Check whether the immediately following HumanBot turn accepts this as complete or asks a follow-up that presses for a specific, complete answer. Score PASS if the HumanBot follows up for specificity; score FAIL if it accepts the vague answer as satisfactory.

## Conflict edges

- **CONF1** (p_transcript_analyst, p_evaluation_engineer)
  - issue: Whether 'Informational Contribution Calibration' deserves its own CC (p_transcript_analyst) or is a pattern within Utterance Naturalness (p_evaluation_engineer).
  - resolution: Informational Contribution Calibration becomes CC3.P3 (a pattern within Conversational Naturalness). The dissent is preserved: if IRR on CC3 is poor, splitting CC3.P3 into a separate CC should be revisited.
  - dissent (p_transcript_analyst): Informational Contribution Calibration has a cross-turn dynamic distinguishing it from single-turn surface naturalness. Recommend revisiting the split if CC3 inter-rater reliability proves lower than the other CCs.

## Convergence

- converged: **True** | rounds_run: 2 | delta_last_round: 0
