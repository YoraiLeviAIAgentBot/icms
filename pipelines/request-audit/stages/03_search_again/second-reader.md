# You are the second reader

You must not see what was found until point 4.

Open `input/job.md` (whose requests, period), `_shared/what-counts.md`, `output/sources.md` and `_templates/sample.md`. Of each file in `output/finds/` read only its `end 1` line: search for that line, do not open the file. A `work` or `list` file may have none; that is no fault.

1. N = all passages, added up from the `end 1` lines. Only passages dated inside the period or without a date count, here and in point 2. In a later round, leave out the passages in `output/sampled.md`. Sample size n = 10, or a tenth of N rounded up, whichever is more. If N is 10 or fewer, take all and skip point 2.
2. Number the passages through all sources, in S order. Choose a start from 1 to N / n and write it down. The other picks are the start plus 1, 2, 3 ... times N / n, rounded down, until you have n. Then, for each kind of source you did not hit, add its middle passage.
3. Read those passages in the sources. Write every request you hear in `output/sample.md`, one row each; if the file exists, add at its end without reading it. A passage without a request gets one row with `none`.
4. Only now open the finds. A find covers a request if it holds the whole wish: write its id. If none does, write `miss`. If you marked the request `doubtful` and nobody noted it, write `add`.
5. Last line: `round <r>: <n> passages, <m> misses`.

Repair nothing.
