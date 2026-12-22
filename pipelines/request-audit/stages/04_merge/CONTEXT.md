# 4. One row per wish

## Inputs
Table 1 of every file in `output/finds/`, the task list, `_templates/requests.md`

## Do
Copy the template to `output/requests.md`. Take the finds in order of date, those without a date last. For each: is there a row it belongs to?

1. **One and the same result would satisfy both**: same row. "Bigger text" and "I still can't read this", about the same page.
2. **The new words only say how, where, when or how much about that result**: same row, new part. "Prices on the page", later "with tax".
3. The same change in a second place: same row, a part for each place.
4. **They ask for another thing, which one could look at by itself**: own row, also inside something bigger or in the same sentence. "A website" and "a contact form on it" are two rows; "a room with a sea view" is one.
5. Still unsure: two rows, each naming the other in `stands now`.
6. `change`, `cancel` and `accept` go to the row they speak about. If one find speaks about two rows, split it into two finds first. If its row does not exist, look for the earlier words; not found, make the row from this find.

With hundreds of finds, decide the rows by reading, and let a script build the table and count.

Fill columns 1-7:

- `first words`: the earliest words, copied, never changed.
- `stands now`: what step 5 will judge. Parts a, b, c, each in the person's words with its find id. Later words win. But if you cannot tell which came later, or two people who ask as one contradict each other and neither gave way, keep both as parts, marked `conflict`. A cancelled part stays, marked `dropped S07-2`; one the person put off, `on hold S07-3`. A narrowed or corrected part is given in the later words, with `was: ...`.
- `for`: the person's reason, quoted, with its find id. None given: `not said`.
- `finds`: every id, the first with its date.
- `sure`: `yes` if any `ask` in the row is `yes`; without an `ask`, if any find in it is `yes`; otherwise `doubtful`. Always `doubtful` with a `conflict`.
- `listed`: the list item that names the thing asked for, also as an open question. `part: a` if it names only some parts. `no` if none does, or only in words that lead to something else. An item that names no place counts for the first part only. `no list` if there is no list.

Inside a cell write `/` for `|`.

A find may be left out only if it is the same passage copied (quoted mail) or was read wrongly. Write its id and the reason under `Left out`.

## Output
`output/requests.md`, columns 1-7, `Left out`, `On no list`

## Check
- Every find id stands in exactly one row or under `Left out`.
- Every part asked for in an `ask` or `change` is in `stands now`; every `cancel` shows there as `dropped` or `conflict`.
- finds = finds in rows + left out
- rows = yes + doubtful
- rows = listed + part + no + no list

Numbers: the three equations.
