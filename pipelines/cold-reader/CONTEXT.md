# The pipeline

| Stage | Done when |
|---|---|
| [01_setup](stages/01_setup/CONTEXT.md) | the piece, the reader's profile and an approved key are in place |
| [02_gaps](stages/02_gaps/CONTEXT.md) | every answer in the key can be found in the piece |
| [03_rounds](stages/03_rounds/CONTEXT.md) | two new readers passed the same copy, or the run stopped |
| [04_verdict](stages/04_verdict/CONTEXT.md) | the user has the piece and a verdict |

The runner writes `output/check.md` in each stage when that stage ends. Its first line is one of two:

- `pass`: go to the next stage.
- `stop: <reason>`: go straight to stage 04.

If a check shows something you can put right yourself, do so and check again before you write the file.

**Where am I?** If a `check.md` says `stop:`, go to stage 04. Otherwise go to the first stage without a `check.md`. If stage 04 has one, the run is over.

**No answer** means: nobody can reply in this run. Then do what the stage says for no answer. If a user is there but has not replied yet, write no `check.md`; end your turn and go on when they reply.

## When the user answers later

1. Write the user's words in the Answer column of the open point in `ledger.md`. An approval also goes in the first line of `stages/01_setup/output/key.md`. An approval, a new limit or an agreed length goes in `stages/01_setup/output/brief.md`. If there is no ledger yet, the words go in the brief. If nothing they say settles a point, raises a limit or supplies a reader, say what is still needed and stop here. Do the same if the run stopped with `waiting for the user` and a `blocking` point is still open.
2. In stage 04, rename `verdict.md` and `check.md` to `verdict_1.md` and `check_1.md` (or the next free number). Rename any `check.md` that says `stop:` the same way.
3. Go on by the first line that fits. **Next round** means: in stage 03, go on with the unfinished round; if there is none, start a new one. If the rules say that no round is left for it, write `stop: round limit` in the `check.md` of stage 03 and go to stage 04.

| Case | Then |
|---|---|
| the run stopped in stage 01 or 02 | do that stage again; keep what is already there |
| a reader or scorer was missing and is there now, and no answer changes the piece or the key | next round, at its first missing file |
| the answer changes neither, and the last `fixes.md` says `none: two passing reads` | stage 04 |
| no round was left and the user raised the limit | (1) make any change the answers ask for, as in the next line, (1) to (4); (2) if the last `fixes.md` says `proposed: round limit`: make the forms if the rounds stand still (step 5 of stage 03) and change that line to `forms made`; otherwise make its fixes as far as they still fit and change it to `fixed`; (3) next round |
| the answer changes the piece or the key | (1) rename the `check.md` of stage 03 too; (2) make the change in `piece/` or the key; (3) do steps 2 to 6 of stage 02 for the answers it touches, then what the rules say after repairs; (4) if a round is unfinished, do the first line of step 5 of stage 03; (5) next round |
| anything else | next round |

Before you change an approved key, keep the old one as `key_1.md` (or the next free number). An answer that says more than the key changes the key only if a reader would then be marked differently. Round numbers go on.

## Before a second run

Move these out of this folder: everything in `topic/`, `piece/`, `ledger.md`, and everything in each `stages/*/output/`. Leave the `.gitkeep` files and `_shared/owner.md`. Ask the user where to. No answer: a new folder beside this one, named after this folder plus `_run_` and the date. The old test copies hold false items: never put them where readers of the piece could find them.
