# Aggregation Spec — M365 Copilot Agent Connector Conversation Quality

> Derived view of the `aggregation` block in `concept_spec.json`. Script-generated (no LLM judgment); the runtime math lives in `aggregate.py`. LaTeX renders via MathJax.

**Design rationale.** S3c Aggregation Design: The five CCs split into two validity-critical CCs (CC1 Tool Usage Quality and CC2 Response Grounding) and three quality-enhancing CCs (CC3 Multi-turn Coherence, CC4 Presentation, CC5 Performance). A near-zero CC1 or CC2 score means the measurement is built on broken connector calls or hallucinated responses respectively — the overall concept score would be misleading without differential downweighting. CC1 and CC2 receive weight=2.0 at cc_to_concept; CC3/CC4/CC5 receive weight=1.0, producing effective weights of 2/7, 2/7, 1/7, 1/7, 1/7. Within CC4 (Conversational Presentation Quality), P1 (Response Completeness) is the terminal criterion — completeness is what users care about most, and the other three patterns (formatting, citations, follow-ups) exist to enhance a complete response. CC4.P1 receives weight=2.0 in the CC4 pattern_to_cc node_override. Arithmetic mean is retained at observable_to_pattern (binary leaves, so continuous operators are illegal there). Diagnostic check: rejecting a conjunctive gate (too severe for a 5-CC composite) is independent of choosing differential weights — these are orthogonal decisions. No ratio, product, F-beta, or non-monotonic formula is needed; the library operators suffice.

Leaves are scored by the judge (binary {0,1} by default, or 3-point {0,0.5,1} where an observable is `graded`). Every rollup is over **applicable** children only (N/A excluded, never scored 0).

## Observable → Pattern — `arithmetic_mean`

$$
s_{P} = \frac{1}{\lvert A\rvert} \sum_{i \in A} s_{o}_i
$$

**Rationale.** Leaf observables are binary {0,1}; arithmetic mean across observables within a pattern gives the pattern's pass rate.

## Pattern → CC — `arithmetic_mean`

$$
s_{CC} = \frac{1}{\lvert A\rvert} \sum_{i \in A} s_{P}_i
$$

**Rationale.** Default equal-weight arithmetic mean across patterns within each CC. S3c may override for CCs where one pattern is the terminal criterion (e.g., if tool selection correctness should weight more than error recovery within CC1).

## CC → Concept — `weighted_mean`

$$
s_{\text{concept}} = \frac{\sum_i w_i\, s_{CC}_i}{\sum_i w_i}
$$

**Rationale.** Weighted mean by per-CC weight fields: CC1 and CC2 at 2.0 (validity-critical — near-zero on either means the conversation's connector integration or response grounding is broken, making all other dimension scores unreliable); CC3, CC4, CC5 at 1.0 (quality-enhancing — near-zero degrades quality but the measurement remains interpretable). Effective weights: CC1=2/7, CC2=2/7, CC3=1/7, CC4=1/7, CC5=1/7.

## Node overrides

- `CC4` at **pattern_to_cc** → `weighted_mean` — Within CC4 (Conversational Presentation Quality), CC4.P1 (Response Completeness) is the terminal criterion — it measures whether the response addressed the user's question, which is what users care about most. CC4.P2 (Formatting), CC4.P3 (Citation Presentation), and CC4.P4 (Follow-up Suggestions) enhance a complete response but cannot compensate for one that failed to answer the question. Weight=2.0 on P1 vs. 1.0 on P2/P3/P4 reflects this primary-pattern relationship. Effective pattern weights within CC4: P1=2/5, P2=1/5, P3=1/5, P4=1/5.
