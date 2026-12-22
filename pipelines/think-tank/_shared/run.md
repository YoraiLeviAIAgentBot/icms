# Running a tank end to end

## Stop rules (defaults; a run changes them in `topic/request.md`)
Mark: `blocking` that each limit exists; `growth` its number.

- Depth: the first tank is depth 0; no tank is made below depth 2.
- Budget: no token ceiling unless `topic/request.md` names one; then the lead checks it before each round, and a child's ceiling comes out of its parent's remainder. The report gives the measured tokens, or the number of agent starts where tokens are not reported.
- Rounds: after 12 rounds, stop and report what is open.
- Fails: after 3 failed checks in a row on one stage or round, stop and report.
- Done: all questions answered, no `blocking` guess left, and each thing the request asks for exists and passes its check, or has a written reason why not. Answers alone are not done.

Hitting a limit is reported to the owner, in `stages/03_page/output/page.md`, as unfinished, never as done.

## Child tank or artifact
Mark: `soft`.

Make the artifact when one role can write it and one check can test it. Make a child tank when roles must disagree or negotiate to get it right. A kept idea (Finding repeated work, below) always gets its own tank. A child is a copy of this tank's top folder without the files in `topic/` and `output/` folders, `children/`, `tree.log` and `tree_expected.md`. It lives in `children/<name>/`, and gets its questions, depth and budget in `topic/request.md`. The agent running the parent starts one agent with `children/<name>/` as its start folder; that agent leads the child and starts its other agents there. The parent waits for it and reads the child's result before closing the round; a child that ends as `not published` has finished its run. If it cannot start them, it records the child as not run.

## Where runs live
Mark: `blocking`.

Runs stay outside the public repository. Only a finished ICM folder is copied in, after the pre-push checks in [publish.md](publish.md) pass.

## Finding repeated work
Mark: `growth`.

1. Read only the run logs and histories that `topic/request.md` names as allowed. If it names none, read none: ask for them. If nobody can answer, no repair helps: the lead writes `fail: unfinished` in `stages/02_rounds/output/check.md`, with `no logs allowed` on the next line, and goes on to stage 03 as for a limit.
2. List actions seen in at least 3 separate events, each with where it was seen. An action is one kind of job with its own trigger and result. An event is one occasion of it; several files about the same occasion count once.
3. Before scoring, fix the questions and the limit for keeping an action. Score every action the same way. Search once more before dropping one for thin evidence.
4. For each one worth keeping, propose: name, trigger, input, roles, output, done test, stop rule.
5. Drop those an existing ICM covers; `topic/request.md` names the existing ICMs or says there are none. The product owner keeps or drops each of the rest and writes why for each drop. Each kept one becomes one tank.

To run this, `topic/request.md` asks which ICMs are needed and names the allowed logs. The list goes to `stages/02_rounds/output/product/ideas.md`; it holds each idea's request, and the evidence goes to `evidence.md` beside it. A reader who sees only the first idea's request says what they would have to make up to build it; close those gaps before the list is done.

An idea's tank is a child tank (above). Its `topic/request.md` holds the idea's request and never the logs or where each action was seen. It builds one ICM folder, `stages/02_rounds/output/product/<name>/`, done when that folder is standalone and passes the walk test, both as [method.md](method.md) defines them.

## Call tree
Mark: `growth`.

The expected tree is written before the run as `tree_expected.md`, beside `tree.log` in the top folder. Each agent appends its line to `tree.log` as [AGENTS.md](../AGENTS.md) says. The live tree is built from that log and the logs in `children/`, and compared with the expected one, ignoring ids and order among siblings. An agent sent back to fix its own work adds no line; an agent added during the run takes the next free id.

## Marks and quality
Mark: `blocking` that only `blocking` stops; `soft` who gives a mark.

- `blocking`: cannot act without guessing. Fix before passing.
- `growth`: can act; a later rule may help.
- `soft`: judgment by design; never hardened.

A fact that nobody supplied is asked for or marked `unknown`, never invented.

Quality is judged by the walk test and the guesses, not by length. Long content moves to a linked file.

## Meaning check
Mark: `growth`.

A fresh agent gets the source line, the lines around it that say what it is about, and the text that uses it, nothing else. It states what each says, then answers `same`, `narrower`, `wider` or `different`. Anything but `same` is fixed or labeled as the tank's own reading.
