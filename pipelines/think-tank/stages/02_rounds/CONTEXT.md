# 02_rounds: answer the brief and build

## Inputs
Paths are relative to this file.
- Every run: `../../_shared/roles.md`, `../../_shared/run.md`, `../../_shared/method.md`, `../../_templates/round.md`
- This run: `../01_brief/output/brief.md`, the last closed round in `output/`

## Do
Rounds take the place of a live talk: keep them many and short. Each agent reads what is new since its last round, answers the others by role, and adds only what moves the work.

**Round 1, `intro`.** Every role the lead plans to use writes a few lines, apart from the others: who it is, how it will approach the brief, what it expects to be hard, and what it needs from whom. Nobody answers the brief yet. If they cannot all run at once, they write one after the other, and none reads the others' first. This round has no check: the lead lists its files in `output/01_intro/due.md`, and it is closed when they are there.

**Round 2, `roles`.** Each reads all introductions, then says which role is missing, which to drop or join with another, and which questions of the brief it takes. The lead writes `output/roster.md`: one line per role with what it owns, its questions, whether it keeps one session or starts fresh each time, and who decides when two roles judge the same thing. A new role introduces itself in the first lines of its first round file. A role that is useful because it does not know the plans, such as `breaker` or `reader`, reads none of these files and does so only when its work begins. Objections that stand get another `roles` round, at most 3; then the lead decides and writes why. Every question has one owner before work starts.

**Then `work`,** and every third of these rounds is `adjust`. Every round after `intro` goes like this:

1. Before starting a round's agents, the lead writes `output/NN_kind/due.md`: one line per role with each file it must write, product files included, and `check.md` last. Each role writes its product files first and its round file last, so a round file means that role is done: it writes `output/NN_kind/<role>.md` from the template, and product files in `output/product/`.
2. Last, a new checker reads the round, with what `intent` wrote about drift, and writes `output/NN_kind/check.md` last: `pass` or `fail: <why>`, then, on a pass, `next: roles`, `next: work`, `next: adjust` or `done`.
3. In an `adjust` round all roles say what to change: invite or drop a role, start or stop an activity, change this tank's own files. The lead does what is agreed, brings `output/roster.md` up to date, and logs it in `output/changes.md`. Repairs of the product may go in the same round.
4. A round is closed when its `check.md` starts with `pass`. On `fail`, the roles it names fix their files. Then, in the order of `due.md`, every report that describes a changed file is redone, or marked as describing the older version. Then a new checker checks again, before any new round.
5. Where a product file uses the owner's words or claims to follow them, run the Meaning check in `run.md`. The lead starts the fresh agent; the checker records each answer in the round's `check.md`.
6. A product that someone will use is tried as "Trials" in `run.md` says. A repair may be tried by a new reader in the round that made it.

## Output
`output/product/`, one folder per round, `output/roster.md`, and `output/changes.md` (`none` if nothing changed)

## Check
A new checker, each round. When the last says `done`, that checker also writes `output/check.md`. If a limit is reached, the lead writes `fail: unfinished` there.
