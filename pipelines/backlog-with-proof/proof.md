# Proof: the rule, the row, the verdicts

## Nothing wanted gets lost

An item may close only when each part of what was asked is one of these:

- **seen now**, at the place where the asker would look for it;
- **held** by another item that stays open, which you opened and read;
- **given up** by someone who may decide that, in words you can quote.

## How to see it

1. Write down, part by part, what the asker wanted to see or do, in their latest wording, comments included.
2. For each part: where would the asker look? Look there now.

A status, a merged change, a release note or a message *says* it is done. That tells you where to look; it is not proof. A fault that no longer happens where the asker met it is proof, even with no repair on record. The owner's or the asker's "I looked and saw it" counts as seen.

Where to look: for software, the version its users run; for a text, the page its readers open; for a purchase or a repair, the thing itself or the person who uses it; for an unmerged branch, the released product.

**No written request, as with a branch:** the asker is its author, and what was asked is what its commits, its name and the item it links to set out to change. A commit whose change is found nowhere else is a part not yet seen.

## The verdict: the first yes wins

| # | Question | Verdict | The row must carry |
|---|---|---|---|
| 1 | With text, comments and links read, is it still unclear what is asked? | `ask` | proof: what you read; next: the question |
| 2 | Is every part seen in its place? | `done` | proof: for each part, the place and what you saw |
| 3 | Does a record say it is done or checked, but you cannot look there? | `ask` | why: `cannot see <place>`; next: who can look, at what, and what should be there; nobody can: ask the owner whether the word of <who> is enough |
| 4 | Did a later decision that still stands end it, or choose another way to the goal? | `replaced` | to; proof: the words, their date, who decided |
| 5 | Without such a decision: does another item hold every part not yet seen? | `duplicate` | to; proof: the words in the other item that hold it |
| 6 | Was it paused on purpose, for a reason that is true today? | `wait` | why: the reason; next: `look again YYYY-MM-DD: <at what>`, the day the reason can have changed. You can name no such day: `ask`, and suggest one. "Not our work today" alone is no pause |
| 7 | Is there a fact, other than age, that makes it not worth doing, and that the owner has not refused before? | `propose-drop` | proof: the fact; next: `lost: <what goes with it>`; if the wish can come back (a yearly event), the wish itself, not only the notes |
| 8 | Has work on it begun? | `resume` | proof: what exists; next: the missing part, and who has it if somebody is on it now |
| 9 | Is it still missing or still failing, and did nobody take the wish back? | `not-started` | proof: where you saw that; if you cannot look there: `not seen; no work found in <records>`; next: the first act. Only the owner can see it: `ask` |
| 10 | None of these | `ask` | next: the question |

Cases:

- **An old "stop" or "later"** (questions 4 and 6): look for later words that lift it, wholly or in part, also if they do not name it. The last word counts.
- **A record says it is repaired, and nobody has tried it in its place:** `ask` (question 3). A record says that parts are missing: `resume`.
- **The decision chose another way:** `replaced` only if you saw the new way working or an open item holds it (put that item in `to`). Otherwise go on, and write "rewrite for <decision>" in `next`.
- **The owner's answer ends the item** ("nobody knows any more, close it"): `replaced`, `to` is `answers.md`, proof: their words, whatever questions 1 and 3 say. With a condition ("if nobody misses it"): only when somebody who would know says that it holds; until then `ask`, next: who that is.
- **The other item is empty or lacks a part:** it does not hold the goal. Go on.
- **The other item is closed, or closes in this run:** follow it to its end. If you see the goal in its place, this item is `done` too; if a decision ended it, `replaced`; otherwise nothing holds the goal: go on.
- **Two items point at each other:** judge the one that says more as if the other did not exist; if they say the same, the older one. The other is its duplicate.
- **The reason for a pause is gone** (a rule, a person or a way of working that ended): look for a reason that is true now. None: go on to 7.
- **The asker does not know yet:** when an item could close (`done`, `duplicate`, `replaced`, `propose-drop`), its asker is not the owner, no record shows they know, and neither a notice from the list nor the closing note will reach them (it reaches whoever reads the list), put `tell <who>` first in `next`: `tell <who>, then close`, or `tell <who>; lost: <what>`.

## The row

One line per item in `rows/<batch>.tsv`, cells split by tabs, with this first line: `id changed verdict to why proof next`. No tab or line break inside a cell. An unused cell holds `-`.

- `id`: as the list prints it. `changed`: the date the item last changed, copied when you judge it; `none` if the list keeps none.
- `to`: for `duplicate` and `replaced`, the id of the item that holds the goal (several: split by commas), or else where the decision stands.
- `why`: the reason in a few words, and **the same words for the same reason**, because rows are grouped by it: "finished, never closed".
- `proof`: what you opened and what you saw there; or `missing: ` and what.
- `next`: one act and who does it, after a `tell` if there is one. If the item can simply close: `close`.
