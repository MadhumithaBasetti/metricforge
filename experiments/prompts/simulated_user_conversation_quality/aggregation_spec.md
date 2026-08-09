# Aggregation Spec — Simulated User Conversation Quality

> Derived view of the `aggregation` block in `concept_spec.json`. Script-generated (no LLM judgment); the runtime math lives in `aggregate.py`. LaTeX renders via MathJax.

**Design rationale.** S3c review confirms the arithmetic-mean default at all levels. The concept shape is COMPENSATORY: all five CCs represent independently diagnosable failure modes, none is a strict prerequisite for the others, and no single CC is so dominant that it should drag the concept score to near-zero when alone is weak. The key S3c check was whether CC1 (Seed Alignment) should gate the remaining CCs (conjunctive_gate or geometric_mean at CC→concept, since an evaluation that tests the wrong thing is completely invalid regardless of naturalness or coverage). This was rejected: a strategy with partial seed alignment still produces partially valid evaluation data that practitioners can interpret with caution; making CC1 a hard gate would cause all-zero concept scores for a large class of strategies that are imperfect but informative. Equal-weight arithmetic mean at CC→concept is honest about the compensatory structure. Observable→pattern uses arithmetic_mean (binary-safe, appropriate for averaging independent binary checks within a pattern). Pattern→CC uses arithmetic_mean (patterns are non-redundant facets of the same CC dimension; compensatory mean is appropriate). CC→concept uses weighted_mean with default weight 1.0 per CC (equal weighting — no a priori case for differential CC importance). No node_overrides warranted: the five CCs are sufficiently homogeneous in their role as independent quality dimensions that uniform treatment is correct.

Leaves are scored by the judge (binary {0,1} by default, or 3-point {0,0.5,1} where an observable is `graded`). Every rollup is over **applicable** children only (N/A excluded, never scored 0).

## Observable → Pattern — `arithmetic_mean`

$$
s_{P} = \frac{1}{\lvert A\rvert} \sum_{i \in A} s_{o}_i
$$

**Rationale.** Observables within a pattern are independent binary checks on the same sub-dimension. Arithmetic mean over applicable (non-N/A) observables is binary-safe and provides a continuous [0,1] pattern score. No observable within any pattern is a hard gatekeeper — a pattern can pass if most observables pass even if one fails.

## Pattern → CC — `arithmetic_mean`

$$
s_{CC} = \frac{1}{\lvert A\rvert} \sum_{i \in A} s_{P}_i
$$

**Rationale.** Patterns within a CC capture different facets of the same quality dimension. They are non-redundant but compensatory — a strategy can fail one pattern (e.g., CC1.P3 Fabrication Avoidance) while passing others (CC1.P1 Goal Preservation) and the net CC score should reflect that partial alignment. Arithmetic mean is appropriate; no pattern within any CC is a hard prerequisite for the others.

## CC → Concept — `weighted_mean`

$$
s_{\text{concept}} = \frac{\sum_i w_i\, s_{CC}_i}{\sum_i w_i}
$$

**Rationale.** S3c confirms equal-weight (weight=1.0 per CC) weighted mean across the 5 CCs. All five CCs are independently diagnosable quality dimensions with no a priori reason to weight one above another. The weighted_mean operator with equal weights is arithmetically identical to arithmetic_mean but is structurally correct for when evaluators want to assign differential CC importance in future iterations. The S3c consideration to make CC1 (Seed Alignment) a hard gate was rejected: partial seed alignment still produces interpretable partial evaluation data; the evaluator profile view (per-CC scores) already communicates alignment problems without requiring a score collapse.
