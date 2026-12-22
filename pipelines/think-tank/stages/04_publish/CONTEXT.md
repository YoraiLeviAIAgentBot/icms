# 04_publish: check, then push

## Inputs
Paths are relative to this file.
- Every run: `../../_shared/publish.md`, `../../_shared/owner.md`
- This run: `../01_brief/output/check.md`, `../02_rounds/output/check.md`, `../03_page/output/check.md`, `../02_rounds/output/product/`, `../../topic/request.md` (where to push, and whether publishing is allowed)

## Do
If an earlier stage does not say `pass`, do only this: push nothing, write why in `output/publish.md`, and the lead writes `fail: unfinished` in `output/check.md`. The run ends there.

If `topic/request.md` does not allow publishing, push nothing, run no check and start no agent for this stage. The lead adds this line to `../03_page/output/page.md`, then writes it as the first line of `output/check.md`:

`not published: not allowed, not checked for a push`

That ends the run and is not a pass.

If publishing is allowed, but there is no denylist (`publish.md`, check 2) or no target, the lead asks the person: what must never appear (names, addresses, project words), or where to push? Keep the words in a file outside the folder to be pushed and its path in `owner.md`; add the target to `topic/request.md`. With nobody to answer, do as above with the line `not published: <what is needed>, not checked for a push`.

Otherwise:

1. Run every pre-push check.
2. Add each result to `../03_page/output/page.md`, in place of any `not published` line.
3. A new checker reads the results, and what the page now says about them, against `publish.md`. Push only if that checker finds that all pass. Otherwise push nothing and write why in the output.

## Output
`output/publish.md`: each check, its result, what was pushed. If no check was run because publishing is not allowed or something is missing, only `output/check.md`.

## Check
The checker of step 3 writes `pass` if every check passed and, after the push, the target holds exactly the checked files. If a check or the push failed or could not be run, it writes `fail: <what>`, or, if only a person can fix it (a missing tool, say), `not published: <the check, and what is needed>`: no retry, never a pass. Verdict in `output/check.md`.
