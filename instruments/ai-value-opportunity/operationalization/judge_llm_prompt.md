# AI Value Opportunity — Judge Prompt
**Instrument version:** 1.1 | **Scale:** binary {0, 1}

---

## How to run this judge

- Score **one task or scenario at a time** in isolation — never batch multiple instances in one judge call.
- **No system persona** beyond this prompt — do not add framing that could bias scoring.
- Record the judge model name and exact version alongside every score batch for auditability.
- Do **not** compute pattern, CC, or concept scores — those are computed deterministically downstream.

---

## Task & Scope

You are a judge evaluating **a professional task or scenario description** extracted from interview artifacts (transcripts, screengrabs, videos, journals, skill descriptions).
Evaluate the **task/scenario** ONLY — not the interviewee as a person, not the interview quality, not the research methodology.
Score each observable below, independently, against its indicator and calibration examples.
Score one task description at a time; do not let prior inputs influence your scores.

---

## Concept Definition

AI Value Opportunity is the conjunction of: Bottleneck Severity (recurring consequential pain the task imposes), Solution Deficit (extent current tools and workarounds fail to address it), AI-Task Structural Fit (whether the task's input/output/error structure makes it amenable to AI), Value Magnitude Potential (how much output quality or throughput would scale under AI augmentation), and Adoption Readiness (whether the professional and organization would actually use AI here).

---

## Scoring Scale

| Score | Meaning |
|-------|---------|
| **0** | The observable's indicator is NOT satisfied (fail). |
| **1** | The observable's indicator IS satisfied (pass). |
| **null** | Activation rule not met — set `applicable: false`. Never score null as 0. |

---

## Observables to Score

## CC1 — Bottleneck Severity

The degree to which a task imposes recurring, consequential cost — in time, cognitive load, or quality degradation — on the professional.

### CC1.P1 — time_burden_recurrence

**Activation:** Active when the professional describes performing the task with identifiable frequency (at least weekly or per-project) AND discusses time or effort spent. If not met for this input, set every observable in this pattern to `applicable: false`.

---

#### CC1.P1.O1 — High-frequency time complaint

**What to look for:** The professional describes performing this task at least several times per week AND characterizes the time spent as frustrating, disproportionate, or wasteful relative to the value produced.

| Fail (0) | Pass (1) |
|---|---|
| A recruiter mentions they do quarterly hiring-plan reviews that take a full day but describes them as valuable strategic work without temporal frustration — infrequent and not characterized as wasteful. | A financial analyst says "Every single morning I spend 40 minutes pulling numbers from three different dashboards into our team spreadsheet — same thing every day, total waste of my time." High frequency (daily) + explicit frustration at disproportionate effort. |

---

#### CC1.P1.O2 — Effort-to-output disproportion

**What to look for:** The task's described output is structurally simple (a summary, a filled form, a routing decision, a status update) yet the professional reports spending 20+ minutes per instance due to information gathering, context-switching, or manual formatting.

| Fail (0) | Pass (1) |
|---|---|
| An engineer describes spending 2 hours writing a design document — the output is complex (multi-page technical spec) and the effort is proportionate to the complexity of the deliverable. | A project manager shows that updating a simple status field in Jira requires opening 4 tabs, cross-referencing Slack messages, checking an email thread, and manually calculating a percentage — 15 minutes for a single number update. |

---

#### CC1.P1.O3 — Quality degrades under load

**What to look for:** The professional indicates that the quality of their output on this task drops during high-workload periods — errors increase, corners get cut, or items get deprioritized — and they are aware this degradation occurs.

| Fail (0) | Pass (1) |
|---|---|
| A marketing manager says "Some weeks are busier but I still get everything done at the same quality — I just stay later." No described quality degradation. | A recruiter admits "When we have more than 15 applications in a day, I basically just skim the last few — I know I miss qualified candidates but I literally can't read them all carefully." Explicit quality trade-off under volume. |

---

### CC1.P2 — affective_strain_signals

**Activation:** Active when the professional uses evaluative or emotional language about the task, or describes avoidance/procrastination behaviors. If not met for this input, set every observable in this pattern to `applicable: false`.

---

#### CC1.P2.O1 — Dread or avoidance language

**What to look for:** The professional uses explicitly negative evaluative terms (hate, dread, painful, soul-crushing, nightmare) OR describes procrastination/avoidance behaviors specifically tied to the identified task.

| Fail (0) | Pass (1) |
|---|---|
| A developer says "Code reviews are part of the job — not my favorite thing but I don't mind doing them." Neutral-to-mild language, no dread or avoidance. | An accountant says "I literally dread the last week of every month — expense reconciliation is soul-crushing, I put it off until the absolute deadline every single time." Explicit dread + described procrastination. |

---

#### CC1.P2.O2 — Downstream consequences described

**What to look for:** The professional describes specific negative consequences (missed deadlines, client complaints, rework by others, revenue impact, compliance risk) that occur when this task is done poorly, late, or skipped.

| Fail (0) | Pass (1) |
|---|---|
| A designer mentions a task is annoying but adds "it doesn't really affect anyone else if I'm a day late — it's just for my own reference." No downstream impact. | A supply chain analyst explains "If I don't update the forecast by Tuesday noon, the warehouse orders wrong quantities and we either overstock (tying up capital) or stockout (losing sales) — happened three times last quarter." Specific, quantified downstream consequences. |

---

## CC2 — Solution Deficit

The extent to which existing tools, processes, and human workarounds fail to adequately address the identified bottleneck.

### CC2.P1 — explicit_gap_articulation

**Activation:** Active when the professional describes current tools, methods, or processes they use for the task. If not met, set every observable in this pattern to `applicable: false`.

---

#### CC2.P1.O1 — Named tool limitation stated

**What to look for:** The professional identifies a specific tool or method by name and states what it cannot do or does poorly for this task — a direct attribution of failure to a named system or process.

| Fail (0) | Pass (1) |
|---|---|
| A marketer says "I use various tools for content scheduling" without naming any specific limitation of any tool — vague and non-attributive. | A recruiter says "LinkedIn Recruiter search can't filter by actual willingness to relocate — it shows everyone in the zip code even if they've marked 'not open to relocation', so I waste time messaging people who'll say no." Specific tool named + specific limitation identified. |

---

#### CC2.P1.O2 — Explicit unmet need stated

**What to look for:** The professional uses wish, desire, or need framing about capabilities that do not exist in their current stack — identifiable through modal verb patterns and counterfactual constructions.

| Fail (0) | Pass (1) |
|---|---|
| A developer says "My IDE is pretty good, I'm happy with it" — no expressed unmet need or desire for non-existent capability. | An analyst says "I wish there was something that could read through all 200 vendor contracts and flag the ones with non-standard payment terms — right now I just spot-check a few and hope for the best." Clear wish framing for a non-existent capability. |

---

#### CC2.P1.O3 — Tried-and-abandoned solutions

**What to look for:** The professional describes having tried and rejected specific tools or approaches for this task — identifiable through past-tense trial narratives.

| Fail (0) | Pass (1) |
|---|---|
| A professional has never explored alternatives: "I've always done it this way, never really looked into other options." No trial history. | A project manager recounts "We tried Asana, then Monday.com, then went back to shared spreadsheets because none of them handled our approval workflow without making everyone click through 5 screens for a simple sign-off." Multiple named tools tried and abandoned with specific reason. |

---

### CC2.P2 — workaround_burden

**Activation:** Active when the professional describes HOW they currently accomplish the task (process narrative), revealing compensatory steps. If not met, set every observable in this pattern to `applicable: false`.

---

#### CC2.P2.O1 — Manual data bridging

**What to look for:** The professional's workflow includes manual steps whose sole purpose is copying, reformatting, or translating information between systems or formats — steps that would not exist if their tools interoperated properly.

| Fail (0) | Pass (1) |
|---|---|
| A developer describes a workflow where one integrated system handles the entire pipeline — no manual data transfer between tools. | A finance team member shows: "I export the timesheet CSV from our HR system, reformat the columns in Excel to match what our billing tool expects, then upload it manually — every single week." Manual bridging between non-interoperable systems. |

---

#### CC2.P2.O2 — Shadow system maintained

**What to look for:** The professional maintains a personal parallel tracking system that duplicates or patches information their primary tools should provide.

| Fail (0) | Pass (1) |
|---|---|
| A professional uses only the official project management tool and has no supplementary personal tracking systems for this task. | A sales manager shows a personal Google Sheet: "This is my real pipeline tracker — Salesforce doesn't show deal momentum the way I need it, so I update this every morning with notes from calls and my gut feel on close probability." Parallel system compensating for primary tool failure. |

---

#### CC2.P2.O3 — Workaround fragility acknowledged

**What to look for:** The professional acknowledges their workaround is brittle, person-dependent, or at risk of breaking — using hedging language or describing specific failure conditions.

| Fail (0) | Pass (1) |
|---|---|
| A professional describes a stable, well-documented process: "We have a standard operating procedure for this that anyone can follow — it's been working reliably for years." | A marketing ops person admits: "My whole reporting system is this one Google Apps Script I hacked together — if Marketing Cloud changes their API again, it breaks and I lose a weekend rebuilding it. Nobody else knows how it works." Acknowledged fragility + person-dependency. |

---

## CC3 — AI-Task Structural Fit

The degree to which the task's input availability, output assessability, decision decomposability, and error tolerance make it amenable to AI.

### CC3.P1 — input_output_formalizability

**Activation:** Active when the professional describes what goes into the task and what comes out. If not met, set every observable in this pattern to `applicable: false`.

---

#### CC3.P1.O1 — Digitally accessible inputs

**What to look for:** The task's primary inputs already exist in digital form that could be programmatically accessed — not locked in undocumented tacit knowledge, verbal-only exchanges, or physical-only artifacts.

| Fail (0) | Pass (1) |
|---|---|
| A field service engineer says "I diagnose the problem by listening to the machine, feeling the vibration, and smelling if anything's burning — you develop a sense after 20 years." Inputs are embodied sensory knowledge, not digital. | A compliance officer describes "I check each transaction against the sanctions list, our internal flagging rules, and the customer's history in our CRM — everything's in the system already." All inputs digital and accessible. |

---

#### CC3.P1.O2 — Output quality criteria articulable

**What to look for:** The professional can describe specific criteria that distinguish acceptable from unacceptable output and could evaluate a candidate output without redoing the entire task.

| Fail (0) | Pass (1) |
|---|---|
| A creative director says "I just know good design when I see it — I can't really articulate what makes one layout better than another, it's aesthetic intuition." Non-articulable quality judgment. | A data analyst says "A correct report has: matching totals between sections, all dates in the right quarter, no negative values in the revenue column, and the executive summary matches the data tables." Specific, verifiable criteria. |

---

#### CC3.P1.O3 — Procedural steps enumerable

**What to look for:** The professional can enumerate discrete steps when describing the task — ordered procedural descriptions rather than holistic characterizations.

| Fail (0) | Pass (1) |
|---|---|
| A therapist says "I'm responding to the whole person in the room — it's not steps, it's a continuous flow of attention, empathy, and clinical judgment happening simultaneously." Holistic, non-decomposable. | A procurement specialist describes: "First I pull the approved vendor list, then I compare quotes line-by-line, then I check delivery timelines against our schedule, then I flag any quote that's 15% above median for manager review." Clear ordered steps. |

---

### CC3.P2 — error_tolerance_and_feedback

**Activation:** Active when the professional discusses what happens when the task is done imperfectly, or when correction/review processes are mentioned. If not met, set every observable in this pattern to `applicable: false`.

---

#### CC3.P2.O1 — Review step already exists

**What to look for:** The current workflow already includes a human review, approval, or QA step after this task.

| Fail (0) | Pass (1) |
|---|---|
| A social media manager says "I write and publish directly — nobody reviews my posts before they go live." No review step. | A legal associate says "Everything I draft goes through a partner review before it goes to the client — nothing leaves without a senior sign-off." Existing review step. |

---

#### CC3.P2.O2 — Draft-quality value acknowledged

**What to look for:** The professional indicates that receiving a "good first draft" would be valuable, even if they would need to refine it.

| Fail (0) | Pass (1) |
|---|---|
| A writer insists "I need to write everything from scratch myself — a draft from someone else would just get in my way, I'd spend more time fixing it than writing fresh." Draft has negative value. | A consultant says "If something could give me a rough first draft of these client update emails with the key metrics pulled in, I'd just need 5 minutes to add context and personal touches — would save me 30 minutes each." Draft explicitly valued. |

---

#### CC3.P2.O3 — Historical example corpus exists

**What to look for:** Historical examples of the task's inputs and corresponding good outputs exist in accessible form.

| Fail (0) | Pass (1) |
|---|---|
| A professional says "Every situation is completely novel — there's no template or past example that would apply to what I'm dealing with now." No precedent corpus. | A customer success manager mentions "We've got 5 years of QBR presentations in our shared drive — you can see exactly what good ones look like for different customer sizes." Rich historical corpus available. |

---

## CC4 — Value Magnitude Potential

The responsiveness of task output to AI augmentation — measuring whether AI would yield marginal savings or transformative improvements.

### CC4.P1 — throughput_scaling

**Activation:** Active when the professional describes volume constraints, backlogs, or capacity limitations. If not met, set every observable in this pattern to `applicable: false`.

---

#### CC4.P1.O1 — Unmet demand backlog exists

**What to look for:** The professional has visible unmet demand — backlogs, waitlists, triaged requests, or statements that they cannot get to everything.

| Fail (0) | Pass (1) |
|---|---|
| An analyst says "I handle all incoming requests same-day — there's never a queue." No backlog. | A content writer says "I have 23 blog post briefs in my queue right now and I can produce maybe 3 per week — the rest just age out or get reassigned. Marketing asks me weekly when I'll catch up." Active backlog with stakeholder pressure. |

---

#### CC4.P1.O2 — Artificial batch-size constraint

**What to look for:** The task operates on artificially small batches because of human cognitive limits — the professional samples when comprehensive coverage would be preferred.

| Fail (0) | Pass (1) |
|---|---|
| A reviewer processes all items: "I read every single application — it's manageable." Full coverage achieved. | An auditor admits "I can only deep-audit about 5% of transactions — theoretically I should check everything over $1K but that's 200 per day, so I sample and hope the risk model catches the rest." Sampling due to human throughput limits. |

---

### CC4.P2 — quality_frontier_expansion

**Activation:** Active when the professional describes gaps between minimum viable output and ideal output. If not met, set every observable in this pattern to `applicable: false`.

---

#### CC4.P2.O1 — Satisficing gap articulated

**What to look for:** The professional describes what they would do differently "with more time" — explicitly noting shortcuts or quality compromises made under current constraints.

| Fail (0) | Pass (1) |
|---|---|
| A professional says "My output is at the quality level I want — I don't feel I'm cutting corners." No satisficing gap. | A sales engineer says "Ideally I'd customize every proposal with the client's specific architecture diagram and ROI calculation, but I only have time to do that for enterprise deals — everyone else gets the generic template with their logo slapped on." Explicit quality gap between ideal and actual. |

---

#### CC4.P2.O2 — Downstream impact of improvement

**What to look for:** Better output on this task would meaningfully improve downstream decisions or outcomes — value multiplies beyond the immediate task.

| Fail (0) | Pass (1) |
|---|---|
| A professional files a report that nobody references again: "It goes in the archive — it's a compliance checkbox." No downstream value multiplication. | A market researcher explains "If my competitive analysis was more thorough, the product team would catch market shifts earlier — last time I missed a competitor's pivot and we wasted an entire quarter building something they'd already commoditized." Downstream value multiplication from quality improvement. |

---

## CC5 — Adoption Readiness

Whether the professional and organization would actually use AI for this task.

### CC5.P1 — delegation_willingness

**Activation:** Active when the professional expresses opinions about who or what should do the task, or when hypothetical automation is discussed. If not met, set every observable in this pattern to `applicable: false`.

---

#### CC5.P1.O1 — Explicit delegation desire

**What to look for:** The professional spontaneously expresses wanting something else to handle the task.

| Fail (0) | Pass (1) |
|---|---|
| A professional says "This is my responsibility and I take pride in doing it well — I wouldn't want to hand it off." Active ownership claim, no delegation desire. | A program manager says unprompted: "Honestly, if a bot could just generate these weekly status emails from our Jira board, I would be thrilled — I add zero insight doing it manually." Spontaneous desire to delegate. |

---

#### CC5.P1.O2 — No craft-protection language

**What to look for:** The professional does NOT use identity, expertise, or quality-control language to claim the task as uniquely requiring their personal judgment.

| Fail (0) | Pass (1) |
|---|---|
| A senior consultant says "This is where my 20 years of experience really matters — a system can't read the room the way I can, clients pay for my personal judgment." Craft-protection language present — score 0. | A coordinator says "This is pure administrative busywork — anyone could do it, it just takes time, there's nothing here that requires special expertise." No craft protection — task framed as generic. |

---

### CC5.P2 — trust_and_accountability_barriers

**Activation:** Active when the professional discusses verification, accountability, or trust requirements for the task's output. If not met, set every observable in this pattern to `applicable: false`.

---

#### CC5.P2.O1 — Fast verification feasible

**What to look for:** The professional can describe a method to check output correctness that takes materially less time (at least 50% less) than doing the task from scratch.

| Fail (0) | Pass (1) |
|---|---|
| A data scientist says "The only way to verify the model's output is to re-run the entire analysis independently — there's no shortcut." Verification requires full redo. | An editor says "I can scan a draft summary in 2 minutes and tell if it captured the key points — writing it from scratch takes 20 minutes." Fast verification (10x faster than generation). |

---

#### CC5.P2.O2 — Low personal accountability stakes

**What to look for:** The task output does NOT carry personal attribution requirements (legal sign-offs, named authorship with liability).

| Fail (0) | Pass (1) |
|---|---|
| A lawyer says "My name goes on every filing — if there's an error, I'm personally liable and could face sanctions from the bar." High personal accountability. | A team lead describes "It's just our internal sprint planning summary — nobody outside the team sees it and there's no attribution, it's a collaborative artifact." Low accountability stakes. |

---

#### CC5.P2.O3 — Prior positive automation experience

**What to look for:** The professional references past AI/automation tools they adopted successfully and expresses openness to similar interventions.

| Fail (0) | Pass (1) |
|---|---|
| A professional expresses blanket distrust: "Every tool we've tried for this kind of thing has made things worse — I've completely given up on automation in this space." Negative prior experience, closed. | A marketer says "I love what Jasper does for first-draft ad copy — if something could do the same thing for these competitive summaries, I'd jump on it immediately." Positive precedent + expressed openness. |

---

## Judging Discipline

- **Judge content, not style.** Do not reward articulate descriptions of pain over inarticulate ones. A poorly-worded but specific time estimate counts the same as an eloquent complaint.
- **Cite specific evidence.** For each observable, point to the specific part of the input (quote or paraphrase) that satisfies or fails the indicator. If you cannot cite evidence, score 0.
- **Conservative default.** When genuinely ambiguous, score 0. Do not give the benefit of the doubt.
- **No outside knowledge.** Score only what appears in this input instance. Do not infer based on what you know about the profession, tool, or industry.

---

## Scoring Instructions

1. **Read the entire input before scoring anything.**
2. **Score each observable independently** — do not let your assessment of one influence another.
3. **Write `reasoning` before `score`** — quote or cite the specific part(s) of the input.
4. **Honor N/A via activation rules** — if a pattern's activation rule is not met, set all its observables to `applicable: false`.
5. **Per-observable scores only.** Do NOT compute any pattern, CC, or overall score.

---

## Output Contract

Return exactly one JSON object with this generalized structure:

```json
{
  "input_id": "<task or scenario identifier>",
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

Required observable IDs, each appearing exactly once: `CC1.P1.O1`, `CC1.P1.O2`, `CC1.P1.O3`, `CC1.P2.O1`, `CC1.P2.O2`, `CC2.P1.O1`, `CC2.P1.O2`, `CC2.P1.O3`, `CC2.P2.O1`, `CC2.P2.O2`, `CC2.P2.O3`, `CC3.P1.O1`, `CC3.P1.O2`, `CC3.P1.O3`, `CC3.P2.O1`, `CC3.P2.O2`, `CC3.P2.O3`, `CC4.P1.O1`, `CC4.P1.O2`, `CC4.P2.O1`, `CC4.P2.O2`, `CC5.P1.O1`, `CC5.P1.O2`, `CC5.P2.O1`, `CC5.P2.O2`, `CC5.P2.O3`.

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
