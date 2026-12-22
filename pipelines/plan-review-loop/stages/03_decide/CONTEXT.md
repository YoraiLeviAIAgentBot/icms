# 03 Decide (runner)

**Input:** this round's `review.md`, the last round's `decision.md`, `run/findings.md`, `run/setup.md`, [rules](../../_shared/rules.md). **Shape:** [decision](../../_templates/decision.md).

**1. Bring the list up to date.**
- The reviewer was not new: the review does not count. Set back to `open` what it closed or refused, add its findings to the list as below, rename this round's `review.md` and `decision.md` to `review-old.md` and `decision-old.md`, and do [02](../02_review/CONTEXT.md) of this round again.
- Copy the statuses from part two, each with its place or reason. Without one, or with `ask`, the finding is `open`. So is a settled one that the reviewer found again without giving a status, unless the person refused it and nothing it rests on has changed; in doubt, `open`. An answer already in this round's `decision.md` still holds.
- Add under the next free number every finding of the review that has no old number, or that is serious while its old number is minor, unless you already added it from this review. If "Right problem: no" has no finding on `whole`, add it as serious.

**2. Put the questions to the person:** every `ask`, every questioned feature, "Right problem: no", and what a proposed fix needs to know that only they can say, unless they have settled the same matter. Everything waits for the answer.

| Answer | Do |
|---|---|
| leave it unfixed, or they say themselves that the finding is mistaken | set the finding `refused`, with their reason or "none given" |
| it must be fixed, or how, or a fact the fix needs | note this in the finding's last column; it stays `open` |
| the feature stays | write it as a decision in `setup.md`; this settles no finding about it |
| the feature goes | write that as a decision, and add a serious finding that the plan breaks it |
| the goal or a decision changes | write it in `setup.md`, under Changes too |
| unclear, or only half | note what is clear and ask once more about the rest; still unclear: as if they do not know |
| on a serious finding: they do not know, or would have to ask | it stays `open`; note "not known" in its last column and do not ask again |
| on a feature: they do not know, or no answer by the date | it stays, but not as a decision; do not ask again, and name it in the end file |
| on a minor finding: the same | it stays `open`; note "no answer" in its last column and do not ask again |

**3. Count, and give the verdict** from the rules. Start both counts from the last round's `decision.md`; in round 1 from 0.
- **Part count:** take each part on which a serious finding is open now. Add 1 if its count is 0, or if one of those findings has an old number or is marked `from the fix of No n`. A part that was redesigned last round starts from 0; after `redesign whole`, every part does. An open finding on a part no longer in `setup.md`, or on a joint with one, counts for `whole`.
- **Not-fallen count:** if serious findings are open, and no fewer than last round, add 1; otherwise set it to 0. In round 1 it is 0. If last round's `next` was `redesign whole` or `method`, start from 0; 1 may still be added this round.

**4. Choose `next`:** the first line that applies.

| If | `next:` |
|---|---|
| a question waits for its answer and its date has not passed | `ask`; then do this step again |
| the date passed without an answer on a question about neither a feature nor a minor finding | `end` |
| the verdict is `go` or `go with fixes` | `end`; or `fix`, if the person wants the minor fixes reviewed too and a round is left |
| this was the last round allowed | `end`. But if a serious finding is open, you have not asked this before and the user did not call the limit final: tell the user that the result now is `not ready`, with the number of open serious findings per round, and ask them for more rounds (`next: ask`). Yes: write the new limit in `setup.md`, take the next line that applies. Anything but a yes: `end` |
| the person wants a new plan | `redesign whole` |
| a part count is 3 or more | `redesign <every such part>`. For `whole`, first ask the person: a new plan, or go on? Go on, or not known: `whole` starts at 0, take the next line that applies |
| a serious finding is open and the not-fallen count is 2 or more, unless all open serious findings are new this round and `not from a fix` | `method` |
| a serious finding is open | `fix` |
| otherwise | `review`: same plan, new reviewer |

**Output:** `decision.md` in this round's folder, `run/findings.md`.
**Check:** every finding in the review is in the list; the number in the decision equals the open serious rows.
**Next:** the step that `next` names in [CONTEXT.md](../../CONTEXT.md)
