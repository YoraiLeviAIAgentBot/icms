# 04 Fix (fixer)

**Input:** `run/setup.md`, `run/findings.md`, this round's `plan.md`, `review.md` and `decision.md`, [rules](../../_shared/rules.md). **Shape:** [fixes](../../_templates/fixes.md).

A fixer who cannot open the files gets this step, the open findings and `next` word for word; the runner copies the answers into the files.

**Do**
1. Copy the plan into the next round's folder and work in the copy. Leave the old version.
2. Answer every open finding: refuse it with a reason, or make the smallest change that answers it and take out what that replaces. Of several ways, choose one: a fix that leaves a choice open, or names nobody where somebody must act, is `unfinished`, not `fixed`. Refuse a minor one that needs a new step (unless the person wants it) or is marked "no answer". Where a step can go wrong, write "stop and ask <who>"; add a branch only if stopping there would do harm.
3. If a fix depends on something only the person knows or may decide, do not build around it. The runner writes the question in this round's `decision.md`, sets `next: ask`, and does step 03 again. If the finding is marked "not known", choose a fix that does not need the answer, or have the plan find it out first.
4. Bring other places that the fix touches in line. If the plan gained or lost a part, change the list in `setup.md`; the other parts keep their names.
5. Try your new text as a reviewer would, also where the reviewer proposed it: does it break a decision or do harm? Then compare both versions and name every change and deletion.
6. Do what `next` asks as well, before 4 and 5:
   - `redesign <part>`: write another approach to that part. Take the old steps out. New words for the same approach are not a redesign. For `whole`, write a new plan.
   - `method`, most open serious findings on joints: name for every joint between parts who or what owns it, and what passes across.
   - `method`, otherwise: build one small part from the plan alone, as a trial, away from the real thing. If it cannot be built, work it out in full detail. List everything the plan did not tell you.

**Output:** the new `plan.md`, then `fixes.md` in the old round's folder, last.
**Check:** every open finding has its row; each place named is really changed in the new plan.
**Next:** [02](../02_review/CONTEXT.md), in the new round's folder, with a new reviewer
