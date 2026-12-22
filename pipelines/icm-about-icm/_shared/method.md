# Method: the rules every new ICM follows

Adapted from [icm-architect](https://github.com/RinDig/icm-architect), Copyright (c) 2026 Jake Van Clief, MIT License.

Break a rule only on purpose, and write why in the nearest contract.

1. One folder, one job.
2. `AGENTS.md` at the root routes and holds no content; under 60 lines.
3. Numbers show order: `01_`, `02_`.
4. Every working folder has a `CONTEXT.md`: inputs, job, output, check.
5. Stable reference (`_shared/`) is kept apart from run output (`output/`).
6. Every step ends at a check before the next begins.
7. A step loads only what it needs: under about 8,000 tokens.
8. Plain Markdown, relative links, one home per fact.
9. Status is what exists on disk.
10. New units are copies of templates.

## Forms

| Form | Use when | Shape |
|---|---|---|
| Pipeline | same steps each run, one deliverable | `stages/NN_name/` |
| Record library | records that accumulate | `records/`, one template, a status line each |
| Knowledge bundle | the knowledge is the product | linked notes with an index |
| Context map | the subject is an organization | teams, processes, data, linked |
| System map | a tree that will be edited | object cards, process cards, an effects index |

## When not to build

If the job fits in one saved prompt, or has not repeated, say so and stop.

## Standalone

An ICM is standalone when a copy of its folder alone works: no link or input leaves the folder, everything it needs is inside, and it holds no names, private data or run output.

## Walk test

A fresh agent gets only the ICM folder and one real task. It passes if it finds where to start and can act with no `blocking` guess: nothing it had to make up in order to go on.
