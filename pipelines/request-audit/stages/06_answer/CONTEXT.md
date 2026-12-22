# 6. The short answer

## Inputs
`input/job.md`, `output/requests.md`, `output/sources.md`, table 2 of the work's finds files, the `Reader` line and the last line of `output/sample.md`, `_templates/answer.md`

## Do
1. Take the open rows: `partly`, `in progress`, `not checked`, `not done`, and every row with told `wrong` or a part `on hold`.
2. Group them by what the person wanted them for (`for`). A row with `not said` goes under a heading that names what does not work, or into the last sentence, never under a reason.
3. Copy the template to `output/answer.md` and fill it: half a page, at most 300 words (450 with more than 30 open rows), in the language set in `input/job.md`, in everyday words.
   - "Ready, and nobody told you" takes the `done` rows with told `no`.
   - A part known to be `missing` goes under "What you still do not have", also when its row is `not checked`. What was `not seen` goes under "What I could not see".
   - `arranged` parts go under "Where it stands", in one sentence: confirmed, not yet happened. So does what is `on hold`; it is not lacking. If what they waited for has come, say that they can decide now. What is in `conflict` goes only under "One question".
   - Keep out what one of two askers wants kept from the other; tell the giver apart. If it is kept from the giver, leave it out of point 6 too; say there only that `output/` holds private words of the other asker, who should be asked before it is opened.
   - Keep out: their requests as a list, row numbers, status words, counts, step names, things done and already told, a plan for the repair.
   - Nothing open: write "Nothing you asked for is missing" instead of the first two parts. Only kept-back rows open: "Where it stands" says only what they can do now, not whether this is finished or anything is missing.
4. Give another reader only this line: "You are the last reader. Read only `stages/06_answer/last-reader.md`." How to get one: `AGENTS.md`. Leave the answer unchanged until they finish. If you must do it yourself, write `same reader` as the second line of `output/last-check.md`.
5. On `fail`: rename the file to `output/last-check-1.md` (then `-2`), repair, and have it checked again, by a new reader if you can. Do the same with any change after `pass`, but first take the `06_answer` line out of `output/checks.md`. If a row fell in point 4, first try all such rows again as `stages/05_look/CONTEXT.md` says. After three fails, stop: write `06_answer | stopped after 3 | <what is open>` in `output/checks.md` and tell the giver.
6. Give the giver the text of `output/answer.md`. Add one line: `output/requests.md` is for whoever does the work; its line `On no list` names the requests nobody had written down, or says that no list was kept. Name the flaws and unasked promises noted in `proof`, and any trace of the work with `none` that promises something or speaks for the person.

## Output
`output/answer.md`, `output/last-check.md`

## Check
`output/last-check.md` starts with `pass`.
Numbers: open rows = covered + kept back.
