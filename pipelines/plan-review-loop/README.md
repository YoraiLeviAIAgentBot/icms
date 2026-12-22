# Plan review loop

You have a written plan, design or specification, and someone is about to build it or approve it. This folder has it checked by reviewers who did not write it. The serious findings are fixed, a new reviewer looks again, and so on until nothing serious is open or the limit is reached: six rounds, unless you set another.

A finding is **serious** if, with nothing changed, the plan would fail, do harm, or break a decision it must obey.

## Does it fit?
Yes: a small team about to move its data to a new system; an architect before the client signs; any plan where a mistake is dear or hard to undo.

No:
- **A mistake would be cheap to undo.** One review is enough: do steps 01 and 02 once, read the review and stop, without step 03. You then have one opinion, not a "go".
- **Code changes.** Use a code review.
- **The plan still has open choices.** Settle them first with the person who can make them.

## What you need
- the plan;
- the goal, in the words of the person who wants the result;
- the request or decisions the plan must obey;
- a way to look at the thing it will change, if that exists;
- findings from earlier reviews, if any;
- a new reviewer for each round: a person, or an AI agent or chat without the earlier talk;
- the person who wants the result within reach, for questions.

## Start
Make a fresh copy of this folder per plan.
- **With an AI agent that reads files:** open it in the copy and say "Read AGENTS.md and run the loop on this plan:", then where the plan is.
- **By hand or with chat windows:** read [CONTEXT.md](CONTEXT.md), then start at [step 01](stages/01_setup/CONTEXT.md).

## What you get
`run/end.md` says one of three things about one exact version of the plan:
- `go`: nothing is open;
- `go with fixes`: only minor findings are open;
- `not ready`: what is still open, and why the loop stopped.

A go means that one careful new reader tried to break this version and that no serious finding is open, except those the person who wants the result chose to leave unfixed; `end.md` names them. It is not proof that the plan will work.
