# 04_walk: a cold agent tries the new ICM

## Inputs
Paths are relative to this file.
- Every run: `../../_shared/method.md`
- This run: `../03_build/output/built.md`, `../01_describe/output/description.md` (take the task from it)

## Do
1. Copy the new ICM's folder alone to an empty place, with no `AGENTS.md` or `CLAUDE.md` in any folder above it.
2. Start a fresh agent in that copy. Give it one real task of the kind `description.md` walks through, with that run's input, and nothing else, except how to start agents on this machine if the new ICM needs them. An ICM that does several kinds of work gets one walk per kind. Start it so that the copy's `AGENTS.md` is loaded; if it never opened it, the walk is invalid and does not count as a fail. If you cannot start one, write `fail: not walked` in `output/check.md` and stop; never walk it yourself.
3. When it has finished, ask it which files it opened and what it had to decide itself. Record the task, where the copy was, what the agent opened (`AGENTS.md` and the contract of each stage it ran must be among them), any note it got besides the task, what it did, and each guess (or `none`): `blocking` (could not act), `growth` (acted; a rule would help), `soft` (left to judgment on purpose).

## Output
`../04_walk/output/walk.md`

## Check
The person, or a fresh agent that did not walk: `pass` only if the walking agent finished the task or stopped where the new ICM says to stop, with no `blocking` guess, and the finished work is right when you compare it with the task and the sources. A walking agent can finish, sure of itself, and be wrong. Verdict in `output/check.md`: rewrite line 1 with the latest verdict; below it add one numbered line per counted walk and keep the older ones. On `fail`, fix the new ICM and walk again with another fresh agent; after 3 fails, stop and report. After a `pass`, walk again if you change the new ICM, or name the change as untried in `walk.md` and to the person.
