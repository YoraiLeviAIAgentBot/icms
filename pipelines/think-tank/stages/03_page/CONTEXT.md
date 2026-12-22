# 03_page: report to the owner

## Inputs
Paths are relative to this file.
- Every run: `../../_shared/roles.md`, `../../_shared/run.md`
- This run: `../01_brief/output/brief.md`, `../02_rounds/output/`, `../../tree.log`, `../../tree_expected.md`

## Do
1. Write what was built, each question's answer, what is untested and what is open.
2. Show the live call tree beside the expected one and name each difference (Call tree, `run.md`).
3. Name where the run went beyond the request, and why.
4. From `../02_rounds/output/changes.md`, list each change that should return to the ICM this copy came from, or to `method.md`. The owner, or a later run, applies it.

## Output
`output/page.md`

## Check
A new checker: every brief question appears, and the files confirm what the page says. What the checker cannot confirm is corrected or marked `unknown` on the page. Verdict in `output/check.md`.
