# Step 2: judge each item

Who: the working agent. Several may share the batches; then one does acts 2 and 5 for all.
Read: `proof.md`; `setup.md`; `list.tsv`.
Write: `rows/<batch>.tsv`, one batch at a time.

1. If `old/` holds a version of a batch, that batch came back from step 3: read its `back` line in `second/` first.
2. Read all titles and all decisions once. Note in `drafts/pairs.md` which items look alike and which decisions touch which items.
3. For each item: open the item itself, not only its title. Ask the questions of `proof.md` in order. Write the rows as you go, at most 25 at a time.
4. If you work from drafts: for `done`, `duplicate`, `replaced` and `propose-drop`, open the proof yourself before you write the row. Other drafts you may take over if they quote what was seen.
5. After the last batch, look at each row with an id in `to`. If that item now has the verdict `done`, `duplicate` or `replaced`, judge the row again by the case "closed, or closes in this run".

Check: `python3 tools/count.py runs/<run>` ends with `ok`. Where two of the reasons it lists mean the same, use the same words. A line `look:` names a duplicate whose other item is not in your list: open that item and see that it is open.
Without Python, check that `rows/` and `list.tsv` hold the same ids, none twice, that each `wait` has a date, and that act 5 is done.
