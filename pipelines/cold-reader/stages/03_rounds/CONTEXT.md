# 03_rounds: read, score, repair, repeat

## Inputs
`NN` is the round: `01`, `02` and so on.
- Every run: `_shared/rules.md`, `_shared/roles.md`, and from `_templates/`: `plant.md`, `reader_1.md`, `reader_2.md`, `scorer.md`, `settled.md`, `fixes.md`
- This run: `brief.md`, `profile.md` and `key.md` in `stages/01_setup/output/`, `ledger.md`, `piece/`; `topic/sources/` when a fact must be settled

## Files of one round
All in `stages/03_rounds/output/round_NN/`. The **test folder** holds one version under test: `round_NN/` itself, or in a round with forms each of `form_a/`, `form_b/` and so on.

| In the test folder | First line | Step |
|---|---|---|
| `piece/`, only in a form folder | the form itself | 5 of the round before |
| `copy/` | the test mark | 1 |
| `piece.sha256` | a checksum | 1 |
| `plant.md` | `planted` or `nothing planted: too small` | 1 |
| `read_1/` | see below | 2 to 4 |
| `read_2/`, only if `read_1/` passed; with forms, only in the best form, once every form has its `read_1/` | see below | 2 to 4 |

| In `read_1/` and `read_2/` | First line | Step |
|---|---|---|
| `retelling.md` | `# Retelling` | 2 |
| `answers.md` | `# Answers` | 3 |
| `score.md` | `pass`, `pass if settled: <claims>` or `no pass: <reasons>` | 4 |
| `settled.md`, only if the score has an `unsure` claim, or the best form shares an error confirmed in another form (see the rules) | `pass` or `no pass` | 4 |

Last comes `round_NN/fixes.md` (step 5), one per round. A round without it is unfinished.

**Where to go on.** Take the first unfinished round and do the step of its first missing file, in the order above, one form after the other. A file marked "only" is missing only when its condition is true. If every form has its `read_1/` and none is marked best, first do the table of step 4. If no round is unfinished, the first line of the last `fixes.md` says what comes next (table in step 5).

## Do

**1. Make the copy**, in each test folder.
- Copy `piece/` to `copy/`; for a form, the `piece/` in its own folder. If the piece is too small (see the rules), add the files from `topic/related/` as `copy/related/`.
- Take the checksum. Without a shell, write `none` in the file.
  - Ordinary round, from the top folder: `find piece -type f -exec sha256sum {} + | sort -k2 > stages/03_rounds/output/round_NN/piece.sha256`
  - Form, from inside its form folder: `find piece -type f -exec sha256sum {} + | sort -k2 > piece.sha256`
- Mark every file in `copy/`: first line, page or slide `TEST COPY. Do not use or pass on.` A file that cannot hold text gets `TEST_COPY_` before its name; change links to it in the copy.
- Plant one false item in `copy/` and write `plant.md`. Earlier items: see earlier `plant.md` files.
- Compare `copy/` with the `piece/` it came from (`diff -r`, or by eye). Only the mark, the planted item and `related/` may differ.

**2. First message.**
- Make a new empty folder outside this one, for example with `mktemp -d`. A folder the host gives you is fine if it holds nothing else that could help the reader. Put in it only the contents of `copy/`, and `profile.md` renamed `reader_profile.md`. Note its path in `plant.md`.
- Start a new agent with that folder as its start folder and send [reader_1.md](../../_templates/reader_1.md). Save the reply word for word from its `#` line on; cut off a message header above it.
- If you may not write outside this folder, use `reader/` in the folder of this read. Then, or if you cannot set the start folder, write `by instruction only` in `plant.md`.

**3. Second message.**
- After the retelling is saved, send [reader_2.md](../../_templates/reader_2.md) to the same agent. Save the reply in the same way.
- If an agent can take only one message, still start the first one for the retelling. Then start a second new agent on the same folder and send both messages joined, without the last two paragraphs of the first (the retelling). It does not count as a new start. Save its whole reply in `answers.md`; write `two agents` in `plant.md`.
- Once the reply is usable, delete the reader's folder, and only that; from a folder the host gave, take out only what you put in. Do so on any `stop:` too, except while a person is still reading. If you come back to a stopped read, make the folder again as in step 2; if the first agent is gone, use the second new agent above.

