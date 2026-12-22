# 02_rounds: answer the brief and build

## Inputs
Paths are relative to this file.
- Every run: `../../_shared/roles.md`, `../../_shared/run.md`, `../../_shared/method.md`, `../../_templates/round.md`
- This run: `../01_brief/output/brief.md`, the last closed round in `output/`

## Do
1. Before starting a round's agents, the lead writes `output/NN_kind/due.md`: one line per role with each file it must write, product files included, and `check.md` last. Each role writes its product files first and its round file last, so a round file means that role is done: it writes `output/NN_kind/<role>.md` from the template, and product files in `output/product/`.
2. Last, a new checker reads the round, with what `intent` wrote about drift, and writes `output/NN_kind/check.md` last: `pass` or `fail: <why>`, then, on a pass, `next: work`, `next: adjust` or `done`.
3. Every third round is `adjust`: change this tank's own files and log it in `output/changes.md`.
4. A round is closed when its `check.md` starts with `pass`. On `fail`, the roles it names fix their files. Then, in the order of `due.md`, every report that describes a changed file is redone, or marked as describing the older version. Then a new checker checks again, before any new round.
5. Where a product file uses the owner's words or claims to follow them, run the Meaning check in `run.md`. The checker records each answer in the round's `check.md`.

## Output
`output/product/`, one folder per round, and `output/changes.md` (`none` if nothing changed)

## Check
A new checker, each round. When the last says `done`, that checker also writes `output/check.md`. If a limit is reached, the lead writes `fail: unfinished` there.
