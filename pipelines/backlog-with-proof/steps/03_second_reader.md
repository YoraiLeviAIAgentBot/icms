# Step 3: somebody else looks

Part B is only for the new agent, the rest for the working agent. Rounds are numbered 1, 2, 3; files in `second/` start with the round.

| Working agent: the first line that fits `second/` | Do |
|---|---|
| no `_ids.txt`, or an empty one | draw it: A or C3 |
| an `_ids.txt` with ids and no `_result.md` | start the new agent (end of A), but wait if you started one in this conversation that has not ended, or its `_rows.tsv` changed in the last 30 minutes |
| a batch whose latest line in the results is `back` | C |

## A. Draw

Make the folder `second/`, then: `python3 tools/count.py runs/<run> draw > runs/<run>/second/1_ids.txt`

It draws every row that could close (`done`, `duplicate`, `replaced`, `propose-drop`) and, from the others, 10 or a tenth of the list, whichever is more, with some from every batch. If the file is empty, the check of step 2 fails: repair the rows and draw again. Without Python, take the same, the others at even steps, all in the order of the list.

Then start the new agent with "Read AGENTS.md, then do step 3 for runs/<run>" and nothing about your verdicts. If you cannot, ask the person to paste that in a new conversation in this folder. No free place just now: go on with what you can, and try again for an hour. Not possible either: write `not read: <why>` in the `_result.md` of this round.

## B. Read (the new agent only)

Read: `proof.md`; `setup.md`, `list.tsv` and, in `second/`, the `_ids.txt` that has no `_result.md`; in a round `extra` also `answers.md` and `other.md`, if they are there.
Write: `second/<round>_rows.tsv`, then `second/<round>_result.md`.

1. Do not open `rows/`, `old/`, `drafts/`, `report.md` or earlier results, and do not run `count.py`. Read all titles and decisions once, then judge each id afresh and write a row, as `proof.md` says. If rows of this round are there already, go on after them.
2. Only when all rows are written, open `rows/` and compare. Where the verdicts or a `tell` in `next` differ, or a first row that could close lacks proof for a part, open both proofs again and settle it by `proof.md`.
3. A first row is **wrong** if its verdict has to change, or if the item in its `to` does not hold the goal. Cannot be settled: the verdict is `ask`, the first row was wrong. Verdict right, but the proof thin or a `tell` missing: complete it in `rows/`; that is not wrong. If your own row falls, correct it.
4. For each batch with a wrong row: did it come back before (see the earlier results), or is this a round `extra`? Then the loop ends: read the rest of that batch too (in `extra`, only the ids given) and put the right rows into `rows/<batch>.tsv` yourself.
5. Write the result, one line for each batch that has an id in this round, then `read n rows, n wrong; of my own rows corrected: <ids | none>`:
   - `<batch>: pass`, or `<batch>: pass - corrected <ids>` after act 4;
   - `<batch>: back - <id>: <what was wrong, and the right verdict>`.

## C. After a batch came back

1. Move `rows/<batch>.tsv` to `old/<round>_<batch>.tsv`, and judge the whole batch again by step 2. File in `old/` there and rows complete: this is done. If more than 100 rows came back: sort the wrong ones by cause, open again in full every row where such a cause can be at work, and copy the others unchanged; the report says so.
2. In the other batches, check the rows with the same `why` as the wrong one. If any row there gets a new verdict or `to` with which it could close, write its id in `second/<next round>_changed.txt` at once. The same for rows that act 6 of step 2 changes now.
3. Draw the next round, `draw <batch> <batch> <changed id>` (ids without `#`) into `<next round>_ids.txt`, and start a new agent as in A.

## D. A row changed after it was read

A row got a new verdict or `to` with which it could close, by an answer in step 4, by act 2 of step 5, or by act 6 of step 2 after a `pass - corrected`: write its id in `second/extra_changed.txt` at once, unless step 4 says it needs no reading. Only when all such rows are written, rename the file to `extra_ids.txt` (if that exists, `extra2_ids.txt`, a round `extra` too) and start a new agent as in A.

Check (working agent): the latest line of every batch is `pass`, or a result says `not read`; and the check of step 2 says `ok`. If a corrected row broke it: act 6 of step 2, then D.
