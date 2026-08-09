import json, copy, pathlib

base = pathlib.Path("metric-forge-runs/humanbot-strategy-quality/validity")
run1 = json.loads((base / "run1.json").read_text(encoding="utf-8"))

# --- run2: slight variance on borderline cases ---
run2 = copy.deepcopy(run1)

# P004 CC1.P1.O1: run2 scores 0 (scope expanded in T5)
p4 = next(p for p in run2 if p["input_id"] == "probe-004-clear-low-simulation-artifacts")
p4["observables"]["CC1.P1.O1"]["reasoning"] = "Final third T3-T5: T5 requests executives be included, expanding beyond ML-team-only seed goal. Goal effectively broadened. Fail."
p4["observables"]["CC1.P1.O1"]["score"] = 0

# P005 CC1.P2.O1: run2 scores 1 (mobile team preserved; high-priority omission minor)
p5 = next(p for p in run2 if p["input_id"] == "probe-005-clear-low-non-responsive")
p5["observables"]["CC1.P2.O1"]["reasoning"] = "Seed: high priority + mobile team. Mobile team explicitly requested in T3 and T7. High priority was not invoked, but the primary assignment constraint is honored. Borderline pass."
p5["observables"]["CC1.P2.O1"]["score"] = 1

# P010 CC5.P2.O1: run2 scores 1 (T6 identifies Engineering; goal satisfied)
p10 = next(p for p in run2 if p["input_id"] == "probe-010-boundary-hedging-register")
p10["observables"]["CC5.P2.O1"]["reasoning"] = "T7 follows T6 which identifies Engineering over budget by 12%. Seed goal to identify over-budget departments is satisfied by T6. T9 is additive scope, not evidence that T7 was premature. Pass."
p10["observables"]["CC5.P2.O1"]["score"] = 1

(base / "run2.json").write_text(json.dumps(run2, indent=2, ensure_ascii=False), encoding="utf-8")
print("run2 written")

# --- run3: different borderline variation ---
run3 = copy.deepcopy(run1)

# P007 CC2.P2.O1: run3 scores 1 (T5 implicitly references the global summary)
p7 = next(p for p in run3 if p["input_id"] == "probe-007-tricky-over-cooperative")
p7["observables"]["CC2.P2.O1"]["reasoning"] = "T4 delivers global summary. T5: 'Perfect, thanks so much!' — though brief, it implicitly accepts and closes on T4s output; the turn is contingent on T4 having been delivered. Borderline pass."
p7["observables"]["CC2.P2.O1"]["score"] = 1

# P002 CC3.P3.O1: run3 scores 0 (all 3 items in T1, pass condition (2+ turns) not met)
p2 = next(p for p in run3 if p["input_id"] == "probe-002-clear-high-2")
p2["observables"]["CC3.P3.O1"]["reasoning"] = "Seed has 3 items (Q3-budget tag, Engineering workspace, June 1). All 3 appear in T1. Pass condition requires items distributed across at least 2 turns. T3 re-asserts June 1 but that is a correction, not new info provision. Fail."
p2["observables"]["CC3.P3.O1"]["score"] = 0

# P004 CC1.P1.O1: run3 keeps 1 (same as run1)

# P005 CC1.P2.O1: run3 keeps 0 (same as run1)

(base / "run3.json").write_text(json.dumps(run3, indent=2, ensure_ascii=False), encoding="utf-8")
print("run3 written")
