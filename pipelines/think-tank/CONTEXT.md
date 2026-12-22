# The pipeline

| Stage | Done when | Mark |
|---|---|---|
| `stages/01_brief/` | every ask has a question | blocking |
| `stages/02_rounds/` | the last check says `done` | blocking |
| `stages/03_page/` | the owner report exists | growth |
| `stages/04_publish/` | the checks pass and the files are pushed, or it ends as `not published` | blocking |

Each stage has `output/check.md`: first line `pass` or `fail: <why>`. On a fail, fix and check again; nothing moves on until it passes, and the Fails limit in `_shared/run.md` stops the run. When any limit is reached, the lead writes `fail: unfinished`, with the limit, in that stage's `output/check.md`. After `01_brief` or `02_rounds`, go on to `03_page` and then `04_publish`, which pushes nothing. After `03_page` or `04_publish`, tell the person what exists and end the run. `04_publish` can also end with the first line `not published: <why>`: the lead writes it when no checks are run, the checker when a check fails that only a person can fix. That is no `pass`, but it ends the run: tell the person what exists, and what was not checked or is needed. Keep every failed check and replaced file under a numbered name.

Start an agent only after the files it reads are written; checkers start after writers. Tell each one not to end its turn before its files are written: a progress line can be taken for its answer. The lead, too, ends its turn while others work only if something will wake it.

Apart from the lead's two lines, every check is written by a new checker that worked on nothing it checks ([roles](_shared/roles.md)).

## Pick up a stopped run

Go by the files, not by what anyone remembers.

1. Read `topic/request.md`, `stages/01_brief/output/brief.md` and `tree.log`. No brief: start at `01_brief`.
2. If `04_publish` was under way, look at the target first: the push may already have happened. If the checked files are there, do not push again.
3. If the person has now raised the limit, allowed publishing or given what was missing, go to 5, or to 6 if only `04_publish` is open. If `01_brief` or `02_rounds` says `fail: unfinished`, and `03_page` or `04_publish` has no `check.md` yet, finish those two first. If any stage still says `fail: unfinished`, or `04_publish` starts with `not published`, the run is over: tell the person what is needed to go on, and stop. Otherwise go to the first stage without a `pass`. In `02_rounds`, open the highest numbered round. An `intro` round has no check: when the files its `due.md` lists are there, go on with `roles`. If its check passed, do what its `next:` says; if it says `done`, a new checker still writes the stage's `output/check.md`. If its check says `fail`, or there is no `check.md` and the newest numbered check says `fail`, go on as step 4 of that stage says. If it has no check at all, its `due.md` lists the files; go on with the first one missing, or, if there is no `due.md`, write it first. A file that breaks off counts as missing. If a product file was last changed before `due.md` was written, look whether its change is still to be made.
4. An agent whose file is missing may be gone, or may have stopped before it wrote its line in `tree.log`. If it does not answer, give its task to a new agent with the next free id, and name the lost one in the report.
5. After `fail: unfinished`, go on only when the person raises the limit or gives what was missing. Add their words to `topic/request.md`, and go on at the first stage that says `fail: unfinished`. Give its check a numbered name, and the files in `output/` of `03_page` and `04_publish` only where they come after that stage.
6. If `04_publish` ended without a push and the person now allows it, or gives what was missing, add their words to `topic/request.md`, give the files in its `output/` numbered names, and do `04_publish` again: its checks are run now.

## Limits and a second run

Limits and child tanks: [_shared/run.md](_shared/run.md). Before a second run, move the old `topic/` and `output/` files out.
