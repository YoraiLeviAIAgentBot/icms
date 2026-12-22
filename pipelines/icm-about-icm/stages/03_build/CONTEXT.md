# 03_build: write the new ICM

## Inputs
Paths are relative to this file.
- Every run: `../../_shared/method.md`, `../../_shared/owner.md`, `../../_templates/entry.md`, `../../_templates/stage-CONTEXT.md`
- This run: `../02_shape/output/plan.md`, `../01_describe/output/description.md`

## Do
1. Create the planned tree at the planned place.
2. Copy `entry.md` to the new root as `AGENTS.md`, and `stage-CONTEXT.md` to each stage as its `CONTEXT.md`. Fill every `{...}` in the copies. Beside `AGENTS.md`, write `CLAUDE.md` holding only `@AGENTS.md`, and the same kind of one-line pointer for any other agent the person uses that reads another name.
3. Copy into the new ICM any rule it needs; do not link back here. Never copy what `owner.md` holds: where preferences would shape the work, write an empty slot `_shared/owner.md` in the new ICM.

## Output
The new ICM, and `../03_build/output/built.md`: its path and file list.

## Check
The person, or a fresh agent: every planned file exists, no `{...}` is left outside the new ICM's `_templates/`, every link and input path resolves inside the new folder.
