# 02_gaps: every answer must be in the piece

## Inputs
- Every run: `_shared/rules.md` (Facts and repairs, Open points, Marking: A missing fact, Answers), `_templates/gaps.md`
- This run: `stages/01_setup/output/key.md`, `stages/01_setup/output/brief.md`, `stages/01_setup/output/profile.md`, all of `piece/`, `ledger.md`; `topic/sources/` when a fact must be settled

## Do

1. Read the whole piece.
2. For each part of each answer in the key, with its details, look for a place that gives it, as the rules mean it. Write one row per part in `output/gaps.md`, from the template; if the part has a row, change that row.
3. Repair each gap in `piece/`. Then fill in the new place.
4. Repair what clashes with the key. If you see another real error, treat it by the same rules and add a row with `-` as the question.
5. If the piece uses a term the person in the profile would not know, an answer in the key can be read two ways, or a fact is missing for an action or decision the reader must do or make (where, with what, how much, how often), repair the piece if a source settles it.
6. A fact that nobody supplied, or a question from step 5 that no source settles: take the test for a missing fact, and write any open point in `ledger.md` at once. Then go on.
7. Compare `piece/` with `topic/piece/`, as the rules say under "After repairs", and check the length.

## Output
`output/gaps.md`, `output/check.md`, `ledger.md`, the repaired `piece/`

## Check
Search `piece/` for the quoted words of each row; in a picture, look at the part named. Write `pass` in `output/check.md` when every part, with its details, has a place that says it, or that it follows from. If the format cannot hold an answer, write `stop: not started, the piece cannot hold answer <question>`.

Next: on `pass`, [stage 03](../03_rounds/CONTEXT.md). On `stop:`, [stage 04](../04_verdict/CONTEXT.md).
