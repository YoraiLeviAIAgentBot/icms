# Running the loop

01 setup → 02 review → 03 decide → 04 fix → back to 02 with a new reviewer.

Each round has a folder `run/rounds/NN/` (01, 02) with `plan.md` (the version reviewed), `review.md`, `decision.md` and `fixes.md`. A plan in another format keeps its own name. Copy the shapes from `_templates/` without their last line, `complete`.

## Pick up a run
Every file you write, except the plan and `findings.md`, ends with the line `complete`. Without that line it does not count: do its step again, but keep the person's answers and the questions already sent. Find the last complete file:

| Last complete file | Go to |
|---|---|
| none | [01](stages/01_setup/CONTEXT.md) |
| `setup.md`, `fixes.md`, or `decision.md` with `next: review` | [02](stages/02_review/CONTEXT.md) |
| `review.md`, or `decision.md` with `next: ask` | [03](stages/03_decide/CONTEXT.md) |
| `decision.md` with `next: fix`, `redesign` or `method` | the fixer named in `setup.md` does [04](stages/04_fix/CONTEXT.md) |
| `decision.md` with `next: end` | [05](stages/05_end/CONTEXT.md) |
| `end.md` | finished |

To go on after `not ready`: write the answer in the last `decision.md`, or the limit in `setup.md`; set `next: ask` in that `decision.md`; last, rename `end.md` to `end-old.md`.

## Only chat windows
You keep the files. Open a new chat for each review, with memory and shared project content off, and never use a chat that helped write or fix the plan. Paste what the step names, and save the answers unedited.
