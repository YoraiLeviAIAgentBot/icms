# 05 End (runner)

**Input:** `run/findings.md`, `run/setup.md`, the last `review.md` and `decision.md`. **Shape:** [end](../../_templates/end.md).

**Do:** write `run/end.md`. Any `no go` is `not ready`. The message to the user itself gives the result, the plan version, what changed from the plan they gave, and what is open. After `go with fixes`, ask whether the person wants the minor fixes made, with the question and its date in the last `decision.md`; without an answer by the date they stay open. If yes, the fixer makes those that add no step in a copy, `run/plan-minor-fixes.md`, never in the reviewed version, before you complete `end.md`. Say that nobody has reviewed them, and that one needing a new step stays open: it needs another round.

**Check, before you write `go` or `go with fixes`:** the last reviewer was new; no serious row is `open`; every serious row names the place of its fix, or a reason (from the person, "none given" will do) and who accepted it (a later reviewer, or the person who wants the result). If a row fails, set it to `open`. If anything fails, go back to [03](../03_decide/CONTEXT.md).
