# 04_verdict: say ready or not ready

## Inputs
- Every run: `_shared/rules.md` (Open points, Rounds and the limit), `_templates/verdict.md`
- This run: every `check.md`, `ledger.md`, `piece/`, `brief.md` and `key.md` in `stages/01_setup/output/`, `stages/02_gaps/output/gaps.md`, every `plant.md`, `fixes.md` and `settled.md` in `stages/03_rounds/output/`, and the last round's `score.md` files and `piece.sha256`. Skip files that a stopped run never made.

## Do

1. **A stage says `stop:`** The verdict is `not ready: <the reason after stop:>`. If the last round has forms and no `fixes.md`, `piece/` is still the version before them; leave it so, and say it in the verdict. If a round has a `copy/`, read or not, also do the last two searches of step 2 and take out what does not belong; start no new round. Go to step 4.
2. **Stage 03 says `pass`.** Prove these three:
   - Nothing changed after the two passing reads. `<TEST>` is the folder that holds them: `round_NN` or `round_NN/form_x`. Run this from the top folder; no output means unchanged. If the checksum file says `none`, compare `piece/` with the `copy/` in that folder by eye: only the mark, the planted item and `related/` may differ.
     `find piece -type f -exec sha256sum {} + | sort -k2 | diff - stages/03_rounds/output/<TEST>/piece.sha256`
   - No planted item is in the piece: search `piece/` for the false words of every `plant.md`, also those in form folders, and look at any picture that was planted.
   - The words `TEST COPY` are not in `piece/`.

   If one fails, take out what does not belong, rename the `check.md` of stage 03 to `check_1.md` (or the next free number), and start a new round there. If no round is left, the verdict is `not ready: changed after the last read`.
3. **Open points.** If a `blocking` point is not settled, the verdict is `not ready: waiting for the user`. Otherwise it is `ready`.
4. Write `output/verdict.md` from the template. If all readers were AI agents, ready or not, the second line is `not yet tried on a real reader`, and the third gives one question for the first real reader. Take from the key the decision or action (if there is none, any question) with the most misses in the whole run; a tie: the first in the key; no misses: the main one. If the ledger has an unanswered `note` about length, the next line gives the length before and after. After a stop, ask under "Waiting for the user" for what is needed to go on; if no round is left and the verdict is `not ready`, also for more rounds.
5. Tell the user the verdict with the lines under it, where the piece is (`piece/`), and each question that is waiting for them. Do not hand over any test copy.

## Output
`output/verdict.md`, `output/check.md`

## Check
Write `pass` in `output/check.md` when `verdict.md` starts with `ready` or `not ready:` and no slot is empty. If the user answers later, see [CONTEXT.md](../../CONTEXT.md).
