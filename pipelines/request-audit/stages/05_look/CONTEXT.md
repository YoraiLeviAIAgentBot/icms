# 5. Look at the work

If you made the work and can start another agent, give this step away: "You are a helper. Do only `stages/05_look/CONTEXT.md`." If you cannot, write `judged by the maker` at `Counts`.

## Inputs
`input/job.md`, `output/requests.md`, table 2 of the files in `output/finds/`, the work, any source they name

## Do
Write each row before the next. More than 40 rows: go in groups of 20, and write each group before the next.

1. Go where the person looks: their address, file or device. Use it as they would: press, submit, print. Search under other names before you call it missing. Before you call it there, search the work for a second place that says otherwise.
2. Judge every part that is not dropped or on hold: `there` (seen working), `missing` (absent, or broken when tried), `not seen` (could not be opened or tried), `arranged` (below). Split a part if only half of it is there.
3. Take the first status that fits:

| Status | Test |
|---|---|
| dropped by the person | their own words cancel all of it. Silence, or somebody else saying so, is not enough |
| replaced by something better | something other than `stands now` was made, it is `there`, and the person accepted it in their own words |
| done | at least one part is judged, and every judged part is `there` |
| partly | at least one part `there` or `arranged`, at least one `missing` |
| in progress | a part is `arranged`; or none is `there`, but a begun piece can be opened, or it is finished but not yet where the person looks, or the maker's latest word is that they are on it ("I will" is not enough) |
| not checked | a part is `not seen`. |
| not done | every part is `missing` |

Hard cases:

- **Called finished, but broken**: the part is `missing`; the row is `in progress` only if they since said they are repairing it.
- **Works, with a flaw**: `missing` if the flaw defeats what they wanted it for or, with `not said`, what their words ask. Otherwise `there`.
- **Something else was made, not accepted**: judge the original words; `proof` says what was made instead.
- **Parts in `conflict`**: `missing`, as nothing agreed exists; if one was made, judge each as it is. Begin `proof` with "conflict" and say what was made.
- **You cannot open it, but the person used it and wrote that it works**: `there`. Write in `proof`: "seen by the person only", the day and the find id. "Thanks" for a report is not enough. A dated photo counts for what it shows.
- **Trying it would send, pay, delete or go public**: do not, unless `input/job.md` allows it.
- **It works only with a service you cannot use**: `not seen`, also when it worked with made-up data. Write in `proof` what you tried.
- **Taste** ("calmer", "more professional"): approved by the person after seeing it: `there`. Changed, no word from them: `not seen`. Not changed: `missing`.
- **Its time is over** (a notice for one week): judge how it was then. The person's words ("seen by the person only") or a dated picture show it: `there`. Only the maker says so: `not seen`.
- **A rule** ("never show my address"): look everywhere it applies. One breach: `missing`.
- **Still ahead** (an event, also when they only asked to book it): what its supplier, never the maker, confirmed in writing is `arranged`; what the paper leaves out or contradicts is `missing`. A plan, request or provisional hold confirms nothing.
- **On hold, but there anyway**: remove the mark `on hold` and judge it. A row wholly on hold, apart from dropped parts, is `not done`; begin `proof` with "on hold" and the find id. Say if its time or condition has come.
- **A call, an answer, a file to be sent**: `there` if the sources hold it.

4. `proof`: the judgement, where you looked, what you did, what you saw, the day; per part. For `dropped` and `replaced`: also the find id. For `not seen`: only what you tried and why it failed. Note flaws and unasked promises you meet; do not search for them.
5. `told`: does the person know how it stands now? Give the trace or find id.
   - `yes`: a message to them says it, or their own words show it
   - `wrong`: they were told it is done, a part is `missing`, and nothing shows that they know
   - `no`: neither, after you searched the sources themselves for the thing by name; your own short trace lines are not enough. "It is ready" about the whole tells nothing about one thing in it. A question, a list they do not read, or a message from before it was there, is not telling
   - `unproven`: only for `not checked`: told something you cannot confirm; write what

## Output
`output/requests.md`, columns 8-10, `Counts`

## Check
- No cell is empty.
- No `done`, `partly` or `replaced` breaks rule 2 of `AGENTS.md`.
- rows = dropped + replaced + done + partly + in progress + not checked + not done

Write this equation and the three of step 4 at `Counts`, counted from the file.
Numbers: the last equation.
