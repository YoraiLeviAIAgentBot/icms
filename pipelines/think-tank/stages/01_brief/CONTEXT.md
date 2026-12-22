# 01_brief: turn the request into questions

## Inputs
Paths are relative to this file.
- Every run: `../../_shared/roles.md`, `../../_shared/owner.md`, `../../_shared/run.md`
- This run: `../../topic/request.md`

## Do
1. List each ask in the owner's words.
2. Give each one a question. Label questions you add as yours.
3. Write the expected call tree to `../../tree_expected.md`, one line per planned agent, in the `tree.log` columns. If publishing is not allowed, plan no agent for `04_publish`.

## Output
`output/brief.md`

## Check
A new checker: every ask in the request has a question. Verdict in `output/check.md`.