**4. Score and settle.**
- Start another new agent in the top folder and send [scorer.md](../../_templates/scorer.md). It writes `score.md`. If it cannot write, save its reply word for word.
- If the score has an `unsure` claim, settle it with the piece, the key and the sources, and write `settled.md` from the template. Shown wrong: a confirmed error, no pass. Shown right: no error. Cannot be settled: a `note` open point.
- The read passed if the first line of `settled.md` is `pass`, or, without that file, the first line of `score.md`. Add it to `ledger.md`, with its misses.
- Then take the first line that fits:

| Case | Next |
|---|---|
| a form has no finished `read_1/` yet | step 1 for that form, with no repair in between |
| the round has forms and none is marked best | choose the best, check it for errors confirmed in the other forms (see the rules), then mark it in the ledger; then take a line below for it |
| `read_1/` passed and there is no `read_2/` | step 2 for `read_2/`, with the same `copy/` |
| anything else | step 5 |

**5. Count and repair.** Check that the ledger has every read of the round and its misses. Take the first line that fits, and write `fixes.md` from the template last of all. If a user is there, and a `blocking` point is open or the repaired piece is still too long (rules, "Length"), ask before you write `fixes.md`: the round then stays unfinished until they reply. A reply that settles nothing counts as no answer. In a round with forms, for every line but the first: first replace everything in the top `piece/` with the `piece/` of the best form, and go by its reads.

| Case | Do | First line of `fixes.md` | Next |
|---|---|---|---|
| the user's answer changed the piece or the key before the round was finished. If all its reads are done and one did not pass, take a line below instead; the change counts as a repair | if the round has forms, copy each `form_x/piece/` into the next round's folder and make the change there too | `none: left unfinished` | step 1, new round |
| both reads passed | change nothing | `none: two passing reads` | write the check `pass`; stage 04 |
| nothing can be repaired, and a `blocking` point is open; also when only the plant was missed or bad: before the answer, no read can lead to `ready` | if a round is left, repair the minor stops you can; if not, change nothing | `waiting for the user` | write the check `stop: waiting for the user`; stage 04 |
| no round is left | make no repairs; list the fixes you would make | `proposed: round limit` | write the check `stop: round limit`; stage 04 |
| the rounds stand still, and the rules say to make forms | make each form in the next round's folder, as `form_a/piece/`, `form_b/piece/` and so on; compare each with `piece/`, which stays as it is | `forms made` | step 1, new round, for each form |
| something can be repaired | repair it, then compare `piece/` with the `copy/` it was read from; restructure a part where the rules ask for it or allow it | `fixed` | step 1, new round |
| nothing needs repair (only the plant was missed or bad) | nothing | `none: nothing to repair` | step 1, new round |

"Can be repaired" covers every wrong answer, needed guess, blocking stop and confirmed error that no open point holds up. Of a stop with several parts, an open point holds up only its own part. Minor stops may be repaired in the same go. If the piece already says a missed answer plainly, make that place easier to find or read.

## A person as reader
The user finds the people, a different one for each read. Give each the copy and the first message, and after their retelling the second one. Leave out the profile. If a reply is not there when you must end your turn, write the check `stop: waiting for the reader`; when it comes, go on at the missing file. Only after the round, ask for the copies back and tell the readers which item was false.

## Output
`output/round_NN/` for each round, `ledger.md`, the repaired `piece/`, `output/check.md`

## Check
`output/check.md`, as step 5 says. Each round before the next: every file that is due exists, no reply was edited, the ledger has each read, and every answer in the key is still in `piece/` and in every form still to be read.

Next: [stage 04](../04_verdict/CONTEXT.md), after `pass` and after `stop:`.
