# Rules

## Who does what
| Who | Does | Does not |
|---|---|---|
| **Runner**: anyone, the author too | copies, counts, asks, passes on | judge a finding, or add a word to the reviewer's message |
| **Reviewer**: new in every round | judges: what is wrong, how serious, which status | change the plan |
| **Fixer**: the author, or whoever the user names; never this round's reviewer | changes the plan, or says why not | set a status |
| **The person who wants the result** | decides the goal, the decisions, the wanted features, which risk to accept, and refusals in dispute | |

New means: wrote neither the plan nor any fix, and has not reviewed this plan before. An AI agent or chat started without the earlier talk is new.

A reviewer may question a wanted feature but not remove it.

## Serious or minor
The finding is **serious** if, with nothing changed, the plan would
- **fail**: it does not reach the goal or cannot be carried out;
- **harm**: someone or something is damaged: name who or what, how badly, and the steps that lead there; or
- **break a decision**: name which one; no damage need be shown.

If you can name none of the three, it is **minor**. A harm is **minor** only if something the plan does not cause must go wrong first, and the plan itself then notices it and stops or undoes it before the harm is done. Quote the line of the plan that stops this very harm; without one, or in doubt, it is serious. Being unable to prove it does not make it minor: write `not checked` as evidence, and what a check would take.

If the plan leaves a point open, or rests on something nobody could check, grade it as if that went wrong. It is closed when the plan itself settles or checks the point before anything depends on it.

A finding never changes its seriousness. A serious one that was a mistake is refused. A minor one that a reviewer now finds serious is a new finding.

## Status
| Status | Means |
|---|---|
| `open` | every finding, until one of the two below |
| `closed` | a later reviewer saw the fix in the plan |
| `refused` | it stays unfixed, for a reason |

A serious finding is refused only if a later reviewer agrees that it is mistaken in fact, or if the person decides so. If the fixer refused it and the reviewer does not agree, or the reason is that the risk is accepted, the reviewer writes `ask`. If the person says it must be fixed, it cannot be refused again. A minor finding that the fixer refused is set `refused`.

Closed and refused findings stay settled until their place in the plan changes, or the goal or decision they rest on. Then the next reviewer looks again and may set them back to `open`, under the old number.

If a reviewer finds a settled matter again, no more serious than before, and nothing it rests on has changed:
- it was `closed`: set it `open`, under the old number;
- it was `refused` by the person, or is minor: it stays refused;
- it was `refused` by a reviewer only: `ask`.

## Parts
Every finding names one part from the list in `setup.md`; or a joint, `A/B`, only if the fault lies in what passes between the two (a second place where it shows is not a joint); or `whole` if none fits. A joint counts as its own part.

## Verdict
| Verdict | When, after the statuses are updated |
|---|---|
| `no go` | a serious finding is open |
| `no go: incomplete` | none is open, but the goal, a decision, a part or a place named in the last `fixes.md` has no filled row in the review (a bare `not checked` is not filled; part two is not due if the list was empty before this round); or an answer changed the goal or a decision since the review. A feature that was kept is no change |
| `go with fixes` | only minor findings are open |
| `go` | nothing is open |
