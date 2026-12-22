# Example: one entry for each state

An entry has exactly one state, with the date it got it.

```
## 1. Bath or shower
State: agreed, 2026-03-04
Answer: shower
Not picked: bath
Words: "The shower. Dad can't climb over an edge any more."
Reason: Kim knows how Dad moves; a wrong choice breaks new tiles
In plan: Bathroom

## 2. Day the painters start
State: decided by us, 2026-03-02
Answer: Monday
Not picked: Tuesday
Told: 2026-03-04
Reason: no wish hangs on it; one call changes it
In plan: Calendar

## 3. Who gets the ground-floor room
State: open, 2026-03-04
Next: ask Kim
Advice: Sam, 2026-03-03: "She would rather sleep upstairs."
Reason: Kim's promise to Grandmother; if wrong, she moves twice

## 4. Solar panels
State: parked until 2026-09-01, 2026-03-04
Words: "Ask me after the summer." (said 2026-03-03, passed on by Sam)
Reason: summer bills come first

## 5. Knock through the kitchen wall
State: refused, 2026-03-04
Words: "No. I want a door I can close."
Reason: Kim wants quiet
In plan: out

## 6. Colour of the hall
State: replaced by 3, 2026-03-04
Words: "Wrong question. First, who sleeps next to it?"
Reason: the colour follows from the room
```

- `refused` means the whole idea is dropped. An option that lost goes under `Not picked`.
- `Next` says ask, try, find or teach, and who does it. Someone other than you or the person: only with `asked <date>` or `agreed <date>`; nobody asked: `find, nobody yet`. A version to try holds only what is settled; an open part stands as `[open: 3]` or, if the version cannot be judged without it, is settled first. The fact behind a condition, once found: `replaced by` the conditional entry, the fact in `Reason`.
- `Told` is a date, `not yet`, or `not yet, hard to undo`. If several people must hear it: `Told: Kim 2026-03-04, Sam not yet`.
- `Advice` is what someone thinks who does not decide this choice. It never changes the state.
- `In plan` is the heading it stands under (no line number), `out`, or `not yet`. Empty: step 3 has not dealt with it.
- An earlier decision: `Words: not recorded, from <where you read it>`. A date or reason nobody wrote down is `not recorded` too.
- A settled choice is reopened only if the person wants it, if they changed the plan or nobody knows who did, or if a fact, new or changed, makes its `Reason` or the condition in its `Answer` untrue (one tile dearer seldom does). To reopen, make a new entry with `Reopens: 1, <which of these, with their words or the fact>`; the old one becomes `replaced by` the new number.
- Several people decide in this plan: every entry not decided by us has `Decides: Kim`. Two decide it together: `Decides: Kim and Sam`; it stays open until both have picked the same answer; if they differ, tell each the other's.
