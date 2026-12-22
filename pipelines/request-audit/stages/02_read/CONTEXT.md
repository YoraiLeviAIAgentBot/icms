# 2. Read the person's words (1st way)

## Inputs
`input/job.md`, `_shared/what-counts.md`, `output/sources.md`, `_templates/finds.md`, and one source at a time

## Do
Take every source except kinds `list` and `work`. Read it front to back and look only for what the person said they want. Write its finds file, `output/finds/S01.md` and so on, and set its state in `output/sources.md` before you open the next.

1. Fill table 1. One find per wish: a sentence with two wishes gives two finds, and words that change three earlier wishes give three.
2. `place`: enough to find it again: time, page, minute, slide.
3. `words`: copied, and long enough to be understood alone. For a drawing: "drawn:" and what it shows.
4. In notes that somebody else wrote, what they say the person wants is a find, said by `reported by <who>`.
5. `for`: only a reason the person gave, in their words, with the place. No reason: `not said`.
6. `date`: `unknown` if there is none. Passages dated outside the period are not counted; from them, only words that change, cancel or accept a wish made in the period become finds. No date counts as inside.
7. The person speaks of something you were not given ("see my voice note"): new row in `output/sources.md`, state `missing`.
8. Under table 1, last: `end 1: <passages> passages, <finds> finds`, also with 0 finds.

You may share the sources out to helpers. Give each some S numbers and the line: "You are a helper. Do only `stages/02_read/CONTEXT.md`, for these sources. Write only their finds files. Tell me each source's state, and any missing source." You write `output/sources.md` yourself.

## Output
`output/finds/`, one file per source; states in `output/sources.md`

## Check
- No source except `list` and `work` is still `open`.
- Every source in state `read` or `part` has a finds file with an `end 1` line.

Numbers: sources = read + part + unreadable + missing (without `list` and `work`); passages; finds. Name every `missing` source beside them: the sum hides it.
