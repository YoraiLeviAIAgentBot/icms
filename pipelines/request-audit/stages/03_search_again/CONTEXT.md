# 3. Search again (2nd way), then test a sample

## Inputs
`input/job.md`, `_shared/what-counts.md`, `output/sources.md`, `output/finds/`, the sources, the list, the work

## Do

### A. Go backwards from the traces
1. Fill table 2 of each finds file. For `list` and `work`, make a finds file and set their state. A trace is:
   - in every source: what others said to or about the person's wishes: promises, "as you asked", "done", questions back, excuses. "I understand" and small talk are none
   - in the list: every item
   - in the work: every page, part or function at the top level
2. Ask of each trace: which find does it answer? Write the find ids in `answers`. If there is none, go to the place and date it points to and look again:
   - you find the person's words: new find, way `2`
   - you do not, but the trace says that the person asked: new find in the file of the trace, `reported by <who>`, way `2`.
   - neither: write `none`. It was somebody's own idea, no request
3. In text sources, search in the language of the source for: still, again, already, I said, asked, instead, forgot, missing, when, would be nice, could, why, and every question mark. Look at each hit in the person's words that has no find.
4. Under table 2, last: `end 2: <traces> traces`, also with 0.

After every new find, here and later, correct the number in `end 1`. A `list` or `work` file gets an `end 1` line only if it has a find: `end 1: 0 passages, 1 finds`.

### B. Have a sample tested
Give another reader only this line: "You are the second reader. Read only `stages/03_search_again/second-reader.md`." How to get one: `AGENTS.md`.

If you must do it yourself: follow that file, but go from the last source to the first, and write `same reader` at the top of `output/sample.md`.

### C. After each round
1. Add every `miss` and `add` as a find, way `sample`, and write its id behind the word: `miss S04-9`. If you disagree with a `miss`, add it as `doubtful`.
2. Read each source with a miss again in full. New finds get way `again`. Write `read again, round <r>` in its note in `output/sources.md`.
3. Before each new round, write `output/sampled.md`: the S and passage numbers already sampled, and nothing else, so that the new reader stays blind. Have new rounds tested, by a new reader if you can, until one has 0 misses or all passages were sampled.
4. Three rounds with a miss: read all words of the person once more, those of others where the person's words need them, write `stopped after 3` as the last line of `output/sample.md`, and go on.

## Output
Table 2 and new finds in `output/finds/`; `output/sample.md`; from round 2, `output/sampled.md`

## Check
- Every source in state `read` or `part`, the list and the work included, has an `end 2` line.
- No `answers` cell is empty.
- The rows in each table 1 equal the number in its `end 1` line.
- The sample ended as point 3 or 4 of C says.

Numbers: traces, finds by way, rounds.
