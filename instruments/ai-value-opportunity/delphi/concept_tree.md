# Concept Tree — AI Value Opportunity

> Derived view of `concept_spec.json`. Script-generated, no LLM judgment.
> Edges shown (`conflict`/`dissent`) are descriptive and do NOT affect scoring.

**Systematized definition**

> AI Value Opportunity is the conjunction of: Bottleneck Severity (recurring consequential pain the task imposes), Solution Deficit (extent current tools and workarounds fail to address it), AI-Task Structural Fit (whether the task's input/output/error structure makes it amenable to AI), Value Magnitude Potential (how much output quality or throughput would scale under AI augmentation), and Adoption Readiness (whether the professional and organization would actually use AI here).

**Aggregation** — leaves scored binary {0,1} by default (optional per-observable 3-point override); pattern → cc → concept are each a mean over APPLICABLE children (N/A children excluded, never scored 0). Optional CC-level weight and optional node-level critical cap are off by default. The concept score is always emitted with a per-CC profile. Computed by aggregate.py (deterministic, no LLM).

## Tree diagram

```mermaid
flowchart LR
  CONCEPT["AI Value Opportunity"]
  CC1["CC1 · Bottleneck Severity"]
  CONCEPT --> CC1
  CC1_P1["CC1.P1 time_burden_recurrence"]
  CC1 --> CC1_P1
  CC1_P1_O1(["High-frequency time complaint" ])
  CC1_P1 --> CC1_P1_O1
  CC1_P1_O2(["Effort-to-output disproportion" ])
  CC1_P1 --> CC1_P1_O2
  CC1_P1_O3(["Quality degrades under load" ])
  CC1_P1 --> CC1_P1_O3
  CC1_P2["CC1.P2 affective_strain_signals"]
  CC1 --> CC1_P2
  CC1_P2_O1(["Dread or avoidance language" ])
  CC1_P2 --> CC1_P2_O1
  CC1_P2_O2(["Downstream consequences described" ])
  CC1_P2 --> CC1_P2_O2
  CC2["CC2 · Solution Deficit"]
  CONCEPT --> CC2
  CC2_P1["CC2.P1 explicit_gap_articulation"]
  CC2 --> CC2_P1
  CC2_P1_O1(["Named tool limitation stated" ])
  CC2_P1 --> CC2_P1_O1
  CC2_P1_O2(["Explicit unmet need stated" ])
  CC2_P1 --> CC2_P1_O2
  CC2_P1_O3(["Tried-and-abandoned solutions" ])
  CC2_P1 --> CC2_P1_O3
  CC2_P2["CC2.P2 workaround_burden"]
  CC2 --> CC2_P2
  CC2_P2_O1(["Manual data bridging" ])
  CC2_P2 --> CC2_P2_O1
  CC2_P2_O2(["Shadow system maintained" ])
  CC2_P2 --> CC2_P2_O2
  CC2_P2_O3(["Workaround fragility acknowledged" ])
  CC2_P2 --> CC2_P2_O3
  CC3["CC3 · AI-Task Structural Fit"]
  CONCEPT --> CC3
  CC3_P1["CC3.P1 input_output_formalizability"]
  CC3 --> CC3_P1
  CC3_P1_O1(["Digitally accessible inputs" ])
  CC3_P1 --> CC3_P1_O1
  CC3_P1_O2(["Output quality criteria articulable" ])
  CC3_P1 --> CC3_P1_O2
  CC3_P1_O3(["Procedural steps enumerable" ])
  CC3_P1 --> CC3_P1_O3
  CC3_P2["CC3.P2 error_tolerance_and_feedback"]
  CC3 --> CC3_P2
  CC3_P2_O1(["Review step already exists" ])
  CC3_P2 --> CC3_P2_O1
  CC3_P2_O2(["Draft-quality value acknowledged" ])
  CC3_P2 --> CC3_P2_O2
  CC3_P2_O3(["Historical example corpus exists" ])
  CC3_P2 --> CC3_P2_O3
  CC4["CC4 · Value Magnitude Potential"]
  CONCEPT --> CC4
  CC4_P1["CC4.P1 throughput_scaling"]
  CC4 --> CC4_P1
  CC4_P1_O1(["Unmet demand backlog exists" ])
  CC4_P1 --> CC4_P1_O1
  CC4_P1_O2(["Artificial batch-size constraint" ])
  CC4_P1 --> CC4_P1_O2
  CC4_P2["CC4.P2 quality_frontier_expansion"]
  CC4 --> CC4_P2
  CC4_P2_O1(["Satisficing gap articulated" ])
  CC4_P2 --> CC4_P2_O1
  CC4_P2_O2(["Downstream impact of improvement" ])
  CC4_P2 --> CC4_P2_O2
  CC5["CC5 · Adoption Readiness"]
  CONCEPT --> CC5
  CC5_P1["CC5.P1 delegation_willingness"]
  CC5 --> CC5_P1
  CC5_P1_O1(["Explicit delegation desire" ])
  CC5_P1 --> CC5_P1_O1
  CC5_P1_O2(["No craft-protection language" ])
  CC5_P1 --> CC5_P1_O2
  CC5_P2["CC5.P2 trust_and_accountability_barriers"]
  CC5 --> CC5_P2
  CC5_P2_O1(["Fast verification feasible" ])
  CC5_P2 --> CC5_P2_O1
  CC5_P2_O2(["Low personal accountability stakes" ])
  CC5_P2 --> CC5_P2_O2
  CC5_P2_O3(["Prior positive automation experience" ])
  CC5_P2 --> CC5_P2_O3
  CONF1{{"CONF1 · The survey methodologist proposed meta-level measurement validity CCs…"}}
  CONCEPT -. conflict .-> CONF1
  CONF2{{"CONF2 · The automation skeptic proposed 'Pain Authenticity' as a separate CC…"}}
  CONCEPT -. conflict .-> CONF2
```

## Constituent concepts (5)

- **CC1 — Bottleneck Severity**  _(personas: ai_product_strategist, psychometrician, qualitative_researcher, knowledge_worker, service_designer; sources: AI for bureaucratic productivity: Measuring the potential of AI to help automate 143 million UK government transactions)_
  - Pattern `CC1.P1` — time_burden_recurrence
    - Observable `CC1.P1.O1` — High-frequency time complaint
      - indicator: The professional describes performing this task at least several times per week AND characterizes the time spent as frustrating, disproportionate, or wasteful relative to the value produced.
    - Observable `CC1.P1.O2` — Effort-to-output disproportion
      - indicator: The task's described output is structurally simple (a summary, a filled form, a routing decision, a status update) yet the professional reports spending 20+ minutes per instance due to information gathering, context-switching, or manual formatting.
    - Observable `CC1.P1.O3` — Quality degrades under load
      - indicator: The professional indicates that the quality of their output on this task drops during high-workload periods — errors increase, corners get cut, or items get deprioritized — and they are aware this degradation occurs.
  - Pattern `CC1.P2` — affective_strain_signals
    - Observable `CC1.P2.O1` — Dread or avoidance language
      - indicator: The professional uses explicitly negative evaluative terms (hate, dread, painful, soul-crushing, nightmare) OR describes procrastination/avoidance behaviors specifically tied to the identified task.
    - Observable `CC1.P2.O2` — Downstream consequences described
      - indicator: The professional describes specific negative consequences (missed deadlines, client complaints, rework by others, revenue impact, compliance risk) that occur when this task is done poorly, late, or skipped.

- **CC2 — Solution Deficit**  _(personas: ai_product_strategist, psychometrician, qualitative_researcher, knowledge_worker, service_designer; sources: Future of Work with AI Agents: Auditing Automation and Augmentation Potential across the U.S. Workforce)_
  - Pattern `CC2.P1` — explicit_gap_articulation
    - Observable `CC2.P1.O1` — Named tool limitation stated
      - indicator: The professional identifies a specific tool or method by name and states what it cannot do or does poorly for this task — a direct attribution of failure to a named system or process.
    - Observable `CC2.P1.O2` — Explicit unmet need stated
      - indicator: The professional uses wish, desire, or need framing about capabilities that do not exist in their current stack — identifiable through modal verb patterns and counterfactual constructions ('I wish I could...', 'what I really need is...', 'if only there were a way to...').
    - Observable `CC2.P1.O3` — Tried-and-abandoned solutions
      - indicator: The professional describes having tried and rejected specific tools or approaches for this task — identifiable through past-tense trial narratives ('I tried X but...', 'we evaluated Y and gave up because...').
  - Pattern `CC2.P2` — workaround_burden
    - Observable `CC2.P2.O1` — Manual data bridging
      - indicator: The professional's workflow includes manual steps whose sole purpose is copying, reformatting, or translating information between systems or formats — steps that would not exist if their tools interoperated properly.
    - Observable `CC2.P2.O2` — Shadow system maintained
      - indicator: The professional maintains a personal parallel tracking system (spreadsheet, notebook, document, side-channel) that duplicates or patches information their primary tools should provide.
    - Observable `CC2.P2.O3` — Workaround fragility acknowledged
      - indicator: The professional acknowledges their workaround is brittle, person-dependent, or at risk of breaking — using hedging language ('I know this is janky', 'if I'm out sick nobody knows how') or describing specific failure conditions.

- **CC3 — AI-Task Structural Fit**  _(personas: ai_product_strategist, psychometrician, qualitative_researcher, labor_economist; sources: Agentic AI and Occupational Displacement: A Multi-Regional Task Exposure Analysis of Emerging Labor Market Disruption, The Future of Employment Revisited: How Model Selection Determines Automation Forecasts)_
  - Pattern `CC3.P1` — input_output_formalizability
    - Observable `CC3.P1.O1` — Digitally accessible inputs
      - indicator: The task's primary inputs (documents, data, prior communications, specifications) already exist in digital form that could be programmatically accessed — not locked in undocumented tacit knowledge, verbal-only exchanges, or physical-only artifacts.
    - Observable `CC3.P1.O2` — Output quality criteria articulable
      - indicator: The professional can describe specific, articulable criteria that distinguish acceptable from unacceptable output for this task — they could evaluate a candidate output against these criteria without needing to redo the entire task themselves.
    - Observable `CC3.P1.O3` — Procedural steps enumerable
      - indicator: The professional can and does enumerate discrete steps when describing the task — the transcript contains ordered procedural descriptions ('first I... then I... then I...') rather than holistic characterizations ('I just kind of figure it out').
  - Pattern `CC3.P2` — error_tolerance_and_feedback
    - Observable `CC3.P2.O1` — Review step already exists
      - indicator: The current workflow already includes a human review, approval, or QA step after this task — indicating the organization operates with the assumption that initial output may need correction.
    - Observable `CC3.P2.O2` — Draft-quality value acknowledged
      - indicator: The professional indicates that receiving a 'good first draft' or 'starting point' for this task would be valuable, even if they would need to edit or refine it before it is final.
    - Observable `CC3.P2.O3` — Historical example corpus exists
      - indicator: Historical examples of the task's inputs and corresponding good outputs exist in accessible form (email archives, past reports, completed forms, resolved tickets) that demonstrate the pattern of correct execution.

- **CC4 — Value Magnitude Potential**  _(personas: labor_economist, ai_product_strategist, service_designer; sources: Agentic AI and Occupational Displacement: A Multi-Regional Task Exposure Analysis of Emerging Labor Market Disruption)_
  - Pattern `CC4.P1` — throughput_scaling
    - Observable `CC4.P1.O1` — Unmet demand backlog exists
      - indicator: The professional has visible unmet demand for the task's output — backlogs, waitlists, triaged requests, or statements that they cannot get to everything and must prioritize or decline work.
    - Observable `CC4.P1.O2` — Artificial batch-size constraint
      - indicator: The task currently operates on artificially small batches due to human cognitive limits — the professional reviews a sample when comprehensive analysis would be preferred, or processes fewer items than ideally needed.
  - Pattern `CC4.P2` — quality_frontier_expansion
    - Observable `CC4.P2.O1` — Satisficing gap articulated
      - indicator: The professional articulates a gap between their minimum viable output and their ideal output — describing what they would do differently 'with more time' and explicitly noting shortcuts or quality compromises they currently make.
    - Observable `CC4.P2.O2` — Downstream impact of improvement
      - indicator: The professional describes how better output on this task would meaningfully improve downstream decisions, processes, or outcomes — the value multiplies beyond the immediate task.

- **CC5 — Adoption Readiness**  _(personas: knowledge_worker, automation_skeptic, ai_product_strategist; sources: Future of Work with AI Agents: Auditing Automation and Augmentation Potential across the U.S. Workforce)_
  - Pattern `CC5.P1` — delegation_willingness
    - Observable `CC5.P1.O1` — Explicit delegation desire
      - indicator: The professional spontaneously expresses wanting something or someone else to handle the task — statements like 'I wish I never had to touch this again', 'this should be automated', or 'why am I the one doing this?'
    - Observable `CC5.P1.O2` — No craft-protection language
      - indicator: The professional does NOT use identity, expertise, or quality-control language to claim the task as uniquely requiring their personal judgment — absence of phrases like 'that requires my expertise', 'a machine can't understand the nuance', 'I need to do this myself'.
  - Pattern `CC5.P2` — trust_and_accountability_barriers
    - Observable `CC5.P2.O1` — Fast verification feasible
      - indicator: The professional can describe a method to check whether output for this task is correct that would take materially less time (at least 50% less) than performing the task from scratch — verification does not require redoing the work.
    - Observable `CC5.P2.O2` — Low personal accountability stakes
      - indicator: The task output does NOT feed into decisions where personal attribution of who produced it matters (legal sign-offs, client-facing deliverables with named authors, compliance filings with individual accountability).
    - Observable `CC5.P2.O3` — Prior positive automation experience
      - indicator: The professional references past automation or AI tools they adopted successfully and expresses openness to similar interventions — demonstrating they have a mental model of acceptable AI assistance.

## Conflict edges

- **CONF1** (survey_methodologist, qualitative_researcher)
  - issue: The survey methodologist proposed meta-level measurement validity CCs (signal integrity, anchoring clarity, calibration grounding) as constituent concepts of AI Value Opportunity itself. The qualitative researcher implicitly treats these as methodological concerns external to the construct — their CCs focus on what can be coded from artifacts, not on whether responses are valid.
  - resolution: Survey methodologist's CCs are documented as methodological guidance (informing survey design and coding protocol) but not included as CCs in the concept spec. Their insights about strategic responding, anchoring, and calibration are captured as warnings in the judge's anti-bias guardrails.
  - dissent (survey_methodologist): Measurement validity should be part of the construct — a score is meaningless without knowing whether the signal is trustworthy. Proposed 'Solution Dissatisfaction Signal Integrity' and 'Automation Candidacy Grounding' as explicit CCs that discount for response bias.
- **CONF2** (automation_skeptic, ai_product_strategist)
  - issue: The automation skeptic proposed 'Pain Authenticity' as a separate CC (discounting inflated pain reports). The product strategist treats pain measurement as straightforwardly valid if corroborated by behavioral evidence (workarounds, time estimates).
  - resolution: Pain Authenticity is not a separate CC. Instead, CC1 (Bottleneck Severity) includes both affect-based observables (stated pain) and behavior-based observables (quality degradation, effort-output disproportion) — requiring corroboration for the pattern to score high overall.
  - dissent (automation_skeptic): Pain authenticity needs explicit scoring because behavioral corroboration doesn't catch all inflation — respondents can perform workarounds for the interviewer, and social desirability bias affects behavioral descriptions too. A separate CC would force judges to actively look for authenticity red flags.

## Convergence

- converged: **True** | rounds_run: 2 | delta_last_round: 0
